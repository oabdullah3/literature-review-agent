"""Settings: which model to call and how much work to do.

Order of priority: CLI flag, environment variable, .env file, built-in default. env.example lists them all.
"""

from __future__ import annotations

import json
import os
import re
from collections.abc import Callable, Mapping, MutableMapping
from dataclasses import dataclass, field, fields
from pathlib import Path


class ConfigError(Exception):
    """The settings are missing or contradict each other."""


@dataclass(frozen=True)
class Provider:
    base_url: str
    key_variable: str | None
    model: str | None
    concurrency: int
    extra_body: dict = field(default_factory=dict)


PROVIDERS = {
    # Free models change often. Current list: https://openrouter.ai/models?max_price=0
    "openrouter": Provider(
        "https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", "google/gemma-4-31b-it:free", 1
    ),
    # Thinking is on by default at DeepSeek. It is billed as output and these steps don't need it.
    "deepseek": Provider(
        "https://api.deepseek.com",
        "DEEPSEEK_API_KEY",
        "deepseek-flash",
        4,
        {"thinking": {"type": "disabled"}},
    ),
    "ollama": Provider("http://localhost:11434/v1", None, None, 1),
    "custom": Provider("", "LITREVIEW_API_KEY", None, 1),
}


@dataclass(frozen=True)
class Settings:
    """How to reach the model."""

    base_url: str
    model: str
    api_key: str = field(default="", repr=False)
    concurrency: int = 1
    extra_body: dict = field(default_factory=dict)
    timeout: float = 180.0


@dataclass(frozen=True)
class Limits:
    """How much work one review may do."""

    candidates: int = 200  # papers screened
    per_query: int = 200  # results read from each arXiv search
    summarised: int = 12  # included papers that get a summary
    batch_size: int = 10  # papers per screening call
    rounds: int = 3  # write-and-check rounds


LIMIT_VARIABLES = {
    "candidates": "LITREVIEW_MAX_CANDIDATES",
    "per_query": "LITREVIEW_MAX_PER_QUERY",
    "summarised": "LITREVIEW_MAX_PAPERS",
    "batch_size": "LITREVIEW_BATCH_SIZE",
    "rounds": "LITREVIEW_ROUNDS",
}


def load_env_file(path: Path = Path(".env"), env: MutableMapping[str, str] = os.environ) -> None:
    """Add the NAME=value lines of a file to the environment. Variables that are already set win."""
    try:
        text = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        return
    except UnicodeDecodeError as error:
        raise ConfigError(f"{path} is not saved as UTF-8 text") from error
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, equals, value = line.removeprefix("export ").partition("=")
        name, value = name.strip(), value.strip()
        if not equals or not name.isidentifier():
            # The line itself may hold a key, so it is not shown.
            raise ConfigError(f"{path}, line {number}: expected NAME=value")
        quoted = re.fullmatch(r"""(["'])(.*?)\1\s*(?:#.*)?""", value)
        env.setdefault(name, quoted.group(2) if quoted else re.sub(r"(^|\s+)#.*", "", value))


def load_settings(
    provider: str | None = None,
    model: str | None = None,
    base_url: str | None = None,
    env: Mapping[str, str] = os.environ,
) -> Settings:
    usual = env.get("LITREVIEW_PROVIDER") or "openrouter"
    name = provider or usual
    if name not in PROVIDERS:
        raise ConfigError(f"unknown provider '{name}'. Choose one of: {', '.join(PROVIDERS)}")
    preset = PROVIDERS[name]
    # The address, model and extras in the environment belong to the usual provider. Using them with
    # another one could send its key to the wrong service.
    own = env if name == usual else {}

    url = base_url or own.get("LITREVIEW_BASE_URL") or preset.base_url
    if not url:
        raise ConfigError(f"the {name} provider needs LITREVIEW_BASE_URL or --base-url")
    chosen = model or own.get("LITREVIEW_MODEL") or preset.model
    if not chosen:
        raise ConfigError(
            f"the {name} provider needs --model, or LITREVIEW_MODEL and LITREVIEW_PROVIDER={name}"
        )

    key = env.get(preset.key_variable, "") if preset.key_variable else ""
    if name in ("openrouter", "deepseek") and not key:
        raise ConfigError(f"set {preset.key_variable} to use {name}")

    extra = preset.extra_body
    if own.get("LITREVIEW_EXTRA_BODY"):
        try:
            extra = json.loads(own["LITREVIEW_EXTRA_BODY"])
        except ValueError as error:
            raise ConfigError(f"LITREVIEW_EXTRA_BODY is not valid JSON: {error}") from error
        if not isinstance(extra, dict):
            raise ConfigError("LITREVIEW_EXTRA_BODY must be a JSON object")
    return Settings(
        url.rstrip("/"),
        chosen,
        key,
        _number(own, "LITREVIEW_CONCURRENCY", preset.concurrency),
        extra,
        _number(env, "LITREVIEW_TIMEOUT", Settings.timeout, float),
    )


def load_limits(env: Mapping[str, str] = os.environ, **flags: int | None) -> Limits:
    """`flags` are limits given on the command line, or None where no flag was used."""
    values = {}
    for item in fields(Limits):
        flag = flags.get(item.name)
        values[item.name] = _number(env, LIMIT_VARIABLES[item.name], item.default) if flag is None else flag
    return Limits(**values)


def _number(env: Mapping[str, str], name: str, default: float, kind: Callable = int):
    text = env.get(name)
    if not text:
        return default
    try:
        value = kind(text)
    except ValueError:
        value = 0
    if not 1 <= value < float("inf"):
        raise ConfigError(
            f"{name} must be a {'whole ' if kind is int else ''}number of at least 1, not '{text}'"
        )
    return value
