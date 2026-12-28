from _shared import json


def main(topic: str, date_from: str, date_to: str, notes: str = "") -> dict:
    body = {"topic": topic, "date_from": date_from.strip(), "date_to": date_to.strip(), "notes": notes or ""}
    return {"body": json.dumps(body, ensure_ascii=False)}
