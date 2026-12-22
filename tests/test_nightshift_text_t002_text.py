"""Tests for textblob._text.encode_string (lines 50-59)."""

from textblob._text import encode_string


def test_encode_unicode_text_with_default_encoding():
    # Line 51: default string encoding expanded to a tuple of fallbacks.
    result = encode_string("héllo wörld")
    assert result == b"h\xc3\xa9llo w\xc3\xb6rld"
    assert isinstance(result, bytes)


def test_encode_with_custom_encoding_tuple():
    # Line 50/52/55: a caller-supplied tuple of encoding tuples is used as-is.
    result = encode_string("héllo", (("utf-16-le",),))
    assert result == b"h\x00\xe9\x00l\x00l\x00o\x00"


def test_encode_with_custom_encoding_and_error_handler():
    result = encode_string("héllo", (("ascii", "ignore"),))
    assert result == b"hllo"


def test_fallback_after_encoding_error_in_custom_chain():
    # Lines 56-57: first encoding raises, the next one is tried.
    result = encode_string("héllo", (("ascii",), ("utf-8",)))
    assert result == b"h\xc3\xa9llo"


def test_fallback_after_encoding_error_in_default_chain():
    # Default chain: ascii fails, windows-1252 succeeds.
    result = encode_string("héllo", "ascii")
    assert result == b"h\xe9llo"


def test_fallback_reaches_utf8_ignore_entry():
    # "\u0081" is undefined in windows-1252, so the chain falls through
    # to the final ("utf-8", "ignore") entry.
    result = encode_string("\u0081", "ascii")
    assert result == b"\xc2\x81"


def test_total_failure_returns_original_text():
    # Line 58: every encoding failed, so the original str is returned.
    result = encode_string("héllo", (("ascii",),))
    assert result == "héllo"
    assert isinstance(result, str)


def test_non_string_input_is_converted_with_str():
    # Line 59: non-str values bypass encoding entirely.
    assert encode_string(123) == "123"
    assert encode_string(None) == "None"
    assert encode_string(b"\xff") == "b'\\xff'"
    assert encode_string(3.5) == "3.5"