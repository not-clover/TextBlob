from textblob._text import encode_string


def test_encode_string_with_normal_text():
    assert encode_string("hello, world") == b"hello, world"


def test_encode_string_falls_back_to_windows_1252():
    assert encode_string("caf\u00e9", encoding="ascii") == b"caf\xe9"


def test_encode_string_returns_original_string_when_all_codecs_fail():
    text = "snowman: \u2603"

    result = encode_string(text, encoding=(("ascii",), ("windows-1252",)))

    assert result is text


def test_encode_string_converts_non_string_input_with_str():
    assert encode_string(123) == "123"
