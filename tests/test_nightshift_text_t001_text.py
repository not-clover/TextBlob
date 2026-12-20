import pytest

from textblob._text import decode_string


class TestDecodeString:
    def test_decodes_bytes_with_requested_codec(self):
        value = "olá, mundo".encode("latin-1")

        assert decode_string(value, encoding="latin-1") == "olá, mundo"

    def test_falls_back_to_windows_1252_when_utf8_fails(self):
        # 0x80 is the euro sign in windows-1252 but invalid as UTF-8.
        assert decode_string(b"\x80") == "€"

    def test_returns_original_bytes_when_all_codecs_are_invalid(self):
        value = b"\xff\x00\x81"
        encoding = (("not-a-real-codec",), ("also-not-a-codec",))

        result = decode_string(value, encoding=encoding)

        assert result is value
        assert isinstance(result, bytes)

    def test_returns_original_bytes_when_codec_chain_cannot_decode_them(self):
        value = b"\xff"
        encoding = (("utf-8",), ("utf-16",))

        result = decode_string(value, encoding=encoding)

        assert result is value
        assert isinstance(result, bytes)


def test_decode_string_uses_utf8_for_plain_ascii_bytes():
    assert decode_string(b"plain ascii") == "plain ascii"


@pytest.mark.parametrize(
    ("value", "encoding", "expected"),
    [
        ("£".encode("windows-1252"), "windows-1252", "£"),
        (b"\x93quoted\x94", "windows-1252", "“quoted”"),
    ],
)
def test_decode_string_honors_explicit_encoding(value, encoding, expected):
    assert decode_string(value, encoding=encoding) == expected