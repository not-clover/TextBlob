from io import StringIO

from textblob._text import _read


def test_read_from_file_path(tmp_path):
    path = tmp_path / "lexicon.txt"
    path.write_text(
        "  first line  \n"
        "\n"
        "   \n"
        ";;; a comment\n"
        "  caf\u00e9  \n"
        "\t;;; an indented comment\n",
        encoding="utf-8",
    )

    assert list(_read(str(path))) == ["first line", "caf\u00e9"]


def test_read_from_nonexistent_path_treats_it_as_multiline_string():
    path = (
        "/definitely/not/a/real/file.txt\n"
        "\n"
        "  first line  \n"
        ";;; a comment\n"
        "  second line\t\n"
    )

    assert list(_read(path)) == [
        "/definitely/not/a/real/file.txt",
        "first line",
        "second line",
    ]


def test_read_from_string_io():
    stream = StringIO(
        "  first line  \n"
        "\n"
        "\t\n"
        ";;; a comment\n"
        "  second line  \n"
        "   ;;; an indented comment\n"
    )

    assert list(_read(stream)) == ["first line", "second line"]


def test_read_from_line_iterable_decodes_bytes():
    lines = [
        b"\xef\xbb\xbf  first line  ",
        b"",
        b"   ",
        b";;; a comment",
        "  second line  ",
        b"  caf\xc3\xa9  ",
    ]

    assert list(_read(lines)) == ["first line", "second line", "caf\u00e9"]