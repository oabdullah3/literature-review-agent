"""Searching arXiv: build the query, fetch it politely, and keep only papers inside the date window."""

from __future__ import annotations

import re
import time
import xml.etree.ElementTree as ET
from collections.abc import Callable
from datetime import date
from itertools import zip_longest

import httpx

from .models import Paper, Query, SearchLog

API_URL = "https://export.arxiv.org/api/query"
PAUSE = 3.0  # arXiv asks for at least three seconds between requests
PAGE = 100
NS = {
    "a": "http://www.w3.org/2005/Atom",
    "o": "http://a9.com/-/spec/opensearch/1.1/",
}


class ArxivError(Exception):
    """No search could be completed."""


def build_query(query: Query, date_from: date, date_to: date) -> str:
    """Turn plain terms into an arXiv query. Always ends with the date filter."""
    parts = []
    for group in query.all_of:
        terms = [t for t in (re.sub(r"[^\w\s.+-]", " ", term).strip() for term in group) if t]
        fields = [f'{name}:"{" ".join(t.split())}"' for t in terms for name in ("ti", "abs")]
        if fields:
            parts.append(f"({' OR '.join(fields)})")
    if not parts:
        raise ValueError("a search needs at least one term")
    categories = [c for c in query.categories if re.fullmatch(r"[a-z-]+(\.[A-Za-z-]+)?", c)]
    if categories:
        parts.append(f"({' OR '.join(f'cat:{c}' for c in categories)})")
    parts.append(f"submittedDate:[{date_from:%Y%m%d}0000 TO {date_to:%Y%m%d}2359]")
    return " AND ".join(parts)


def parse_feed(xml: str) -> tuple[int, list[Paper]]:
    root = ET.fromstring(xml)
    papers = []
    for entry in root.findall("a:entry", NS):
        link = _text(entry, "a:id")
        if "/abs/" not in link:  # arXiv reports a bad query as an entry
            raise ArxivError(f"arXiv rejected the query: {_text(entry, 'a:summary')}")
        versioned = link.split("/abs/", 1)[1]
        papers.append(
            Paper(
                id=re.sub(r"v\d+$", "", versioned),
                title=_text(entry, "a:title"),
                published=_text(entry, "a:published")[:10],
                authors=[_text(author, "a:name") for author in entry.findall("a:author", NS)],
                abstract=_text(entry, "a:summary"),
                link=f"https://arxiv.org/abs/{versioned}",
            )
        )
    return int(root.findtext("o:totalResults", "0", NS)), papers


class Arxiv:
    def __init__(
        self,
        transport: httpx.BaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
        retries: int = 3,
    ):
        self._client = httpx.Client(
            headers={"User-Agent": "literature-review-agent/0.1"},
            timeout=60,
            transport=transport,
            follow_redirects=True,
        )
        self._sleep = sleep
        self._retries = retries
        self._started = False
        self._first_pages: dict[tuple[str, int], tuple[int, list[Paper]]] = {}

    def collect(
        self, queries: list[str], date_from: date, date_to: date, per_query: int = 200, limit: int = 200
    ) -> tuple[list[Paper], list[SearchLog], int]:
        """Run every query. Returns unique in-window papers, a log, and how many papers `limit` cut off."""
        logs, results = [], []
        for query in queries:
            log = SearchLog(query=query)
            try:
                log.total, papers = self._search(query, per_query)
                log.returned = len(papers)
                results.append(papers)
            except ArxivError as error:
                log.error = str(error)
            logs.append(log)
        if logs and all(log.error for log in logs):
            raise ArxivError(f"every arXiv search failed. Last error: {logs[-1].error}")

        unique: dict[str, Paper] = {}
        # Take results in turns, so a limit trims the tail of every query and not the whole last query.
        for row in zip_longest(*results):
            for paper in row:
                if paper and date_from.isoformat() <= paper.published <= date_to.isoformat():
                    unique.setdefault(paper.id, paper)
        kept = list(unique.values())[:limit]
        return kept, logs, len(unique) - len(kept)

    def count(self, query: str, per_query: int = 200) -> int:
        """How many papers match. The page it reads is kept, so `collect` doesn't fetch it again."""
        size = min(PAGE, per_query)
        page = self._fetch({"search_query": query, "start": 0, "max_results": size})
        self._first_pages[query, size] = page
        return page[0]

    def _search(self, query: str, wanted: int) -> tuple[int, list[Paper]]:
        papers: list[Paper] = []
        total = 0
        while len(papers) < wanted:
            size = min(PAGE, wanted - len(papers))
            kept = None if papers else self._first_pages.pop((query, size), None)
            total, page = kept or self._fetch(
                {"search_query": query, "start": len(papers), "max_results": size}
            )
            papers += page
            if not page or len(papers) >= total:
                break
        return total, papers

    def _fetch(self, params: dict) -> tuple[int, list[Paper]]:
        failure = ""
        for attempt in range(self._retries + 1):
            if self._started:
                self._sleep(PAUSE * 2**attempt)
            self._started = True
            try:
                response = self._client.get(API_URL, params=params)
                if response.status_code == 200:
                    return parse_feed(response.text)
                failure = f"HTTP {response.status_code}"
            except httpx.TransportError as error:
                failure = str(error) or type(error).__name__
            except ET.ParseError:
                failure = "arXiv sent an unreadable response"
        raise ArxivError(failure)


def _text(node: ET.Element, path: str) -> str:
    return " ".join((node.findtext(path, "", NS)).split())
