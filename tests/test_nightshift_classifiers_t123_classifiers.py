import pytest

from textblob.classifiers import NLTKClassifier

TRAIN_SET = [("I love this car", "positive")]
ERROR_MESSAGE = "NLTKClassifier must have a nltk_class variable that is not None."


def _assert_chained_value_error(exc_info):
    error = exc_info.value
    assert str(error) == ERROR_MESSAGE
    assert isinstance(error.__cause__, AttributeError)
    assert str(error.__cause__) == "'NoneType' object has no attribute 'train'"
    assert error.__suppress_context__ is True


def test_classifier_without_nltk_class_raises_value_error_from_attribute_error():
    classifier = NLTKClassifier(TRAIN_SET)

    with pytest.raises(ValueError) as exc_info:
        classifier.classifier  # noqa: B018

    _assert_chained_value_error(exc_info)


def test_classifier_property_translates_unhandled_train_attribute_error():
    classifier = NLTKClassifier(TRAIN_SET)

    def train_without_translation():
        # NLTKClassifier.train normally catches this AttributeError and raises
        # ValueError itself. Expose the original missing-nltk_class failure so
        # the classifier property's own translation path is exercised.
        return classifier.nltk_class.train(classifier.train_features)

    classifier.train = train_without_translation

    with pytest.raises(ValueError) as exc_info:
        classifier.classifier  # noqa: B018

    _assert_chained_value_error(exc_info)
