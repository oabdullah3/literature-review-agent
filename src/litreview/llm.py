"""A small client for any OpenAI-compatible chat API, with checked JSON output."""

from __future__ import annotations

import json
import re
import threading
import time
from collections.abc import Callable
from typing import TypeVar

import httpx
from pydantic import BaseModel, ValidationError

from .config import Settings

T = TypeVar("T", bound=BaseModel)
RETRY_STATUS = {408, 429, 500, 502, 503, 504}
MAX_WAIT = 60.0


class LLMError(Exception):
    """The model service could not be used (bad key, limit reached, network down)."""


class LLMOutputError(Exception):
    """The model answered, but never in the shape that was asked for."""


def extract_json(text: str) -> dict:
    """Return the first complete JSON object in a reply, ignoring reasoning, prose and code fences."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    decoder = json.JSONDecoder(strict=False)
    for match in re.finditer(r"\{", text):
        try:
            value, _ = decoder.raw_decode(text, match.start())
        except ValueError:
            continue
        if isinstance(value, dict) and value:
            return value
    raise ValueError("the reply contains no complete JSON object")


class LLM:
    def __init__(
        self,
        settings: Settings,
        transport: httpx.BaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
        retries: int = 4,
    ):
        headers = {"Authorization": f"Bearer {settings.api_key}"} if settings.api_key else {}
        self.settings = settings
        self.usage: dict[str, dict[str, int]] = {}
        self._client = httpx.Client(headers=headers, timeout=settings.timeout, transport=transport)
        self._sleep = sleep
        self._retries = retries
        self._json_mode = True
        self._lock = threading.Lock()

    def structured(
        self,
        step: str,
        system: str,
        user: str,
        schema: type[T],
        check: Callable[[T], str | None] | None = None,
        temperature: float = 0.2,
        attempts: int = 3,
    ) -> T:
        """Ask for JSON matching `schema`. A bad reply is sent back with the reason it was rejected."""
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        problem = ""
        for _ in range(attempts):
            reply = self._chat(step, messages, temperature)
            try:
                value = schema.model_validate(extract_json(reply))
                problem = (check(value) if check else None) or ""
                if not problem:
                    return value
            except ValidationError as error:
                problem = "; ".join(f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in error.errors()[:5])
            except ValueError as error:
                problem = str(error)
            messages = messages[:2] + [
                {"role": "assistant", "content": reply or "(empty reply)"},
                {
                    "role": "user",
                    "content": f"That reply was rejected: {problem}. Send the corrected JSON only.",
                },
            ]
        raise LLMOutputError(f"{step}: no usable reply after {attempts} attempts ({problem})")

    def _chat(self, step: str, messages: list[dict], temperature: float) -> str:
        failure = ""
        attempt = 0
        while attempt <= self._retries:
            json_mode = self._json_mode
            body = {
                "model": self.settings.model,
                "messages": messages,
                "temperature": temperature,
                **self.settings.extra_body,
            }
            if json_mode:
                body["response_format"] = {"type": "json_object"}
            retry_after = None
            try:
                response = self._client.post(f"{self.settings.base_url}/chat/completions", json=body)
            except httpx.TransportError as error:
                failure = f"could not reach {self.settings.base_url}: {error or type(error).__name__}"
            else:
                status, data = response.status_code, _json(response)
                # OpenRouter can report an upstream failure inside a 200 response.
                error = data.get("error")
                if status == 200 and error:
                    code = error.get("code") if isinstance(error, dict) else None
                    status = code if isinstance(code, int) else 502
                if status == 200 and data.get("choices"):
                    self._count(step, data.get("usage") or {})
                    return (data["choices"][0].get("message") or {}).get("content") or ""
                failure = f"HTTP {status}: {_message(error, response.text)}"
                if status == 400 and json_mode and "response_format" in failure:
                    self._json_mode = False  # this model has no JSON mode; the prompt still asks for JSON
                    continue
                if status not in RETRY_STATUS and status != 200:
                    raise LLMError(f"the model service refused the request. {failure}")
                retry_after = response.headers.get("retry-after")
            attempt += 1
            if attempt <= self._retries:
                self._sleep(_wait(retry_after, attempt))
        raise LLMError(f"the model service failed {self._retries + 1} times. Last error: {failure}")

    def _count(self, step: str, usage: dict) -> None:
        with self._lock:
            total = self.usage.setdefault(step, {"calls": 0, "input_tokens": 0, "output_tokens": 0})
            total["calls"] += 1
            total["input_tokens"] += usage.get("prompt_tokens") or 0
            total["output_tokens"] += usage.get("completion_tokens") or 0


def _json(response: httpx.Response) -> dict:
    try:
        data = response.json()
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def _message(error: object, fallback: str) -> str:
    text = error.get("message") if isinstance(error, dict) else error
    return str(text or fallback or "no details given")[:300]


def _wait(retry_after: str | None, attempt: int) -> float:
    try:
        return min(max(float(retry_after), 0.0), MAX_WAIT) if retry_after else min(2.0**attempt, MAX_WAIT)
    except ValueError:
        return min(2.0**attempt, MAX_WAIT)
