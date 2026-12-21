from textblob.decorators import cached_property


def test_class_access_returns_cached_property_without_calling_func():
    calls = []

    def compute(instance):
        calls.append(instance)
        raise AssertionError("cached_property function must not be called")

    descriptor = cached_property(compute)

    class Owner:
        value = descriptor

    assert Owner.value is descriptor
    assert calls == []
