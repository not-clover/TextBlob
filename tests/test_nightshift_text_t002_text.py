from textblob._text import encode_string


def test_encode_string_uses_requested_encoding_first():
    assert encode_string("caf\u00e9", encoding="latin-1") == b"caf\xe9"


def test_encode_string_falls_back_to_windows_1252_after_encoding_error():
    assert encode_string("\u20ac", encoding="ascii") == b"\x80"


def test_encode_string_falls_back_to_utf8_when_earlier_encodings_fail():
    assert encode_string("A\u0100", encoding="ascii") == b"A\xc4\x80"


def test_encode_string_returns_original_string_when_all_custom_encodings_fail():
    value = "A\u0100"
    result = encode_string(value, encoding=(("ascii",), ("latin-1",)))
    assert result == value
    assert isinstance(result, str)


def test_encode_string_converts_non_string_input_with_str():
    assert encode_string(123) == "123"
