import json
import re


def read_json(text):
    """First complete JSON object in a model reply, or {} if there is none."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    for match in re.finditer(r"\{", text):
        try:
            value, _ = json.JSONDecoder(strict=False).raw_decode(text, match.start())
        except ValueError:
            continue
        if isinstance(value, dict) and value:
            return value
    return {}
