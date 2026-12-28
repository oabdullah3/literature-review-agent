import json

import httpx
import pytest
from pydantic import BaseModel

from litreview.config import Settings
from litreview.llm import LLM, LLMError, LLMOutputError, extract_json


class Answer(BaseModel):
    value: int


def chat(content, **extra):
    return httpx.Response(200, json={"choices": [{"message": {"content": content}}], **extra})


def client(*responses, waits=None):
    queue, sent = list(responses), []

    def handler(request):
        sent.append(json.loads(request.content))
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item

    waits = [] if waits is None else waits
    llm = LLM(Settings("http://m.test/v1", "m"), httpx.MockTransport(handler), sleep=waits.append, retries=2)
    return llm, sent


@pytest.mark.parametrize(
    "text",
    [
        '{"value": 1}',
        'Here you go:\n```json\n{"value": 1}\n```\nDone.',
        '<think>maybe {"value": 9}</think>{"value": 1}',
        'Using {braces} first. {"value": 1} {"value": 2}',
    ],
)
def test_extract_json_finds_the_first_object(text):
    assert extract_json(text) == {"value": 1}


@pytest.mark.parametrize("text", ["", "no json", '{"value": 1', "{}"])
def test_extract_json_rejects_text_without_a_complete_object(text):
    with pytest.raises(ValueError):
        extract_json(text)


def test_bad_reply_is_sent_back_with_the_reason():
    llm, sent = client(chat('{"value": "x"}'), chat('{"value": 2}'))
    assert llm.structured("s", "sys", "user", Answer).value == 2
    assert "value:" in sent[1]["messages"][-1]["content"]


def test_check_can_reject_a_valid_shape():
    llm, _ = client(chat('{"value": 1}'), chat('{"value": 2}'))
    assert llm.structured("s", "sys", "u", Answer, lambda a: "too small" if a.value < 2 else None).value == 2


def test_gives_up_after_the_allowed_attempts():
    llm, sent = client(chat("no"), chat("no"))
    with pytest.raises(LLMOutputError):
        llm.structured("s", "sys", "u", Answer, attempts=2)
    assert len(sent) == 2


def test_retries_rate_limits_and_dropped_connections():
    waits = []
    llm, _ = client(
        httpx.Response(429, headers={"retry-after": "7"}),
        httpx.ConnectError("down"),
        chat('{"value": 3}'),
        waits=waits,
    )
    assert llm.structured("s", "sys", "u", Answer).value == 3
    assert waits == [7.0, 4.0]


def test_upstream_error_inside_a_200_is_retried():
    llm, _ = client(
        httpx.Response(200, json={"error": {"code": 502, "message": "upstream"}}), chat('{"value": 3}')
    )
    assert llm.structured("s", "sys", "u", Answer).value == 3


def test_wrong_key_fails_at_once():
    llm, sent = client(httpx.Response(401, json={"error": {"message": "bad key"}}))
    with pytest.raises(LLMError, match="bad key"):
        llm.structured("s", "sys", "u", Answer)
    assert len(sent) == 1


def test_json_mode_is_dropped_for_models_without_it():
    llm, sent = client(
        httpx.Response(400, json={"error": {"message": "response_format is not supported"}}),
        chat('{"value": 1}'),
        chat('{"value": 1}'),
    )
    llm.structured("s", "sys", "u", Answer)
    llm.structured("s", "sys", "u", Answer)
    assert ["response_format" in body for body in sent] == [True, False, False]


def test_usage_adds_up_per_step():
    usage = {"prompt_tokens": 10, "completion_tokens": 4}
    llm, _ = client(chat('{"value": 1}', usage=usage), chat('{"value": 1}', usage=usage))
    llm.structured("a", "sys", "u", Answer)
    llm.structured("a", "sys", "u", Answer)
    assert llm.usage == {"a": {"calls": 2, "input_tokens": 20, "output_tokens": 8}}
