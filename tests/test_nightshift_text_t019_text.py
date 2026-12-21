from textblob._text import Lexicon


def test_lexicon_path_and_language_return_explicit_values():
    path = "custom/lexicon.txt"
    language = "en"

    lexicon = Lexicon(path=path, language=language)

    assert lexicon.path == path
    assert lexicon.language == language
