"""Tests for Score in textblob._text (target line 862)."""

from textblob._text import Score


def test_score_with_omitted_assessments_has_empty_list():
    score = Score(0.5, 0.75)

    assert score == (0.5, 0.75)
    assert len(score) == 2
    assert score[0] == 0.5
    assert score[1] == 0.75
    assert score.assessments == []
    assert isinstance(score.assessments, list)


def test_score_with_omitted_assessments_are_independent():
    first = Score(0.1, 0.2)
    second = Score(0.3, 0.4)

    assert first.assessments is not second.assessments

    first.assessments.append("great")
    assert first.assessments == ["great"]
    assert second.assessments == []


def test_score_with_explicit_assessments_retains_supplied_list():
    supplied = ["good", "bad"]
    score = Score(-0.25, 0.5, assessments=supplied)

    assert score.assessments is supplied
    assert score.assessments == ["good", "bad"]
    assert tuple(score) == (-0.25, 0.5)
    assert len(score) == 2


def test_score_with_explicit_assessments_as_positional_argument():
    supplied = ["excellent"]
    score = Score(0.9, 0.1, supplied)

    assert score.assessments is supplied
    assert score == (0.9, 0.1)
    assert len(score) == 2