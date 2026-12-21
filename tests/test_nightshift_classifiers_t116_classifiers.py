import pytest

from textblob.classifiers import basic_extractor


def test_basic_extractor_with_empty_list_returns_empty_dict():
    assert basic_extractor("some document", []) == {}


def test_basic_extractor_with_empty_iterator_returns_empty_dict():
    assert basic_extractor("some document", iter([])) == {}


def test_basic_extractor_with_malformed_train_set_raises_chained_value_error():
    with pytest.raises(ValueError) as excinfo:
        basic_extractor("some document", [(123, "label")])

    assert excinfo.value.args == ("train_set is probably malformed.",)
    assert isinstance(excinfo.value.__cause__, AssertionError)