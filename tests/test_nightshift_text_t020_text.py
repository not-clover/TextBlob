from textblob._text import Lexicon


def test_lexicon_properties_return_explicit_constructor_values():
    path = "custom/lexicon.txt"
    language = "en-GB"

    lexicon = Lexicon(path=path, language=language)

    assert lexicon.path == path
    assert lexicon.language == language
