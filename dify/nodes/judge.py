from _shared import json, read_json


def plain(text):
    text = text.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}))
    return " ".join(text.lower().split())


def main(reply: str, checked: str, problems: str, targets: str, minor: str) -> dict:
    """Decide the verdict. A complaint counts only if it quotes the draft and the reviewer stands by it."""
    checked, issues = json.loads(checked), json.loads(problems)
    # Points about sections that were rewritten since then no longer apply.
    minor = [i for i in json.loads(minor) if i["target"] not in checked]
    found = read_json(reply).get("issues")
    if not isinstance(found, list):
        return {
            "verdict": "UNCHECKED",
            "issues": json.dumps(issues, ensure_ascii=False),
            "targets": targets,
            "minor": json.dumps(minor, ensure_ascii=False),
        }
    for item in found:
        if not isinstance(item, dict):
            continue
        target, quote = str(item.get("target", "")), plain(str(item.get("quote") or ""))
        verdict = plain(str(item.get("verdict") or "wrong"))
        if target in checked and quote and quote in plain(checked[target]) and verdict != "fine":
            issue = {k: str(item.get(k) or "") for k in ("target", "problem", "fix", "quote")}
            (minor if verdict == "minor" else issues).append(issue)
    flagged = {i["target"] for i in issues}
    remaining = [t for t in targets.split(", ") if t in flagged]
    return {
        "verdict": "REVISE" if issues else "PASS",
        "issues": json.dumps(issues, ensure_ascii=False),
        "targets": ", ".join(remaining),
        "minor": json.dumps(minor, ensure_ascii=False),
    }
