from textblob._text import find_prepositions


def test_pp_followed_by_np_chunks_marks_pnp():
    chunked = [
        ["on", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["mat", "NN", "I-NP"],
    ]
    assert find_prepositions(chunked) == [
        ["on", "IN", "B-PP", "B-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["mat", "NN", "I-NP", "I-PNP"],
    ]


def test_pp_followed_by_gerund_vp_marks_pnp():
    chunked = [
        ["by", "IN", "B-PP"],
        ["running", "VBG", "B-VP"],
        ["quickly", "RB", "B-ADVP"],
    ]
    assert find_prepositions(chunked) == [
        ["by", "IN", "B-PP", "B-PNP"],
        ["running", "VBG", "B-VP", "I-PNP"],
        ["quickly", "RB", "B-ADVP", "O"],
    ]


def test_pp_followed_by_another_pp_marks_continuation():
    chunked = [
        ["in", "IN", "B-PP"],
        ["on", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
    ]
    assert find_prepositions(chunked) == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["on", "IN", "B-PP", "I-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
    ]


def test_pp_after_np_in_same_span_stays_o():
    chunked = [
        ["on", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["in", "IN", "B-PP"],
    ]
    assert find_prepositions(chunked) == [
        ["on", "IN", "B-PP", "B-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["in", "IN", "B-PP", "O"],
    ]


def test_pp_not_followed_by_np_pp_or_gerund_stays_o():
    chunked = [
        ["on", "IN", "B-PP"],
        ["quickly", "RB", "B-ADVP"],
    ]
    assert find_prepositions(chunked) == [
        ["on", "IN", "B-PP", "O"],
        ["quickly", "RB", "B-ADVP", "O"],
    ]