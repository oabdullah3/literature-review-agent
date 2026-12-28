from html import unescape
from itertools import zip_longest

from _shared import json, re


def main(bodies: list, date_from: str, date_to: str) -> dict:
    """Merge the search results: unique papers inside the date window, in batches of ten."""
    results, failed = [], 0
    for xml in bodies:
        if "<feed" not in (xml or ""):
            failed += 1
            continue
        found = []
        for entry in re.findall(r"<entry>(.*?)</entry>", xml, re.S):

            def field(name, entry=entry):
                match = re.search(rf"<{name}[^>]*>(.*?)</{name}>", entry, re.S)
                return " ".join(unescape(match.group(1)).split()) if match else ""

            link = field("id")
            if "/abs/" not in link:
                failed += 1  # arXiv reports a bad query as an entry
                continue
            versioned = link.split("/abs/", 1)[1]
            found.append(
                {
                    "id": re.sub(r"v\d+$", "", versioned),
                    "title": field("title"),
                    "published": field("published")[:10],
                    "authors": [
                        " ".join(unescape(a).split()) for a in re.findall(r"<name>(.*?)</name>", entry)
                    ][:4],
                    "abstract": field("summary")[:1500],
                    "link": "https://arxiv.org/abs/" + versioned,
                }
            )
        results.append(found)
    if not results:
        raise ValueError("Every arXiv search failed. Try again in a few minutes.")

    unique = {}
    for row in zip_longest(*results):
        for paper in row:
            if paper and date_from.strip() <= paper["published"] <= date_to.strip():
                unique.setdefault(paper["id"], paper)
    papers = list(unique.values())[:100]
    short = [{k: p[k] for k in ("id", "title", "abstract")} for p in papers]
    notes = []
    if failed:
        notes.append(f"{failed} arXiv searches failed, so papers may be missing.")
    if len(unique) > len(papers):
        notes.append(
            f"{len(unique) - len(papers)} more papers were found but not screened, over the limit of 100."
        )
    return {
        "papers": json.dumps(papers, ensure_ascii=False),
        "batches": [json.dumps(short[i : i + 10], ensure_ascii=False) for i in range(0, len(short), 10)],
        "notes": json.dumps(notes),
    }
