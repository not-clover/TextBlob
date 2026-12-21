import pytest

from textblob.classifiers import BaseClassifier


def make_classifier():
    return BaseClassifier([("hello world", "positive")])


def test_classifier_property_raises_not_implemented():
    classifier = make_classifier()

    with pytest.raises(NotImplementedError) as exc_info:
        classifier.classifier  # noqa: B018

    assert str(exc_info.value) == 'Must implement the "classifier" property.'


def test_classify_raises_not_implemented():
    classifier = make_classifier()

    with pytest.raises(NotImplementedError) as exc_info:
        classifier.classify("hello world")

    assert str(exc_info.value) == 'Must implement a "classify" method.'


def test_train_raises_not_implemented():
    classifier = make_classifier()

    with pytest.raises(NotImplementedError) as exc_info:
        classifier.train([("hello world", "positive")])

    assert str(exc_info.value) == 'Must implement a "train" method.'


def test_labels_raises_not_implemented():
    classifier = make_classifier()

    with pytest.raises(NotImplementedError) as exc_info:
        classifier.labels()

    assert str(exc_info.value) == 'Must implement a "labels" method.'
