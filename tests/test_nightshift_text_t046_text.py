import pytest

from textblob._text import Score


def test_score_omitted_assessments_are_independent_empty_lists():
    first = Score(0.5, 0.75)
    second = Score(-0.25, 0.125)

    assert first == (0.5, 0.75)
    assert second == (-0.25, 0.125)
    assert first.assessments == []
    assert second.assessments == []
    assert first.assessments is not second.assessments

    first.assessments.append(("great", 0.5, 0.75, "mood"))
    assert second.assessments == []


def test_score_retains_supplied_assessments_without_adding_them_to_tuple():
    assessments = [
        ("great", 0.8, 0.9, "mood"),
        ("!", 0.0, 0.0, "irony"),
    ]

    score = Score(0.1, 0.2, assessments=assessments)

    assert score == (0.1, 0.2)
    assert len(score) == 2
    assert score.assessments is assessments
    assert score.assessments == [
        ("great", 0.8, 0.9, "mood"),
        ("!", 0.0, 0.0, "irony"),
    ]


@pytest.mark.parametrize(
    ("polarity", "subjectivity"),
    [(0.0, 0.0), (-1.0, 1.0), (1.0, 0.5)],
)
def test_score_with_explicit_none_assessments_has_independent_empty_list(
    polarity, subjectivity
):
    first = Score(polarity, subjectivity, assessments=None)
    second = Score(polarity, subjectivity, assessments=None)

    assert first == (polarity, subjectivity)
    assert first.assessments == []
    assert second.assessments == []
    assert first.assessments is not second.assessments
