import pytest
from src.business import add,divide,is_eligible


def test_add():
    assert add(10,5)== 15

def test_divide():
    assert divide(10,2) == 5

def test_divide_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10,0)

def test_is_eligible():
    assert is_eligible(30) == True
    assert is_eligible(15) == False