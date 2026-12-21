import pytest

from textblob._text import find_chunks


@pytest.mark.parametrize("conjunction", ["CC", "CJ", "KON", "Conj(neven)"])
def test_find_chunks_conjunction_does_not_start_np(conjunction):
    tagged = [["and", conjunction], ["cat", "NN"]]

    assert find_chunks(tagged) == [
        ["and", conjunction, "O"],
        ["cat", "NN", "B-NP"],
    ]


def test_find_chunks_rb_np_before_non_jj_is_corrected():
    tagged = [["very", "RB"], ["nice", "NN"]]

    assert find_chunks(tagged) == [
        ["very", "RB", "B-ADVP"],
        ["nice", "NN", "B-NP"],
    ]


@pytest.mark.parametrize("jj_tag", ["JJ", "JJR", "JJS"])
def test_find_chunks_rb_np_before_jj_is_unchanged(jj_tag):
    tagged = [["very", "RB"], ["nice", jj_tag], ["work", "NN"]]

    assert find_chunks(tagged) == [
        ["very", "RB", "B-NP"],
        ["nice", jj_tag, "I-NP"],
        ["work", "NN", "I-NP"],
    ]


def test_find_chunks_final_rb_np_is_unchanged():
    # RBNN starts with RB but contains the NN/ sequence matched by the NP rule,
    # allowing a final RB-prefixed token to reach the B-NP correction guard.
    tagged = [["work", "RBNN"]]

    assert find_chunks(tagged) == [["work", "RBNN", "B-NP"]]


if __name__ == "__main__":
    pytest.main([__file__])