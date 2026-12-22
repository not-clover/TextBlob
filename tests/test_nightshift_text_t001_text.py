from textblob._text import decode_string


def test_decode_string_decodes_bytes_with_default_utf8():
    assert decode_string(b"hello") == "hello"
    assert decode_string("caf\u00e9".encode("utf-8")) == "caf\u00e9"


def test_decode_string_uses_custom_encoding_sequence():
    value = "hi".encode("utf-16")
    assert decode_string(value, encoding=(("utf-16",),)) == "hi"


def test_decode_string_falls_back_after_decoding_failure():
    # b"\x80" is not valid UTF-8, but is the euro sign in Windows-1252.
    assert decode_string(b"\x80") == "\u20ac"


def test_decode_string_decodes_non_utf8_windows_1252_input():
    assert decode_string(b"caf\xe9") == "caf\u00e9"
    assert decode_string(b"\xff") == "\u00ff"


def test_decode_string_returns_original_bytes_when_all_decodings_fail():
    value = b"\xff"
    result = decode_string(value, encoding=(("ascii",), ("utf-8",)))
    assert result == b"\xff"
    assert isinstance(result, bytes)