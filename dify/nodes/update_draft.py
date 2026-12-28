from _shared import json, re, read_json

ID = r"\b\d{4}\.\d{4,5}(?:v\d+)?\b"
WORDS = "zero one two three four five six seven eight nine ten eleven twelve".split()


def numbers(text):
    text = re.sub(ID, " ", text).replace("{,}", ",")
    return {float(n.replace(",", "")): n for n in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", text)}


def main(reply: str, draft: str, included: str, targets: str) -> dict:
    """Accept text only for the requested sections, then run the checks that need no model."""
    papers = {p["id"]: p for p in json.loads(included)}
    targets = targets.split(", ")
    draft = json.loads(draft)
    data = read_json(reply)
    for item in data.get("summaries") or []:
        if isinstance(item, dict) and item.get("id") in targets and str(item.get("summary") or "").strip():
            draft[item["id"]] = str(item["summary"]).strip()
    if "synthesis" in targets and str(data.get("synthesis") or "").strip():
        draft["synthesis"] = str(data["synthesis"]).strip()

    problems = []

    def add(target, problem, fix, quote=""):
        problems.append({"target": target, "problem": problem, "fix": fix, "quote": quote})

    for target in targets:
        text = draft.get(target, "")
        if not text:
            add(target, "this section is missing", "write it")
            continue
        sources = papers.values() if target == "synthesis" else [papers[target]]
        source = " ".join(f"{p['title']} {p['abstract']}" for p in sources)
        known = set(numbers(source)) | {
            float(i) for i, w in enumerate(WORDS) if re.search(rf"\b{w}\b", source.lower())
        }
        for value, found in numbers(text).items():
            if value not in known:
                where = "any of the abstracts" if target == "synthesis" else "the abstract"
                add(
                    target,
                    f"the number {found} is not in {where}",
                    "remove it or copy the correct one",
                    found,
                )
        if target == "synthesis":
            cited = {re.sub(r"v\d+$", "", i) for i in re.findall(ID, text)}
            for unknown in sorted(cited - set(papers)):
                add(target, f"{unknown} is not one of the reviewed papers", "remove the citation", unknown)
            for uncited in sorted(set(papers) - cited):
                add(target, f"{uncited} is never cited", f"mention it as [{uncited}] where it fits")
    return {
        "draft": json.dumps(draft, ensure_ascii=False),
        "checked": json.dumps({t: draft.get(t, "") for t in targets}, ensure_ascii=False),
        "problems": json.dumps(problems, ensure_ascii=False),
    }
