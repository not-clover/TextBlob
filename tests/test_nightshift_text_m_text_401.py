from textblob._text import find_tokens


def test_find_tokens_keeps_abbreviation_period():
    # Line 403: "etc." is in the abbreviation set but does not match the
    # abbreviation regexes, so the period must not be split off.
    assert find_tokens("This is an example, etc. More text.") == [
        "This is an example , etc. More text ."
    ]


def test_find_tokens_consumes_terminal_punctuation():
    # Line 419: the trailing punctuation must be consumed into the sentence.
    assert find_tokens("Hello world.") == ["Hello world ."]


def test_find_tokens_stops_at_balanced_quote():
    # Line 431: a quote after sentence punctuation must be handled by the
    # balanced-quote break.
    assert find_tokens('He said "hello."') == ['He said " hello .', '"']
