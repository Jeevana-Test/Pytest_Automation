from src.siri import Siri,Alexa,HeyGoogle
import pytest

def test_siri_wake_word():
    s=Siri()

    assert s.wake_word() == "siri activated"

def test_siri_greet():
    s=Siri()
    assert s.greet() == "hello,i am siri.how may i help you"

def test_siri_temparature():
    s=Siri()
    assert s.set_temparature(22)== "siri set temparature to 22"
    s.display()

