"""Tests for textblob._text.isnumeric (lines 67-71)."""

import pytest

from textblob._text import isnumeric


class _RaisesOnFloat:
    """Helper whose __float__ raises a non-ValueError exception."""

    def __init__(self, exc):
        self.exc = exc

    def __float__(self):
        raise self.exc


@pytest.mark.parametrize(
    "value",
    [
        # Plain integers.
        "0",
        "123",
        "-123",
        # Signed values.
        "+123",
        "+0.75",
        "-0.5",
        # Decimal values.
        "12.34",
        "0.0",
        "-123.456",
        # Exponent-style values.
        "1e3",
        "1E3",
        "-1.5e-3",
        "+2.5E+10",
        # Surrounding whitespace is accepted by float().
        "  3.14  ",
        "\t42\n",
        # Special float spellings accepted by float().
        "inf",
        "-inf",
        "nan",
        # Non-string inputs that float() accepts.
        123,
        1.5,
        b"2.5",
    ],
)
def test_isnumeric_returns_true_for_numeric_values(value):
    assert isnumeric(value) is True


@pytest.mark.parametrize(
    "value",
    [
        # Empty and whitespace-only inputs.
        "",
        " ",
        "   ",
        "\t\n",
        # Invalid numeric strings.
        "abc",
        "1.2.3",
        "12,34",
        "--5",
        "1e",
        "0x10",
        "12abc",
    ],
)
def test_isnumeric_returns_false_for_nonnumeric_values(value):
    assert isnumeric(value) is False


@pytest.mark.parametrize(
    "value",
    [
        None,
        object(),
        ["1"],
        {"1": 2},
        1 + 2j,
    ],
)
def test_isnumeric_propagates_type_error_for_unsupported_types(value):
    # Only ValueError is caught by isnumeric; float() on these types raises
    # TypeError, which must propagate instead of being reported as nonnumeric.
    with pytest.raises(TypeError):
        isnumeric(value)


def test_isnumeric_propagates_non_value_error_from_float_conversion():
    # Confirms ValueError is the only exception treated as nonnumeric.
    with pytest.raises(OverflowError, match="too large"):
        isnumeric(_RaisesOnFloat(OverflowError("too large")))

    with pytest.raises(RuntimeError, match="boom"):
        isnumeric(_RaisesOnFloat(RuntimeError("boom")))
