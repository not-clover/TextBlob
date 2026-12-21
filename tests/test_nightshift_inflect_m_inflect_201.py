"""Regression tests for plural_rules entries in src/textblob/en/inflect.py.

Each targeted rule stores ``False`` in its ``classic`` slot, meaning the rule
must also apply when ``pluralize(..., classical=False)`` is requested.  The
tests below assert the exact non-classical plurals so that flipping any of
those flags to ``True`` (which silently disables the rule outside classical
mode) is caught.
"""

from textblob.en.inflect import pluralize


def test_ss_rule_applies_in_non_classical_mode():
    # line 201: ["ss$", "sses", None, False]
    assert pluralize("class", classical=False) == "classes"
    assert pluralize("kiss", classical=False) == "kisses"


def test_x_rule_applies_in_non_classical_mode():
    # line 202: ["x$", "xes", None, False]
    assert pluralize("box", classical=False) == "boxes"
    assert pluralize("fox", classical=False) == "foxes"


def test_arf_rule_applies_in_non_classical_mode():
    # line 207: ["arf$", "arves", None, False]
    assert pluralize("scarf", classical=False) == "scarves"
    assert pluralize("wharf", classical=False) == "wharves"


def test_ife_rule_applies_in_non_classical_mode():
    # line 209: ["([nlw]i)fe$", "\\1ves", None, False]
    assert pluralize("knife", classical=False) == "knives"
    assert pluralize("wife", classical=False) == "wives"
    assert pluralize("life", classical=False) == "lives"


def test_proper_noun_y_rule_applies_in_non_classical_mode():
    # line 215: ["([A-Z].*)y$", "\\1ys", None, False]
    assert pluralize("Mary", classical=False) == "Marys"
    assert pluralize("Germany", classical=False) == "Germanys"


def test_y_rule_applies_in_non_classical_mode():
    # line 217: ["y$", "ies", None, False]
    assert pluralize("city", classical=False) == "cities"
    assert pluralize("story", classical=False) == "stories"


def test_vowel_o_rule_applies_in_non_classical_mode():
    # line 223: ["([aeiou])o$", "\\1os", None, False]
    assert pluralize("video", classical=False) == "videos"
    assert pluralize("radio", classical=False) == "radios"
    assert pluralize("kangaroo", classical=False) == "kangaroos"


def test_default_plural_rule_applies_in_non_classical_mode():
    # line 227: ["$", "s", None, False]
    assert pluralize("cat", classical=False) == "cats"
    assert pluralize("dog", classical=False) == "dogs"