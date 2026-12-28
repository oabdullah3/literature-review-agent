"""Runs the native Dify workflow through Dify's API and records it in the same format as a Python run."""

from __future__ import annotations

import json
from collections.abc import Callable, Iterable, Iterator

import httpx

from .models import Request, RunRecord

RECORD_NODE = "Select papers"  # the node in dify/native.yml whose output holds the decisions
VERDICT_NODE = "Assemble"


class DifyError(Exception):
    pass


def read_events(lines: Iterable[str]) -> Iterator[dict]:
    """Parse a server-sent event stream. Pings and other lines without JSON data are skipped."""
    for line in lines:
        if line.startswith("data:"):
            try:
                event = json.loads(line[5:])
            except ValueError:
                continue
            if isinstance(event, dict):
                yield event


def run_workflow(
    request: Request,
    base_url: str,
    api_key: str,
    model: str,
    progress: Callable[[str], None] = lambda message: None,
    transport: httpx.BaseTransport | None = None,
) -> tuple[str, RunRecord]:
    body = {
        "query": request.topic,
        "inputs": {
            "date_from": request.date_from.isoformat(),
            "date_to": request.date_to.isoformat(),
            "notes": request.notes,
        },
        "response_mode": "streaming",
        "user": "litreview",
    }
    answer, selection, status, finished = "", {}, "provisional", None
    client = httpx.Client(timeout=httpx.Timeout(30, read=600), transport=transport)
    headers = {"Authorization": f"Bearer {api_key}"}
    url = f"{base_url.rstrip('/')}/chat-messages"
    try:
        with client, client.stream("POST", url, json=body, headers=headers) as response:
            if response.status_code != 200:
                response.read()
                raise DifyError(f"Dify answered HTTP {response.status_code}: {response.text[:300]}")
            for event in read_events(response.iter_lines()):
                kind, data = event.get("event"), event.get("data") or {}
                if kind == "message":
                    answer += event.get("answer", "")
                elif kind == "node_started" and data.get("title"):
                    progress(f"Dify: {data['title']}")
                elif kind == "node_finished" and data.get("title") == RECORD_NODE:
                    selection = json.loads((data.get("outputs") or {}).get("record") or "{}")
                elif kind == "node_finished" and data.get("title") == VERDICT_NODE:
                    status = (data.get("outputs") or {}).get("status", status)
                elif kind == "workflow_finished":
                    finished = data
                elif kind == "error":
                    raise DifyError(event.get("message") or "Dify reported an error without a message")
    except httpx.TransportError as error:
        raise DifyError(f"could not reach Dify at {base_url}: {error or type(error).__name__}") from error
    if finished is None:
        raise DifyError("the stream ended before the workflow finished")
    if finished.get("status") != "succeeded":
        raise DifyError(
            f"the workflow {finished.get('status')}: {finished.get('error') or 'no reason given'}"
        )
    record = RunRecord(
        system="dify",
        model=model,
        topic=request.topic,
        candidates=selection.get("candidates", []),
        decisions=selection.get("decisions", {}),
        status=status if selection.get("included") else "empty",
        tokens=finished.get("total_tokens") or 0,
        seconds=round(finished.get("elapsed_time") or 0, 1),
    )
    return answer, record
