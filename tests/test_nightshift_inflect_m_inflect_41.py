"""Tests for the non-classical plural rules in ``plural_rules[0]``.

Lines 77-80 of ``src/textblob/en/inflect.py`` declare the indefinite
article/demonstrative rules. Their ``classic`` flag is ``False``, meaning the
rules apply in both classical and non-classical mode. These tests pin the
exact results with ``classical=False`` so that flipping any flag to ``True``
(making the rule classical-only) is caught.
"""

import pytest

from textblob.en.inflect import pluralize


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("a", "some"),
        ("an", "some"),
        ("this", "these"),
        ("that", "those"),
        ("any", "all"),
    ],
)
def test_indefinite_article_rules_apply_in_non_classical_mode(word, expected):
    """plural_rules[0] entries (lines 77-80) are not classical-only."""
    assert pluralize(word, classical=False) == expected


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("a", "some"),
        ("an", "some"),
        ("this", "these"),
        ("that", "those"),
        ("any", "all"),
    ],
)
def test_indefinite_article_rules_apply_in_classical_mode(word, expected):
    """The same rules must still fire in the default classical mode."""
    assert pluralize(word, classical=True) == expected
    assert pluralize(word) == expected