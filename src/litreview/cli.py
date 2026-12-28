"""Command line. The review goes to stdout and everything else to stderr."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date, datetime
from glob import glob, has_magic
from pathlib import Path

from pydantic import ValidationError

from . import __version__
from .arxiv import Arxiv, ArxivError
from .config import LIMIT_VARIABLES, PROVIDERS, ConfigError, Limits, load_env_file, load_limits, load_settings
from .dify_client import DifyError, run_workflow
from .evaluate import (
    ReviewerDataset,
    compare,
    evaluate_reviewer,
    evaluate_screening,
    load_dataset,
    table,
)
from .llm import LLM, LLMError, LLMOutputError
from .models import Plan, Request, RunRecord
from .pipeline import run
from .render import render

DEFAULT_DATASET = Path("evaluation/llm-pretraining/dataset.json")
REVIEWER_DATASET = Path("evaluation/reviewer/dataset.json")


def note(message: str) -> None:
    print(message, file=sys.stderr, flush=True)


def positive(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return value


def limit(parser: argparse.ArgumentParser, flag: str, meaning: str, name: str) -> None:
    """Add a flag for one of the limits. Without the flag, the environment or the default decides."""
    text = f"{meaning} (default: {LIMIT_VARIABLES[name]}, then {getattr(Limits, name)})"
    parser.add_argument(flag, dest=name, type=positive, help=text)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="litreview", description="Checked literature reviews of arXiv papers."
    )
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)

    model = argparse.ArgumentParser(add_help=False)
    model.add_argument("--provider", choices=PROVIDERS, help="default: LITREVIEW_PROVIDER, then openrouter")
    model.add_argument("--model", help="model name at that provider")
    model.add_argument("--base-url", help="address of any OpenAI-compatible API")

    topic = argparse.ArgumentParser(add_help=False)
    topic.add_argument("topic", help='for example "LLM pretraining"')
    topic.add_argument(
        "--from", dest="date_from", type=date.fromisoformat, required=True, metavar="YYYY-MM-DD"
    )
    topic.add_argument("--to", dest="date_to", type=date.fromisoformat, required=True, metavar="YYYY-MM-DD")
    topic.add_argument("--notes", default="", help="extra rules for what counts as relevant")
    topic.add_argument("--out", type=Path, default=Path("runs"), help="folder for results (default: runs)")

    review = commands.add_parser("review", parents=[topic, model], help="write a review")
    review.add_argument("--plan", type=Path, help="reuse the plan from an earlier run folder's plan.json")
    limit(review, "--max-candidates", "most papers to screen", "candidates")
    limit(review, "--max-papers", "most papers to summarise", "summarised")
    limit(review, "--rounds", "most write-and-check rounds", "rounds")

    serve = commands.add_parser("serve", parents=[model], help="start the HTTP API")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)

    screening = commands.add_parser("evaluate", parents=[model], help="score screening on labelled papers")
    screening.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    screening.add_argument("--runs", type=positive, default=3)
    limit(screening, "--batch-size", "papers per screening call", "batch_size")
    screening.add_argument("--out", type=Path, help="also save the full result as JSON")

    reviewer = commands.add_parser(
        "evaluate-reviewer", parents=[model], help="score the claim check on drafts with known mistakes"
    )
    reviewer.add_argument("--dataset", type=Path, default=REVIEWER_DATASET)
    reviewer.add_argument("--runs", type=positive, default=3)
    reviewer.add_argument("--out", type=Path, help="also save the full result as JSON")

    dify = commands.add_parser("dify", parents=[topic], help="run the native Dify workflow and record it")
    dify.add_argument("--model", required=True, help="name of the model set in Dify, for the record")

    records = commands.add_parser("compare", help="compare saved runs")
    records.add_argument("records", nargs="+", help="record.json files, wildcards allowed")
    return parser


def _request(args: argparse.Namespace) -> Request:
    return Request(topic=args.topic, date_from=args.date_from, date_to=args.date_to, notes=args.notes)


def _new_folder(parent: Path, topic: str) -> Path:
    slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:40].rstrip("-") or "review"
    base = f"{datetime.now():%Y%m%d-%H%M%S}-{slug}"
    for suffix in ("", *(f"-{n}" for n in range(2, 100))):
        folder = parent / f"{base}{suffix}"
        try:
            folder.mkdir(parents=True)
            return folder
        except FileExistsError:
            continue
    raise OSError(f"could not create a new folder in {parent}")


def _review(args: argparse.Namespace) -> None:
    request = _request(args)
    plan = Plan.model_validate_json(args.plan.read_text(encoding="utf-8")) if args.plan else None
    llm = LLM(load_settings(args.provider, args.model, args.base_url))
    limits = load_limits(candidates=args.candidates, summarised=args.summarised, rounds=args.rounds)
    result = run(request, llm, Arxiv(), plan, limits, note)
    markdown = render(result)
    folder = _new_folder(args.out, request.topic)
    record = result.record()
    for name, content in {
        "review.md": markdown,
        "run.json": result.model_dump_json(indent=2),
        "plan.json": result.plan.model_dump_json(indent=2),
        "record.json": record.model_dump_json(indent=2),
    }.items():
        (folder / name).write_text(content, encoding="utf-8")
    print(markdown)
    note(f"{result.status}: {record.tokens} tokens, {result.seconds} s. Saved to {folder}")


def _dify(args: argparse.Namespace) -> None:
    key = os.environ.get("DIFY_API_KEY")
    if not key:
        raise ConfigError("set DIFY_API_KEY to the API key of the Dify app")
    request = _request(args)
    url = os.environ.get("DIFY_API_URL") or "http://localhost/v1"
    answer, record = run_workflow(request, url, key, args.model, note)
    folder = _new_folder(args.out, f"dify-{request.topic}")
    (folder / "review.md").write_text(answer, encoding="utf-8")
    (folder / "record.json").write_text(record.model_dump_json(indent=2), encoding="utf-8")
    print(answer)
    note(f"{record.status}: {record.tokens} tokens, {record.seconds} s. Saved to {folder}")


def _evaluate(args: argparse.Namespace) -> None:
    dataset = load_dataset(args.dataset)
    llm = LLM(load_settings(args.provider, args.model, args.base_url))
    batch_size = load_limits(batch_size=args.batch_size).batch_size
    result = evaluate_screening(llm, dataset, args.runs, batch_size)
    _show(result, "decisions", args.out)


def _evaluate_reviewer(args: argparse.Namespace) -> None:
    dataset = ReviewerDataset.model_validate_json(args.dataset.read_text(encoding="utf-8"))
    llm = LLM(load_settings(args.provider, args.model, args.base_url))
    _show(evaluate_reviewer(llm, dataset, args.runs), "details", args.out)


def _show(result: dict, hidden: str, out: Path | None) -> None:
    """Save the whole result if asked, and print it without its longest part."""
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(table([{k: v for k, v in result.items() if k != hidden}]))


def _compare(args: argparse.Namespace) -> None:
    paths = []
    for pattern in args.records:
        # PowerShell and cmd pass wildcards on without expanding them.
        found = sorted(glob(pattern)) if has_magic(pattern) else [pattern]
        if not found:
            raise FileNotFoundError(f"no files match {pattern}")
        paths += found
    records = [RunRecord.model_validate_json(Path(p).read_text(encoding="utf-8")) for p in paths]
    print(table(compare(records)))


def _serve(args: argparse.Namespace) -> None:
    import uvicorn

    from .api import create_app

    app = create_app(load_settings(args.provider, args.model, args.base_url), load_limits())
    if args.host not in ("127.0.0.1", "localhost") and not os.environ.get("LITREVIEW_API_TOKEN"):
        note("Warning: other machines can reach this server and use your model key. Set LITREVIEW_API_TOKEN.")
    uvicorn.run(app, host=args.host, port=args.port)


def main(argv: list[str] | None = None) -> int:
    """Exit codes: 0 finished, 1 the run failed, 2 the input or settings are wrong."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = build_parser().parse_args(argv)
    command = {
        "review": _review,
        "serve": _serve,
        "evaluate": _evaluate,
        "evaluate-reviewer": _evaluate_reviewer,
        "dify": _dify,
        "compare": _compare,
    }[args.command]
    try:
        load_env_file()
        command(args)
    except ValidationError as error:
        note("Error: " + "; ".join(e["msg"] for e in error.errors()))
        return 2
    except (ConfigError, FileNotFoundError, ValueError) as error:
        note(f"Error: {error}")
        return 2
    except (ArxivError, LLMError, LLMOutputError, DifyError, OSError) as error:
        note(f"Error: {error}")
        return 1
    except KeyboardInterrupt:
        note("Stopped.")
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
