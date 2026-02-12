import pytest


def add(a,b):
    return a+b
def divide(a,b):
    if b==0:
        with pytest.raises(ZeroDivisionError):
            return(a/b)
def is_eligible(age):
    return age >=18

def test_add():
    assert add(12,6) == 18
def test_divide():
    assert divide(10/2)
def test_is_eligibe():
    assert is_eligible(18) ==True
    assert is_eligible(14) == False
    
