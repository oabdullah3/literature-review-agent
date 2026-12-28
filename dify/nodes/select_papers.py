from _shared import json


def main(decisions: str, papers: str) -> dict:
    """Take the twelve most relevant included papers into the review."""
    decisions, papers = json.loads(decisions), json.loads(papers)
    chosen = [p for p in papers if decisions.get(p["id"], {}).get("decision") == "include"]
    chosen = sorted(chosen, key=lambda p: -decisions[p["id"]]["relevance"])[:12]
    ids = [p["id"] for p in chosen]
    return {
        "included": json.dumps(
            [{k: p[k] for k in ("id", "title", "abstract")} for p in chosen], ensure_ascii=False
        ),
        "count": len(ids),
        "targets": ", ".join(ids + ["synthesis"]),
        "record": json.dumps(
            {
                "candidates": [p["id"] for p in papers],
                "decisions": {k: d["decision"] for k, d in decisions.items()},
                "included": ids,
            }
        ),
    }
