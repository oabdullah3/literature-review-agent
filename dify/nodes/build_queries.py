from datetime import date

from _shared import json, re, read_json


def main(plan: str, topic: str, date_from: str, date_to: str) -> dict:
    """Turn the plan's plain terms into arXiv queries. The date filter always comes from the form."""
    start, end = date.fromisoformat(date_from.strip()), date.fromisoformat(date_to.strip())
    if start > end:
        raise ValueError("The start date is after the end date.")
    window = f"submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]"
    data = read_json(plan)

    queries = []
    for query in data.get("queries") or []:
        if not isinstance(query, dict):
            continue
        parts = []
        for group in query.get("all_of") or []:
            terms = [" ".join(re.sub(r"[^\w\s.+-]", " ", str(t)).split()) for t in group]
            fields = [f'{name}:"{t}"' for t in terms if t for name in ("ti", "abs")]
            if fields:
                parts.append(f"({' OR '.join(fields)})")
        if not parts:
            continue
        found = [c for c in query.get("categories") or [] if re.fullmatch(r"[a-z-]+(\.[A-Za-z-]+)?", str(c))]
        if found:
            parts.append(f"({' OR '.join('cat:' + c for c in found)})")
        queries.append(" AND ".join(parts + [window]))
    if not queries:  # no usable plan: search for the topic's own words
        words = [w for w in re.findall(r"[\w-]+", topic) if len(w) > 2][:4]
        if not words:
            raise ValueError("The topic is too short to search for.")
        queries = [" AND ".join([f'(ti:"{w}" OR abs:"{w}")' for w in words] + [window])]

    rules = {k: data.get(k) or [] for k in ("include", "borderline", "exclude", "themes")}
    if not rules["include"]:
        rules["include"] = [f"The main contribution is about {topic}."]
    return {"queries": queries[:4], "rules": json.dumps(rules, ensure_ascii=False)}
