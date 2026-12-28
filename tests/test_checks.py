import pytest
from conftest import make_paper

from litreview.checks import check_draft, numbers
from litreview.models import Draft

PAPER = make_paper(
    1, abstract="Accuracy rose from 21.9\\% to 1{,}250 points on two tasks, with 4.37M documents."
)


def problems(text):
    return [i.problem for i in check_draft(Draft(summaries={PAPER.id: text}), [PAPER], [PAPER.id])]


@pytest.mark.parametrize(
    "text",
    ["21.9% and 1,250 points", "1250 points on 2 tasks", "4.37 million documents", f"see {PAPER.id}v2"],
)
def test_numbers_from_the_abstract_are_accepted(text):
    assert problems(text) == []


@pytest.mark.parametrize("text", ["a 22% gain", "4.4M documents", "3 tasks"])
def test_other_numbers_are_flagged(text):
    assert len(problems(text)) == 1


def test_numbers_ignores_arxiv_ids():
    assert numbers("2609.04180v2 has 5") == {5.0: "5"}


def test_missing_section_is_flagged():
    assert problems("") == ["this section is missing"]


def test_synthesis_must_cite_every_paper_and_no_other():
    papers = [make_paper(1), make_paper(2)]
    draft = Draft(synthesis="Both [2609.00001] and [2609.99999] agree.")
    found = [i.problem for i in check_draft(draft, papers, ["synthesis"])]
    assert found == ["2609.99999 is not one of the reviewed papers", "2609.00002 is never cited"]
