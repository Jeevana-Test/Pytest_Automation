import pytest


def test_divison():
    with pytest.raises(ZeroDivisionError):
        assert(1/0)

def test_str():
    # with pytest.raises(TypeError):
        10 + 'abc'