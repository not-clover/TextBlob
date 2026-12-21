"""Tests for the dedicated uncountable-noun exit in ``singularize``.

Line 873 of ``src/textblob/en/inflect.py`` is the ``if w.endswith(lower):``
guard inside the ``singular_uncountable`` loop.  It returns the original
word object unchanged before any suffix-stripping rule can run.
"""

import pytest

from textblob.en.inflect import singular_uncountable, singularize


def test_mathematics_returned_unchanged_at_uncountable_exit():
    # "mathematics" is uncountable; without the dedicated exit the final
    # ``s$`` rule in singular_rules would strip its last letter and return
    # "mathematic".
    assert singularize("mathematics") == "mathematics"


def test_mixed_case_information_preserves_original_casing():
    # The exit returns the original ``word`` argument, not ``lower``, so
    # mixed-case uncountables keep their casing.
    assert singularize("Information") == "Information"


@pytest.mark.parametrize(
    "word",
    [
        "advice",
        "equipment",
        "happiness",
        "knowledge",
        "luggage",
        "software",
        "understanding",
        "water",
    ],
)
def test_other_uncountable_nouns_returned_unchanged(word):
    assert word in singular_uncountable
    assert singularize(word) == word