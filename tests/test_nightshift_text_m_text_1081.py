"""Targeted tests for Sentiment.assessments() edge conditions.

These tests pin the exact behavior of src/textblob/_text.py lines 1085,
1103, 1112 and 1120 so that small boolean/comparison mutations there are
detected.
"""

from textblob._text import MOOD, Sentiment


def make_sentiment(**words):
    """Build a Sentiment with an explicit in-memory word/POS mapping."""
    sentiment = Sentiment()
    dict.update(sentiment, words)
    return sentiment


def test_known_modifier_detected_through_other_pos_tag_when_pos_is_none():
    # Line 1085: ``pos and pos in self.modifiers or any(...)``.
    # "really" is known under "RB" (a modifier POS) but is scanned with
    # pos=None, so only the second operand can mark it as a modifier.
    sentiment = make_sentiment(
        really={"RB": (0.0, 0.0, 1.5), None: (0.0, 0.0, 1.5)},
        good={"JJ": (1.0, 1.0, 1.0), None: (1.0, 1.0, 1.0)},
    )

    assert sentiment.assessments([("really", None), ("good", "JJ")]) == [
        (["really", "good"], 1.0, 1.0, None)
    ]


def test_negation_merged_when_pos_is_a_modifier():
    # Line 1103: first operand of ``or`` is true ("RB" is a modifier POS),
    # second is false ("very" does not end in "ly").
    sentiment = make_sentiment(
        very={"RB": (0.0, 0.0, 1.5)},
        good={"JJ": (1.0, 1.0, 1.0)},
    )

    assert sentiment.assessments([("very", "RB"), ("not", "RB"), ("good", "JJ")]) == [
        (["very", "not", "good"], -0.5, 1.0, None)
    ]


def test_negation_merged_when_modifier_word_ends_in_ly():
    # Line 1103: first operand of ``or`` is false (pos=None is not a
    # modifier POS), second is true ("really" ends in "ly").
    sentiment = make_sentiment(
        really={"RB": (0.0, 0.0, 1.5)},
        good={"JJ": (1.0, 1.0, 1.0)},
    )

    assert sentiment.assessments(
        [("really", "RB"), ("not", None), ("good", "JJ")]
    ) == [(["really", "not", "good"], -0.5, 1.0, None)]


def test_negation_not_merged_when_neither_modifier_condition_holds():
    # Line 1103: both operands of ``or`` are false, so the negation is
    # not folded into the modifier's assessment.
    sentiment = make_sentiment(
        very={"RB": (0.0, 0.0, 1.5)},
        good={"JJ": (1.0, 1.0, 1.0)},
    )

    assert sentiment.assessments([("very", "RB"), ("not", "JJ"), ("good", "JJ")]) == [
        (["very"], 0.0, 0.0, None),
        (["not", "good"], -0.5, 1.0, None),
    ]


def test_modifier_survives_two_character_unknown_word():
    # Line 1112: ``len(w) > 2`` only clears the modifier for words longer
    # than two characters, so the two-character "is" must keep it alive.
    sentiment = make_sentiment(
        really={"RB": (0.0, 0.0, 1.5)},
        good={"JJ": (1.0, 1.0, 1.0)},
    )

    assert sentiment.assessments([("really", "RB"), ("is", None), ("good", "JJ")]) == [
        (["really", "good"], 1.0, 1.0, None)
    ]


def test_alphabetic_emoticon_is_not_treated_as_mood():
    # Line 1120: ``w.isalpha() is False and len(w) <= 5 and w not in
    # PUNCTUATION``. "XD" is an emoticon but is alphabetic, so it must be
    # rejected by the speedup condition.
    sentiment = make_sentiment(good={"JJ": (1.0, 1.0, 1.0)})

    assert sentiment.assessments([("XD", None)]) == []


def test_non_alphabetic_emoticon_gets_mood_assessment():
    # Line 1120: a regular emoticon passes all three conditions.
    sentiment = make_sentiment(good={"JJ": (1.0, 1.0, 1.0)})

    assert sentiment.assessments([(":)", None)]) == [([":)"], 0.5, 1.0, MOOD)]