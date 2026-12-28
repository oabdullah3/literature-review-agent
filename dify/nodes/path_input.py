from _shared import json


def main(included: str, draft: str) -> dict:
    """The reading path is planned from the finished summaries."""
    draft = json.loads(draft)
    papers = [
        {"id": p["id"], "title": p["title"], "summary": draft.get(p["id"], "")} for p in json.loads(included)
    ]
    return {"papers": json.dumps(papers, ensure_ascii=False)}
