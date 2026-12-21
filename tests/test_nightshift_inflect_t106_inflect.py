import pytest

from textblob.en.inflect import singularize


@pytest.mark.parametrize(
    ("plural", "singular"),
    [
        ("synopses", "synopsis"),
        ("bases", "basis"),
        ("diagnoses", "diagnosis"),
        ("parentheses", "parenthesis"),
        ("prognoses", "prognosis"),
        ("theses", "thesis"),
    ],
)
def test_singularize_ses_with_unmatched_optional_groups(plural, singular):
    """Unused optional backreferences must be dropped from the replacement."""
    assert singularize(plural) == singular


def test_synopses_does_not_leak_unmatched_backreference():
    result = singularize("synopses")
    assert result == "synopsis"
    assert "\\2" not in result


def test_bases_does_not_leak_unmatched_backreference():
    result = singularize("bases")
    assert result == "basis"
    assert "\\2" not in result