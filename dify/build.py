"""Builds the two Dify apps, from the Python pipeline's prompts except where dify/prompts has its own.

    uv run python dify/build.py [--provider PLUGIN --model NAME]

Dify's own export mixes logic with canvas positions, which makes changes hard to review. Here the graph is
code, the prompts are plain files, and each Code node is a normal Python file with tests.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

HERE = Path(__file__).parent
PROMPTS = HERE.parent / "src/litreview/prompts"
PLUGIN = (
    "langgenius/openai_api_compatible:0.0.87@f91aff12eb99ddf7a35c82403f25f086fd65391914c3f5d48ce6f702bc7274ef"
)
PROVIDER = "langgenius/openai_api_compatible/openai_api_compatible"
MODEL = "google/gemma-4-31b-it:free"
STEP = 320  # canvas distance between nodes


def code_source(name: str) -> str:
    """A node's file with the shared helpers copied in, because a Dify Code node can't import files."""
    text = (HERE / "nodes" / f"{name}.py").read_text(encoding="utf-8")
    shared = (HERE / "nodes" / "_shared.py").read_text(encoding="utf-8")
    text, used = re.subn(r"^from _shared import .*\n", "", text, flags=re.M)
    return f"{shared.strip()}\n\n\n{text.strip()}\n" if used else f"{text.strip()}\n"


class App:
    """Collects nodes and edges and writes them in Dify's export format (DSL 0.7.0)."""

    def __init__(self, name: str, description: str, provider: str = PROVIDER, model: str = MODEL):
        self.name, self.description = name, description
        self.provider, self.model = provider, model
        self.nodes: list[dict] = []
        self.edges: list[dict] = []
        self.environment: list[dict] = []
        self.uses_model = False

    def node(self, id: str, title: str, type: str, x: int, y: int = 0, parent: str = "", **data) -> str:
        node = {
            "id": id,
            "type": "custom",
            "position": {"x": x, "y": y},
            "positionAbsolute": {"x": x, "y": y},
            "sourcePosition": "right",
            "targetPosition": "left",
            "width": data.get("width", 242),
            "height": data.get("height", 96),
            "selected": False,
            "data": {"title": title, "type": type, "desc": "", "selected": False, **data},
        }
        if parent:
            box = self.get(parent)
            absolute = {axis: box["position"][axis] + node["position"][axis] for axis in ("x", "y")}
            node.update(parentId=parent, zIndex=1001, positionAbsolute=absolute)
            node["data"].update(self._scope(parent))
        self.nodes.append(node)
        return id

    def get(self, id: str) -> dict:
        return next(n for n in self.nodes if n["id"] == id)

    def _scope(self, parent: str) -> dict:
        kind = self.get(parent)["data"]["type"] if parent else ""
        scope = {"isInIteration": kind == "iteration", "isInLoop": kind == "loop"}
        if parent:
            scope[f"{kind}_id"] = parent
        return scope

    def link(self, *ids: str, handle: str = "source") -> None:
        """Connect nodes in order."""
        for source, target in zip(ids, ids[1:], strict=False):
            start, end = self.get(source), self.get(target)
            self.edges.append(
                {
                    "id": f"{source}-{handle}-{target}-target",
                    "source": source,
                    "sourceHandle": handle,
                    "target": target,
                    "targetHandle": "target",
                    "type": "custom",
                    "zIndex": 1001 if start.get("parentId") else 0,
                    "data": {
                        "sourceType": start["data"]["type"],
                        "targetType": end["data"]["type"],
                        **self._scope(start.get("parentId", "")),
                    },
                }
            )

    def start(self) -> None:
        def field(variable, label, type="text-input", required=True, length=10):
            return {
                "variable": variable,
                "label": label,
                "type": type,
                "required": required,
                "max_length": length,
                "options": [],
            }

        fields = [field("date_from", "From (YYYY-MM-DD)"), field("date_to", "To (YYYY-MM-DD)")]
        fields.append(field("notes", "Extra rules for what counts as relevant", "paragraph", False, 4000))
        self.node("start", "Topic and dates", "start", 0, variables=fields)

    def code(
        self, id: str, title: str, file: str, x: int, inputs: dict, outputs: dict, parent="", y=0
    ) -> str:
        return self.node(
            id,
            title,
            "code",
            x,
            y,
            parent,
            code=code_source(file),
            code_language="python3",
            variables=[
                {"variable": k, "value_selector": v.split("."), "value_type": "string"}
                for k, v in inputs.items()
            ],
            outputs={k: {"type": v, "children": None} for k, v in outputs.items()},
        )

    def llm(
        self, id: str, title: str, prompt: str, x: int, slots: dict, temperature: float, parent="", y=0
    ) -> str:
        self.uses_model = True
        own = HERE / "prompts" / f"{prompt}.md"
        source = own if own.exists() else PROMPTS / f"{prompt}.md"
        system, user = source.read_text(encoding="utf-8").split("---user---", 1)
        user = re.sub(r"\{\{(\w+)\}\}", lambda m: f"{{{{#{slots[m.group(1)]}#}}}}", user)
        return self.node(
            id,
            title,
            "llm",
            x,
            y,
            parent,
            model={
                "provider": self.provider,
                "name": self.model,
                "mode": "chat",
                "completion_params": {"temperature": temperature},
            },
            prompt_template=[
                {"id": f"{id}-system", "role": "system", "text": system.strip()},
                {"id": f"{id}-user", "role": "user", "text": user.strip()},
            ],
            context={"enabled": False, "variable_selector": []},
            vision={"enabled": False},
            retry_config={"retry_enabled": True, "max_retries": 3, "retry_interval": 5000},
        )

    def http(
        self, id: str, title: str, x: int, method: str, url: str, parent="", y=0, retry=True, **data
    ) -> str:
        """With `retry`, a request that keeps failing continues with status 0 and an empty body.

        Dify drops the response body once a retry or fallback is set. Without `retry`, a refusal such as
        HTTP 422 reaches the next node with its explanation, and a lost connection stops the run.
        """
        settings = {"headers": "", "params": "", "body": {"type": "none", "data": []}, **data}
        if retry:
            settings["retry_config"] = {"retry_enabled": True, "max_retries": 3, "retry_interval": 4000}
            settings["error_strategy"] = "default-value"
            settings["default_value"] = [
                {"key": "body", "type": "string", "value": ""},
                {"key": "status_code", "type": "number", "value": 0},
                {"key": "headers", "type": "object", "value": "{}"},
            ]
        return self.node(
            id,
            title,
            "http-request",
            x,
            y,
            parent,
            method=method,
            url=url,
            variables=[],
            authorization={"type": "no-auth", "config": None},
            timeout={"max_connect_timeout": 0, "max_read_timeout": 0, "max_write_timeout": 0, "read": 60},
            ssl_verify=True,
            **settings,
        )

    def iteration(
        self, id: str, title: str, x: int, items: str, output: str, width: int, parallel: int = 1
    ) -> str:
        self.node(
            id,
            title,
            "iteration",
            x,
            width=width,
            height=220,
            start_node_id=f"{id}start",
            iterator_selector=items.split("."),
            iterator_input_type="array[string]",
            output_selector=output.split("."),
            output_type="array[string]",
            is_parallel=parallel > 1,
            parallel_nums=parallel,
            error_handle_mode="remove-abnormal-output",
            flatten_output=True,
        )
        return self._inner_start(id, "iteration")

    def loop(self, id: str, title: str, x: int, count: int, variables: dict, stop: tuple, width: int) -> str:
        """`variables` maps a name to a constant, or to a (node, output) pair."""
        name, operator, value = stop
        self.node(
            id,
            title,
            "loop",
            x,
            width=width,
            height=260,
            start_node_id=f"{id}start",
            loop_count=count,
            logical_operator="and",
            error_handle_mode="terminated",
            break_conditions=[
                {
                    "id": f"{id}-stop",
                    "variable_selector": [id, name],
                    "varType": "string",
                    "comparison_operator": operator,
                    "value": value,
                }
            ],
            loop_variables=[
                {
                    "id": f"{id}-{k}",
                    "label": k,
                    "var_type": "string",
                    "value_type": "variable" if isinstance(v, tuple) else "constant",
                    "value": list(v) if isinstance(v, tuple) else v,
                }
                for k, v in variables.items()
            ],
        )
        return self._inner_start(id, "loop")

    def _inner_start(self, id: str, kind: str) -> str:
        start = self.node(f"{id}start", "", f"{kind}-start", 24, 68, id)
        self.get(start).update(
            type=f"custom-{kind}-start", width=44, height=48, draggable=False, selectable=False
        )
        return start

    def assign(self, id: str, title: str, x: int, parent: str, values: dict, y=0) -> str:
        items = [
            {
                "variable_selector": [parent, name],
                "input_type": "variable",
                "operation": "over-write",
                "value": source.split("."),
            }
            for name, source in values.items()
        ]
        return self.node(id, title, "assigner", x, y, parent, version="2", items=items)

    def answer(self, id: str, title: str, x: int, text: str, y=0) -> str:
        return self.node(id, title, "answer", x, y, answer=text, variables=[])

    def document(self) -> dict:
        plugin = {
            "type": "marketplace",
            "current_identifier": None,
            "value": {"marketplace_plugin_unique_identifier": PLUGIN, "version": None},
        }
        off = {"enabled": False}
        return {
            "app": {
                "name": self.name,
                "description": self.description,
                "mode": "advanced-chat",
                "icon": "books",
                "icon_type": "emoji",
                "icon_background": "#E4FBCC",
                "use_icon_as_answer_icon": False,
            },
            "kind": "app",
            "version": "0.7.0",
            "dependencies": [plugin] if self.uses_model and self.provider == PROVIDER else [],
            "workflow": {
                "conversation_variables": [],
                "environment_variables": self.environment,
                "features": {
                    "file_upload": {},
                    "opening_statement": "Fill in the dates, then send me a research topic.",
                    "retriever_resource": off,
                    "sensitive_word_avoidance": off,
                    "speech_to_text": off,
                    "suggested_questions": [],
                    "suggested_questions_after_answer": off,
                    "text_to_speech": {**off, "language": "", "voice": ""},
                },
                "graph": {
                    "nodes": self.nodes,
                    "edges": self.edges,
                    "viewport": {"x": 40, "y": 200, "zoom": 0.6},
                },
                "rag_pipeline_variables": [],
            },
        }


def native(provider: str = PROVIDER, model: str = MODEL) -> App:
    """The whole pipeline inside Dify."""
    app = App("Literature review (native)", "The full pipeline as Dify nodes.", provider, model)
    app.start()
    dates = {"date_from": "start.date_from", "date_to": "start.date_to"}
    topic = "sys.query"
    app.llm("plan", "Plan", "plan", STEP, {"topic": topic, "notes": "start.notes", **dates}, 0.2)
    app.code(
        "queries",
        "Build queries",
        "build_queries",
        STEP * 2,
        {"plan": "plan.text", "topic": topic, **dates},
        {"queries": "array[string]", "rules": "string"},
    )

    app.iteration("search", "Search arXiv", STEP * 3, "queries.queries", "fetch.body", 640)
    app.code("pause", "Wait 3 s", "wait", 100, {}, {"ok": "number"}, "search", 60)
    app.http(
        "fetch",
        "arXiv request",
        370,
        "get",
        "https://export.arxiv.org/api/query",
        "search",
        60,
        params="search_query:{{#search.item#}}\nmax_results:100",
        headers="User-Agent:literature-review-agent/0.1",
    )
    app.link("searchstart", "pause", "fetch")

    app.code(
        "parse",
        "Parse papers",
        "parse_papers",
        STEP * 5 + 60,
        {"bodies": "search.output", **dates},
        {"papers": "string", "batches": "array[string]", "notes": "string"},
    )

    def screening(id: str, title: str, x: int, items: str) -> None:
        app.iteration(id, title, x, items, f"{id}er.text", 380, parallel=4)
        slots = {"topic": topic, "rules": "queries.rules", "papers": f"{id}.item"}
        app.llm(f"{id}er", "Screen ten papers", "screen", 100, slots, 0.0, id, 60)
        app.link(f"{id}start", f"{id}er")

    merged = {"decisions": "string", "retry": "array[string]"}
    screening("screen", "Screen in batches", STEP * 6 + 60, "parse.batches")
    app.code(
        "merge",
        "Merge decisions",
        "merge_screening",
        STEP * 7 + 200,
        {"replies": "screen.output", "papers": "parse.papers"},
        merged,
    )
    screening("rescreen", "Ask again about skipped papers", STEP * 8 + 200, "merge.retry")
    app.code(
        "final",
        "Merge again",
        "merge_screening",
        STEP * 9 + 340,
        {"replies": "rescreen.output", "papers": "parse.papers", "earlier": "merge.decisions"},
        merged,
    )
    app.code(
        "select",
        "Select papers",
        "select_papers",
        STEP * 10 + 340,
        {"decisions": "final.decisions", "papers": "parse.papers"},
        {"included": "string", "count": "number", "targets": "string", "record": "string"},
    )
    condition = {
        "id": "any-included",
        "variable_selector": ["select", "count"],
        "varType": "number",
        "comparison_operator": ">",
        "value": "0",
    }
    app.node(
        "found",
        "Any papers?",
        "if-else",
        STEP * 11 + 340,
        cases=[{"id": "true", "case_id": "true", "logical_operator": "and", "conditions": [condition]}],
    )

    x = STEP * 12 + 340
    state = {
        "draft": "{}",
        "issues": "none",
        "targets": ("select", "targets"),
        "verdict": "REVISE",
        "minor": "[]",
    }
    app.loop("review", "Write and check", x, 3, state, ("verdict", "is not", "REVISE"), 1500)
    writer = {"topic": topic, "targets": "review.targets", "papers": "select.included"}
    revision = {**writer, "current": "review.draft", "issues": "review.issues"}
    app.llm("write", "Write", "write", 100, revision, 0.3, "review", 60)
    app.code(
        "update",
        "Check with code",
        "update_draft",
        380,
        {
            "reply": "write.text",
            "draft": "review.draft",
            "included": "select.included",
            "targets": "review.targets",
        },
        {"draft": "string", "checked": "string", "problems": "string"},
        "review",
        60,
    )
    app.llm("check", "Check claims", "review", 660, {**writer, "draft": "update.checked"}, 0.0, "review", 60)
    app.code(
        "judge",
        "Decide",
        "judge",
        940,
        {
            "reply": "check.text",
            "checked": "update.checked",
            "problems": "update.problems",
            "targets": "review.targets",
            "minor": "review.minor",
        },
        {"verdict": "string", "issues": "string", "targets": "string", "minor": "string"},
        "review",
        60,
    )
    saved = {
        "draft": "update.draft",
        "issues": "judge.issues",
        "targets": "judge.targets",
        "verdict": "judge.verdict",
        "minor": "judge.minor",
    }
    app.assign("save", "Save state", 1220, "review", saved, 60)
    app.link("reviewstart", "write", "update", "check", "judge", "save")

    x += 1500 + 80
    app.code(
        "summaries",
        "Collect summaries",
        "path_input",
        x,
        {"included": "select.included", "draft": "review.draft"},
        {"papers": "string"},
    )
    app.llm("path", "Reading path", "path", x + STEP, {"topic": topic, "papers": "summaries.papers"}, 0.3)
    app.code(
        "assemble",
        "Assemble",
        "assemble",
        x + STEP * 2,
        {
            "topic": topic,
            "papers": "parse.papers",
            "decisions": "final.decisions",
            "record": "select.record",
            "draft": "review.draft",
            "verdict": "review.verdict",
            "issues": "review.issues",
            "minor": "review.minor",
            "path": "path.text",
            "notes": "parse.notes",
        },
        {"output": "string", "status": "string"},
    )
    app.answer("answer", "Answer", x + STEP * 3, "{{#assemble.output#}}")
    nothing = "No paper in this date range met the rules for inclusion. Try a wider date range or topic."
    app.answer("nothing", "Nothing found", STEP * 12 + 340, nothing, 360)

    app.link(
        "start",
        "plan",
        "queries",
        "search",
        "parse",
        "screen",
        "merge",
        "rescreen",
        "final",
        "select",
        "found",
    )
    app.link("found", "review", handle="true")
    app.link("found", "nothing", handle="false")
    app.link("review", "summaries", "path", "assemble", "answer")
    return app


def frontend() -> App:
    """A chat window for the Python service."""
    app = App("Literature review (front end)", "Sends the topic to the Python service and shows the review.")
    app.environment = [
        {
            "id": name.lower(),
            "name": name,
            "value": value,
            "value_type": kind,
            "description": description,
            "selector": ["env", name],
        }
        for name, value, kind, description in (
            (
                "API_URL",
                "http://host.docker.internal:8000",
                "string",
                "Address of `python -m litreview serve`",
            ),
            ("API_TOKEN", "none", "secret", "Same value as LITREVIEW_API_TOKEN, or leave as it is"),
        )
    ]
    app.start()
    answer = {"job_id": "string", "state": "string", "message": "string"}
    headers = "Authorization:Bearer {{#env.API_TOKEN#}}"
    app.code(
        "prepare",
        "Prepare request",
        "prepare_request",
        STEP,
        {
            "topic": "sys.query",
            "date_from": "start.date_from",
            "date_to": "start.date_to",
            "notes": "start.notes",
        },
        {"body": "string"},
    )
    app.http(
        "submit",
        "Start review",
        STEP * 2,
        "post",
        "{{#env.API_URL#}}/reviews",
        headers=headers,
        body={"type": "json", "data": [{"id": "body", "type": "text", "value": "{{#prepare.body#}}"}]},
        retry=False,  # sending this twice would start two reviews
    )
    app.code(
        "started",
        "Read reply",
        "read_job",
        STEP * 3,
        {"body": "submit.body", "status_code": "submit.status_code"},
        answer,
    )
    state = {name: ("started", name) for name in answer}
    app.loop("wait", "Wait for the review", STEP * 4, 40, state, ("state", "is not", "running"), 940)
    url = "{{#env.API_URL#}}/reviews/{{#wait.job_id#}}"
    app.http("poll", "Ask for the result", 100, "get", url, "wait", 60, params="wait:45", headers=headers)
    app.code(
        "read",
        "Read result",
        "read_job",
        380,
        {
            "body": "poll.body",
            "status_code": "poll.status_code",
            "job_id": "wait.job_id",
            "message": "wait.message",
        },
        answer,
        "wait",
        60,
    )
    app.assign("keep", "Save state", 660, "wait", {name: f"read.{name}" for name in answer}, 60)
    app.link("waitstart", "poll", "read", "keep")
    app.answer("answer", "Answer", STEP * 4 + 1020, "{{#wait.message#}}")
    app.link("start", "prepare", "submit", "started", "wait", "answer")
    return app


class _Dumper(yaml.SafeDumper):
    pass


_Dumper.ignore_aliases = lambda self, data: True
_Dumper.add_representer(
    str,
    lambda dumper, text: dumper.represent_scalar(
        "tag:yaml.org,2002:str", text, style="|" if "\n" in text else None
    ),
)


def to_yaml(app: App) -> str:
    return yaml.dump(app.document(), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=110)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--provider", default=PROVIDER, help="Dify model provider ID")
    parser.add_argument("--model", default=MODEL, help="model name as set up in Dify")
    args = parser.parse_args()
    for name, app in {"native": native(args.provider, args.model), "frontend": frontend()}.items():
        (HERE / f"{name}.yml").write_text(to_yaml(app), encoding="utf-8", newline="\n")
        print(f"dify/{name}.yml: {len(app.nodes)} nodes")
