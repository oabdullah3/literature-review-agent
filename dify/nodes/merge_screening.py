from _shared import json, re, read_json


def main(replies: list, papers: str, earlier: str = "{}") -> dict:
    """Keep valid decisions about real papers, and batch up every paper that still has none."""
    papers = json.loads(papers)
    known = {p["id"] for p in papers}
    decisions = json.loads(earlier)
    for reply in replies:
        for item in read_json(reply).get("decisions") or []:
            if not isinstance(item, dict):
                continue
            pid = re.sub(r"v\d+$", "", str(item.get("id", "")).strip())
            score = item.get("relevance")
            if (
                pid in known
                and pid not in decisions
                and item.get("decision") in ("include", "borderline", "exclude")
                and item.get("reason")
                and str(score) in ("1", "2", "3", "4", "5")
            ):
                decisions[pid] = {
                    "decision": item["decision"],
                    "relevance": int(score),
                    "reason": str(item["reason"]),
                    "theme": str(item.get("theme") or ""),
                }
    missing = [{k: p[k] for k in ("id", "title", "abstract")} for p in papers if p["id"] not in decisions]
    return {
        "decisions": json.dumps(decisions, ensure_ascii=False),
        "retry": [json.dumps(missing[i : i + 10], ensure_ascii=False) for i in range(0, len(missing), 10)],
    }
