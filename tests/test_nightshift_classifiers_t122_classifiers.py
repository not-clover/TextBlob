import pytest

from textblob.classifiers import BaseClassifier


TRAIN_SET = [("This is a training document.", "positive")]


@pytest.fixture
def classifier():
    return BaseClassifier(TRAIN_SET)


def test_classifier_property_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.classifier  # noqa: B018

    assert str(excinfo.value) == 'Must implement the "classifier" property.'


def test_classify_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.classify("This is a test document.")

    assert str(excinfo.value) == 'Must implement a "classify" method.'


def test_train_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.train([({"training": True}, "positive")])

    assert str(excinfo.value) == 'Must implement a "train" method.'


def test_labels_raises_not_implemented(classifier):
    with pytest.raises(NotImplementedError) as excinfo:
        classifier.labels()

    assert str(excinfo.value) == 'Must implement a "labels" method.'
