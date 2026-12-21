import pytest

from textblob.classifiers import BaseClassifier


TRAIN_SET = [("I love this library", "positive")]


@pytest.fixture
def classifier():
    return BaseClassifier(TRAIN_SET)


def test_classifier_property_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.classifier

    assert str(excinfo.value) == 'Must implement the "classifier" property.'


def test_classify_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.classify("I love this library")

    assert str(excinfo.value) == 'Must implement a "classify" method.'


def test_train_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.train(TRAIN_SET)

    assert str(excinfo.value) == 'Must implement a "train" method.'


def test_labels_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.labels()

    assert str(excinfo.value) == 'Must implement a "labels" method.'
