from src.utils import Anagram_checker, find_Pairs
import pytest

def test_Anagram_checker():
    assert Anagram_checker("listen","silent") is True
    assert Anagram_checker("sky","Monn") is False

def test_find_Pairs():
    assert find_Pairs([1,2,3,4],5)==[(1,4),(2,3)]