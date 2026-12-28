import time


def main() -> dict:
    """arXiv asks for at least three seconds between requests."""
    time.sleep(3)
    return {"ok": 1}
