from textblob._text import encode_string


def test_encode_string_encodes_normal_unicode_as_utf8():
    assert encode_string("Héllo, 世界") == "Héllo, 世界".encode("utf-8")


def test_encode_string_falls_back_to_legacy_windows_1252():
    value = "café au lait"
    result = encode_string(value, encoding="ascii")
    assert result == b"caf\xe9 au lait"


def test_encode_string_returns_original_when_explicit_chain_fails_completely():
    value = "Price: \u20ac"
    result = encode_string(value, encoding=(("ascii",), ("latin-1",)))
    assert result == value


def test_encode_string_converts_non_string_input_to_text():
    assert encode_string(12345) == "12345"
    assert encode_string(b"\xff") == "b'\\xff'"


def test_encode_string_returns_unencodable_string_after_failed_candidates():
    value = "invalid surrogate: \ud800"
    result = encode_string(value, encoding=(("ascii",), ("utf-8",)))
    assert result == value
    assert result is value