import pytest

from textblob.classifiers import BaseClassifier


@pytest.fixture
def classifier():
    return BaseClassifier([("hello", "greeting")])


def test_classifier_property_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as exc_info:
        classifier.classifier  # noqa: B018

    assert str(exc_info.value) == 'Must implement the "classifier" property.'


def test_classify_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as exc_info:
        classifier.classify("hello")

    assert str(exc_info.value) == 'Must implement a "classify" method.'


def test_train_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as exc_info:
        classifier.train([("hello", "greeting")])

    assert str(exc_info.value) == 'Must implement a "train" method.'


def test_labels_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as exc_info:
        classifier.labels()

    assert str(exc_info.value) == 'Must implement a "labels" method.'
