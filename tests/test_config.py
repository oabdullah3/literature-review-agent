import json
import re
from pathlib import Path

import pytest

from litreview import cli
from litreview.config import ConfigError, Limits, load_env_file, load_limits, load_settings

ROOT = Path(__file__).parents[1]
CUSTOM = {
    "LITREVIEW_PROVIDER": "custom",
    "LITREVIEW_BASE_URL": "https://uni.test/v1",
    "LITREVIEW_MODEL": "uni-model",
    "LITREVIEW_API_KEY": "uni-key",
}


def read(tmp_path, text, env=None):
    path = tmp_path / "settings"
    path.write_text(text, encoding="utf-8")
    env = {} if env is None else env
    load_env_file(path, env)
    return env


def test_env_file_formats(tmp_path):
    text = """\ufeff# a comment

A=plain
B = spaced out
C="quoted # not a comment" # a comment
D='single'
E=value # a comment
F=no#comment
G=
H=   # only a comment
export I=exported
J={"thinking": {"type": "disabled"}}
K=a=b
"""
    assert read(tmp_path, text) == {
        "A": "plain",
        "B": "spaced out",
        "C": "quoted # not a comment",
        "D": "single",
        "E": "value",
        "F": "no#comment",
        "G": "",
        "H": "",
        "I": "exported",
        "J": '{"thinking": {"type": "disabled"}}',
        "K": "a=b",
    }


def test_variables_that_are_already_set_win(tmp_path):
    assert read(tmp_path, "A=file\nB=file", {"A": "terminal"}) == {"A": "terminal", "B": "file"}


def test_a_missing_env_file_is_fine(tmp_path):
    load_env_file(tmp_path / "none", {})


def test_a_broken_line_is_reported_without_showing_it(tmp_path):
    with pytest.raises(ConfigError, match="line 2") as error:
        read(tmp_path, "A=1\nsk-secret-key")
    assert "secret" not in str(error.value)


def test_an_env_file_in_another_encoding_is_reported(tmp_path):
    path = tmp_path / "settings"
    path.write_text("A=1", encoding="utf-16")
    with pytest.raises(ConfigError, match="UTF-8"):
        load_env_file(path, {})


def test_flags_win_over_the_environment():
    env = {"LITREVIEW_PROVIDER": "deepseek", "DEEPSEEK_API_KEY": "secret", "LITREVIEW_MODEL": "a"}
    settings = load_settings(model="b", env=env)
    assert (settings.model, settings.base_url) == ("b", "https://api.deepseek.com")
    assert "secret" not in repr(settings)


def test_custom_provider_and_timeout():
    settings = load_settings(env={**CUSTOM, "LITREVIEW_TIMEOUT": "42.5", "LITREVIEW_CONCURRENCY": "4"})
    assert (settings.base_url, settings.model, settings.api_key) == (
        "https://uni.test/v1",
        "uni-model",
        "uni-key",
    )
    assert (settings.timeout, settings.concurrency) == (42.5, 4)


def test_switching_provider_never_sends_its_key_to_the_usual_address():
    settings = load_settings("deepseek", env={**CUSTOM, "DEEPSEEK_API_KEY": "deep-key"})
    assert (settings.base_url, settings.api_key) == ("https://api.deepseek.com", "deep-key")
    assert settings.model == "deepseek-flash"


@pytest.mark.parametrize(
    "env",
    [
        {},
        {"LITREVIEW_PROVIDER": "nope"},
        {"LITREVIEW_PROVIDER": "ollama"},
        {"LITREVIEW_PROVIDER": "custom", "LITREVIEW_MODEL": "m"},
        {**CUSTOM, "LITREVIEW_CONCURRENCY": "0"},
        {**CUSTOM, "LITREVIEW_TIMEOUT": "nan"},
        {**CUSTOM, "LITREVIEW_EXTRA_BODY": "{"},
        {**CUSTOM, "LITREVIEW_EXTRA_BODY": "[1]"},
    ],
)
def test_incomplete_settings_are_reported(env):
    with pytest.raises(ConfigError):
        load_settings(env=env)


def test_limits_come_from_flags_then_the_environment_then_defaults():
    env = {"LITREVIEW_MAX_CANDIDATES": "50", "LITREVIEW_ROUNDS": "5", "LITREVIEW_BATCH_SIZE": ""}
    assert load_limits(env, rounds=1, summarised=None) == Limits(candidates=50, rounds=1)
    assert Limits().candidates == 200


@pytest.mark.parametrize("value", ["0", "-3", "ten", "2.5"])
def test_a_bad_limit_names_the_variable(value):
    with pytest.raises(ConfigError, match="LITREVIEW_MAX_PAPERS"):
        load_limits({"LITREVIEW_MAX_PAPERS": value})


def test_the_example_file_works_and_is_complete(tmp_path):
    """A new variable has to be added to env.example, and its defaults have to stay true."""
    text = (ROOT / "env.example").read_text(encoding="utf-8")
    env = read(tmp_path, text)
    assert load_settings(env=env).api_key == "your-openrouter-key"
    assert load_limits(env) == Limits()

    pattern = r"\b(?:LITREVIEW|OPENROUTER|DEEPSEEK|DIFY)_[A-Z_]+\b"
    source = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "src/litreview").glob("*.py"))
    documented = set(re.findall(rf"^(?:# )?({pattern})=", text, re.M))
    assert documented == set(re.findall(pattern, source))


def test_the_command_line_reads_dot_env(monkeypatch, tmp_path, model, llm, arxiv):
    (tmp_path / ".env").write_text(
        "\n".join(f"{k}={v}" for k, v in {**CUSTOM, "LITREVIEW_ROUNDS": "1"}.items()), encoding="utf-8"
    )
    used = []
    monkeypatch.setattr(cli, "LLM", lambda settings: used.append(settings) or llm)
    monkeypatch.setattr(cli, "Arxiv", lambda: arxiv)
    model.overrides["review"] = lambda prompt, call: {
        "issues": [{"target": "2609.00001", "quote": "Summary of", "problem": "p", "fix": "f"}]
    }

    def rounds(*flags):
        out = tmp_path / f"out{len(used)}"
        args = ["review", "LLM pretraining", "--from", "2026-08-31", "--to", "2026-09-04", "--out", str(out)]
        assert cli.main([*args, *flags]) == 0
        [result] = out.glob("*/run.json")
        return len(json.loads(result.read_text(encoding="utf-8"))["rounds"])

    assert rounds() == 1
    assert (used[0].base_url, used[0].api_key) == ("https://uni.test/v1", "uni-key")
    assert rounds("--rounds", "2") == 2
