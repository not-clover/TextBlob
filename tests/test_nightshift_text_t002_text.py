"""Tests for textblob._text.encode_string (lines 50-59)."""

from textblob._text import encode_string


def test_default_encoding_encodes_ascii_directly():
    # First encoding ("utf-8",) succeeds, so the loop returns immediately.
    assert encode_string("hello") == b"hello"


def test_ascii_primary_encoding_falls_back_to_windows_1252():
    # ASCII cannot encode "café", but windows-1252 can.
    assert encode_string("caf\u00e9", "ascii") == b"caf\xe9"


def test_all_primary_encodings_fail_falls_back_to_utf8_ignore():
    # ASCII and windows-1252 both fail on a lone surrogate; utf-8 with
    # errors="ignore" skips it, leaving only the surrounding characters.
    assert encode_string("A\ud800B", "ascii") == b"AB"


def test_custom_all_failing_encoding_returns_original_string():
    # A non-string encoding is used as-is (no default fallbacks appended),
    # so every attempt raises and the original value is returned unchanged.
    assert encode_string("hello", ("no-such-codec",)) == "hello"


def test_non_string_input_is_converted_with_str():
    assert encode_string(42) == "42"
    assert encode_string(b"abc") == "b'abc'"
    assert encode_string(None) == "None"