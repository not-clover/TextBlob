# -*- coding: utf-8 -*-
"""Tests for the byte-decoding branches in ``textblob._text.decode_string``.

Target: src/textblob/_text.py lines 39-44 (loop over candidate encodings,
per-decoder exception swallowing, and the final return of the raw bytes).
"""
from textblob._text import decode_string


class TestDecodeStringBytes:
    def test_utf8_bytes_decode_with_primary_encoding(self):
        # Lines 40-41: the requested encoding succeeds on the first try.
        value = "héllo, wörld".encode("utf-8")
        assert decode_string(value) == "héllo, wörld"

    def test_windows_1252_only_bytes_use_first_fallback(self):
        # Lines 42-43: UTF-8 raises, then the windows-1252 fallback succeeds.
        value = "café".encode("windows-1252")
        assert decode_string(value) == "café"

    def test_utf8_ignore_fallback_used_when_earlier_decoders_fail(self):
        # Lines 42-43: 0x81 and 0x8d are undefined in windows-1252 and are
        # invalid UTF-8, so only the final ("utf-8", "ignore") entry succeeds.
        assert decode_string(b"\x81\x8d") == ""

    def test_all_custom_decoders_fail_returns_original_bytes(self):
        # Line 44: every decoder failed, so the original bytes are returned
        # unchanged and no decode error escapes.
        value = b"\xff\xfe\x81"
        encodings = (("ascii",), ("utf-8", "strict"))
        result = decode_string(value, encoding=encodings)
        assert result is value
        assert result == b"\xff\xfe\x81"

    def test_unknown_encoding_error_is_swallowed(self):
        # The bare ``except`` on line 42 also covers decoder failures other
        # than UnicodeDecodeError (here, LookupError for an unknown codec).
        value = b"\xff"
        assert decode_string(value, encoding=(("no-such-codec",),)) is value