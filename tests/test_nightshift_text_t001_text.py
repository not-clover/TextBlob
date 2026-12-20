from textblob._text import decode_string


def test_decode_string_decodes_bytes_with_first_encoding():
    result = decode_string("héllo".encode("utf-8"))

    assert result == "héllo"
    assert isinstance(result, str)


def test_decode_string_falls_back_to_windows_1252():
    result = decode_string(b"\x80\x82")

    assert result == "€‚"


def test_decode_string_returns_original_bytes_when_all_custom_encodings_fail():
    original = b"\xff\xff"

    result = decode_string(original, encoding=(("ascii",), ("utf-8", "strict")))

    assert result is original
    assert result == b"\xff\xff"
