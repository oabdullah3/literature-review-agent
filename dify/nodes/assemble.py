from _shared import json, re, read_json


def main(
    topic: str,
    papers: str,
    decisions: str,
    record: str,
    draft: str,
    verdict: str,
    issues: str,
    minor: str,
    path: str,
    notes: str,
) -> dict:
    """Build the answer. Titles, dates, links and counts come from arXiv records, never from a model."""
    papers = {p["id"]: p for p in json.loads(papers)}
    decisions, draft, included = json.loads(decisions), json.loads(draft), json.loads(record)["included"]

    def link(match):
        pid = re.sub(r"v\d+$", "", match.group(0))
        return f"[{pid}]({papers[pid]['link']})" if pid in papers else match.group(0)

    status = "passed" if verdict == "PASS" else "provisional"
    lines = [f"# Literature review: {topic}", ""]
    if status == "provisional":
        lines += ["> **Provisional.** Some problems were still open when the review stopped.", ""]
    lines += ["## Papers", ""]
    for pid in included:
        paper, decision = papers[pid], decisions[pid]
        authors = ", ".join(paper["authors"][:3]) + (" et al." if len(paper["authors"]) > 3 else "")
        lines += [
            f"### {paper['title']}",
            "",
            f"[{pid}]({paper['link']}) · {paper['published']} · {authors}",
            "",
            f"**Theme:** {decision['theme'] or 'none given'}  ",
            f"**Why it is included:** {decision['reason']}",
            "",
            draft.get(pid) or "*No summary was produced for this paper.*",
            "",
        ]
    arxiv_id = r"\b\d{4}\.\d{4,5}(?:v\d+)?\b"
    synthesis = re.sub(rf"\[((?:{arxiv_id}[,;\s]*)+)\]", r"(\1)", draft.get("synthesis", ""))
    lines += ["## How the papers fit together", "", re.sub(arxiv_id, link, synthesis), ""]

    plan = read_json(path)
    steps = [s for s in plan.get("steps") or [] if isinstance(s, dict)]
    if sorted(str(s.get("id")) for s in steps) == sorted(included):
        lines += ["## Reading path for a beginner", "", "**Know first**", ""]
        known = [p for p in plan.get("prerequisites") or [] if isinstance(p, dict)]
        lines += [f"- **{p.get('concept', '')}:** {p.get('why', '')}" for p in known]
        lines += ["", "**Read in this order**", ""]
        for number, step in enumerate(steps, 1):
            paper = papers[step["id"]]
            lines += [
                f"{number}. [{paper['title']}]({paper['link']})",
                f"   - Why now: {step.get('why', '')}",
            ]
            lines += [f"   - Goal: {step.get('goal', '')}"]
        lines += ["", f"**Open question:** {plan.get('question', '')}", ""]

    kinds = [d["decision"] for d in decisions.values()]
    lines += [
        "## Coverage and limits",
        "",
        f"- {len(papers)} papers found, {len(decisions)} screened: {kinds.count('include')} included, "
        f"{kinds.count('borderline')} borderline, {kinds.count('exclude')} excluded.",
    ]
    missing = [p for p in papers if p not in decisions]
    if missing:
        lines.append(f"- Not screened, because the model gave no valid answer: {', '.join(missing)}.")
    if kinds.count("include") > len(included):
        lines.append(f"- Only the {len(included)} most relevant included papers were summarised.")
    lines += [f"- {note}" for note in json.loads(notes)]
    lines.append("- Based on titles and abstracts only. No full paper was read.")
    open_issues = json.loads(issues)
    if status == "provisional" and open_issues:
        lines += ["", "## Open problems", ""] + [f"- {i['target']}: {i['problem']}" for i in open_issues]
    points = json.loads(minor)
    if points:
        lines += ["", "## Minor wording points", "", "Noted by the reviewer, but not seen as misleading.", ""]
        lines += [f"- {i['target']}: {i['problem']}" for i in points]
    return {"output": "\n".join(lines), "status": status}
