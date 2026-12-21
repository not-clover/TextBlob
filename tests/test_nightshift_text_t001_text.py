"""Tests for decode_string in textblob._text."""

from textblob._text import decode_string


def test_decode_string_utf8_bytes():
    assert decode_string(b"caf\xc3\xa9") == "café"
    assert decode_string("héllo".encode("utf-8")) == "héllo"


def test_decode_string_falls_back_to_windows_1252():
    # 0xE9 is not valid UTF-8 on its own, but is "é" in Windows-1252.
    assert decode_string(b"caf\xe9") == "café"
    # 0x80 is the Windows-1252 euro sign and is invalid as a UTF-8 lead byte.
    assert decode_string(b"\x80uro") == "€uro"


def test_decode_string_custom_encoding_chain_uses_later_candidate():
    encoding = (("ascii",), ("cp1252",))
    assert decode_string(b"caf\xe9", encoding=encoding) == "café"


def test_decode_string_returns_original_bytes_when_all_decoders_fail():
    original = b"\x81\xff\x81"
    # ascii rejects the high bytes, while utf-16 and utf-32 reject the odd
    # length; the explicit chain replaces the default fallbacks, so nothing
    # else can decode these malformed bytes.
    encoding = (("ascii",), ("utf-16",), ("utf-32",))
    result = decode_string(original, encoding=encoding)
    assert result == b"\x81\xff\x81"
    assert result is original


def test_decode_string_malformed_bytes_use_utf8_ignore_fallback():
    # 0x81 is undefined in Windows-1252, so the final ("utf-8", "ignore")
    # candidate drops it and the surrounding bytes survive.
    assert decode_string(b"a\x81b") == "ab"