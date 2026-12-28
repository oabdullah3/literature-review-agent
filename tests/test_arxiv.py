from datetime import date

import httpx
import pytest
from conftest import feed, make_paper

from litreview.arxiv import Arxiv, ArxivError, build_query, parse_feed
from litreview.models import Query

START, END = date(2026, 8, 31), date(2026, 9, 4)


def service(*responses, waits=None):
    queue = list(responses)
    waits = [] if waits is None else waits
    return Arxiv(httpx.MockTransport(lambda r: queue.pop(0)), sleep=waits.append, retries=1)


def ok(*papers, total=None):
    return httpx.Response(200, text=feed(list(papers), total))


def test_query_syntax_comes_from_code():
    query = Query(all_of=[["pre-training", "corpus design"], ["LLM"]], categories=["cs.CL", "not a category"])
    assert build_query(query, START, END) == (
        '(ti:"pre-training" OR abs:"pre-training" OR ti:"corpus design" OR abs:"corpus design") AND '
        '(ti:"LLM" OR abs:"LLM") AND (cat:cs.CL) AND submittedDate:[202608310000 TO 202609042359]'
    )


def test_a_term_cannot_break_out_of_its_quotes():
    text = build_query(Query(all_of=[['x" OR submittedDate:[0 TO 9]']]), START, END)
    assert text.count("submittedDate:[") == 1 and 'ti:"x OR submittedDate 0 TO 9"' in text


def test_query_without_terms_is_rejected():
    with pytest.raises(ValueError):
        build_query(Query(all_of=[['"']]), START, END)


def test_feed_is_parsed_and_the_version_kept_only_in_the_link():
    total, [paper] = parse_feed(feed([make_paper(7, "Two\n  lines")], total=9))
    assert total == 9
    assert (paper.id, paper.title, paper.published) == ("2609.00007", "Two lines", "2026-09-01")
    assert paper.link.endswith("2609.00007v1")


def test_an_error_entry_is_not_a_paper():
    xml = feed([make_paper(1)]).replace("/abs/2609.00001v1", "/api/errors#bad")
    with pytest.raises(ArxivError):
        parse_feed(xml)


def test_collect_removes_duplicates_and_papers_outside_the_window():
    late = make_paper(3, published="2026-09-05")
    found, logs, cut = service(ok(make_paper(1), late), ok(make_paper(1), make_paper(2))).collect(
        ["a", "b"], START, END
    )
    assert [p.id for p in found] == ["2609.00001", "2609.00002"]
    assert [log.returned for log in logs] == [2, 2] and cut == 0


def test_the_limit_takes_papers_from_every_query():
    first, second = [make_paper(n) for n in (1, 2, 3)], [make_paper(n) for n in (4, 5, 6)]
    found, _, cut = service(ok(*first), ok(*second)).collect(["a", "b"], START, END, limit=4)
    assert [p.id[-1] for p in found] == ["1", "4", "2", "5"] and cut == 2


def test_requests_are_spaced_and_a_failed_query_does_not_stop_the_rest():
    waits = []
    down = httpx.Response(503)
    found, logs, _ = service(down, down, ok(make_paper(1)), waits=waits).collect(["a", "b"], START, END)
    assert len(found) == 1 and logs[0].error == "HTTP 503" and not logs[1].error
    assert waits == [6.0, 3.0]


def test_all_queries_failing_is_an_error():
    with pytest.raises(ArxivError):
        service(httpx.Response(503), httpx.Response(503)).collect(["a"], START, END)
