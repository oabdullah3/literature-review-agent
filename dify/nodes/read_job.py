from _shared import json


def main(body: str, status_code: float, job_id: str = "", message: str = "") -> dict:
    """Read the service's answer. `state` stays "running" until there is something to show."""
    if message and not job_id:  # the review never started, so keep the first error
        return {"job_id": "", "state": "failed", "message": message}
    try:
        data = json.loads(body)
    except ValueError:
        data = {}
    if not isinstance(data, dict):
        data = {}
    if status_code == 0:
        text = "The review service stopped answering. Is `python -m litreview serve` still running?"
        return {"job_id": "", "state": "failed", "message": text}
    if status_code >= 400 or "id" not in data:
        detail = data.get("detail")
        if isinstance(detail, list):
            detail = "; ".join(str(d.get("msg", "")) for d in detail if isinstance(d, dict))
        text = f"The review service answered {int(status_code)}: {detail or 'no details given'}"
        return {"job_id": "", "state": "failed", "message": text}
    if data["status"] == "done":
        return {"job_id": data["id"], "state": "done", "message": data["markdown"]}
    if data["status"] == "failed":
        return {"job_id": data["id"], "state": "failed", "message": f"The review failed: {data['error']}"}
    return {
        "job_id": data["id"],
        "state": "running",
        "message": "The review is still running. Ask again later.",
    }
