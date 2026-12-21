"""Regression tests for the ``classic`` flags of the pluralization rules in
``textblob.en.inflect`` at lines 164, 167, 171, 177, 181, 187, 191, 194.

Each test calls :func:`pluralize` with ``classical=False`` so that a rule
whose ``classic`` flag was flipped is either wrongly skipped (general rules)
or wrongly applied (classical-only rules).
"""

import pytest

from textblob.en.inflect import pluralize


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("man", "men"),
        ("woman", "women"),
    ],
)
def test_non_classical_man_rule(word, expected):
    """Line 164: ``man$`` -> ``men`` is a general (non-classic) rule."""
    assert pluralize(word, classical=False) == expected


def test_non_classical_tooth_rule():
    """Line 167: ``tooth$`` -> ``teeth`` is a general (non-classic) rule."""
    assert pluralize("tooth", classical=False) == "teeth"


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("analysis", "analyses"),
        ("basis", "bases"),
        ("crisis", "crises"),
    ],
)
def test_non_classical_is_rule(word, expected):
    """Line 171: ``([csx])is$`` -> ``\\1es`` is a general rule."""
    assert pluralize(word, classical=False) == expected


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("datum", "data"),
        ("stratum", "strata"),
        ("bacterium", "bacteria"),
    ],
)
def test_non_classical_um_a_rule(word, expected):
    """Line 177: ``um$`` -> ``a`` for ``um-a`` is a general rule."""
    assert pluralize(word, classical=False) == expected


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("amoeba", "amoebas"),
        ("formula", "formulas"),
    ],
)
def test_non_classical_a_ae_classical_rule(word, expected):
    """Line 181: ``a$`` -> ``ae`` for ``a-ae-classical`` is classical only."""
    assert pluralize(word, classical=False) == expected


def test_non_classical_ieu_rule():
    """Line 187: ``ieu$`` -> ``ieu`` is a classical-only rule."""
    assert pluralize("adieu", classical=False) == "adieus"


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("dogma", "dogmas"),
        ("schema", "schemas"),
    ],
)
def test_non_classical_a_ata_classical_rule(word, expected):
    """Line 191: ``a$`` -> ``ata`` for ``a-ata-classical`` is classical only."""
    assert pluralize(word, classical=False) == expected


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("solo", "soloes"),
        ("tempo", "tempoes"),
    ],
)
def test_non_classical_o_i_classical_rule(word, expected):
    """Line 194: ``o$`` -> ``i`` for ``o-i-classical`` is classical only."""
    assert pluralize(word, classical=False) == expected