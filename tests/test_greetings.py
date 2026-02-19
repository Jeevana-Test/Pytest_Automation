from src.greetings import say_hello,say_goodbye,check_age,work_role
import pytest
def test_say_hello():
    assert say_hello("jeevana") == "name is jeevana"

def test_say_goodbye():
    assert say_goodbye("jeevana") == "goodbye jeevana"
    assert say_goodbye("rfs")

def test_check_age():
    # assert check_age(23) == "my age is 23"
    check_age(-1)
def test_work_role():
    assert work_role(23,"eng") ==  "my role is eng"

def test_invalid_work_role():
    with pytest.raises(ValueError):
        work_role(12,"eng")