import pytest

from textblob.classifiers import basic_extractor


def test_basic_extractor_empty_training_set_returns_empty_dict():
    assert basic_extractor("some document", []) == {}


def test_basic_extractor_empty_training_iterator_returns_empty_dict():
    assert basic_extractor("some document", iter([])) == {}


def test_basic_extractor_malformed_training_data_raises_chained_value_error():
    with pytest.raises(ValueError) as exc_info:
        basic_extractor("some document", [(123, "label")])

    error = exc_info.value
    assert str(error) == "train_set is probably malformed."
    assert isinstance(error.__cause__, AssertionError)