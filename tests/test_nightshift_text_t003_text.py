import pytest

from textblob._text import isnumeric


@pytest.mark.parametrize(
    "value",
    [
        "42",
        "-7",
        "0",
        "3.14159",
        "-0.5",
        "1e3",
        "-2.5E-4",
    ],
)
def test_isnumeric_returns_true_for_numeric_strings(value):
    assert isnumeric(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "  42  ",
        "\t-3.14\n",
    ],
)
def test_isnumeric_accepts_surrounding_whitespace(value):
    assert isnumeric(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "nan",
        "NaN",
        "inf",
        "-Infinity",
    ],
)
def test_isnumeric_accepts_nan_and_infinity(value):
    assert isnumeric(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "not-a-number",
        "12abc",
        "1,000",
        "",
        " ",
    ],
)
def test_isnumeric_returns_false_for_invalid_strings(value):
    assert isnumeric(value) is False


def test_isnumeric_accepts_integer_objects():
    assert isnumeric(17) is True