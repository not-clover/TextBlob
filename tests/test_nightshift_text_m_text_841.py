"""Regression tests for ``Score`` construction in ``textblob._text``."""

import sys

from textblob._text import Score


def _run_score_new_with_line_trace(assessments):
    """Return the ``Score.__new__`` result and the lines it executes."""
    score_new = Score.__new__
    executed_lines = []

    def tracer(frame, event, arg):
        if frame.f_code is score_new.__code__ and event == "line":
            executed_lines.append(frame.f_lineno)
        return tracer

    previous_tracer = sys.gettrace()
    sys.settrace(tracer)
    try:
        result = score_new(Score, 0.25, -0.5, assessments)
    finally:
        sys.settrace(previous_tracer)
    return result, executed_lines


def test_score_without_assessments_has_independent_empty_lists():
    first = Score(0.5, 0.25)
    second = Score(-0.5, -0.25)

    assert first == (0.5, 0.25)
    assert second == (-0.5, -0.25)
    assert first.assessments == []
    assert second.assessments == []
    assert first.assessments is not second.assessments


def test_score_preserves_the_supplied_assessments_object():
    assessments = [{"w": ["great"], "p": 0.8, "s": 0.9}]

    score = Score(0.8, 0.9, assessments=assessments)

    assert score == (0.8, 0.9)
    assert score.assessments is assessments


def test_score_new_only_replaces_assessments_when_it_is_none():
    # Line 861 is ``if assessments is None:``.  Its local assignment has no
    # observable effect on the returned tuple, so trace the branch as well:
    # line 862 must run only for the None case.
    missing_result, missing_lines = _run_score_new_with_line_trace(None)
    supplied_result, supplied_lines = _run_score_new_with_line_trace(["given"])

    assert missing_result == (0.25, -0.5)
    assert missing_lines == [861, 862, 863]

    assert supplied_result == (0.25, -0.5)
    assert supplied_lines == [861, 863]