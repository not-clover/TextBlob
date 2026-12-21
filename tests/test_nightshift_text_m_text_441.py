"""Regression tests for ``textblob._text._read`` line-level behavior."""

import io

from textblob._text import _read


def test_read_treats_nonexistent_string_path_as_string_content():
    """A string that is not an existing file is read as inline text."""
    content = "first line\nsecond line"

    assert list(_read(content)) == ["first line", "second line"]


def test_read_strips_utf8_bom_only_from_first_bytes_line():
    """The BOM is removed from the first byte line, not later byte lines."""
    source = io.BytesIO(b"\xef\xbb\xbfheader\nbody\n\xef\xbb\xbftrailer")

    assert list(_read(source)) == ["header", "body", "\ufefftrailer"]