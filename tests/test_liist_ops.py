from src.liist_ops import sum_of_numbers,longest_word_len,Unique_num,first_occurance
import pytest

def test_sum_of_numbers():
    assert sum_of_numbers([1,2,3,3,2]) ==4
    assert sum_of_numbers(1,-1,-2) == 3
    assert sum_of_numbers(1,2,8,3) == 10

def test_longest_word_len():
    assert longest_word_len(["hello", "world", "python"]) == 6

def test_Unique_num():
    assert Unique_num([1,2,2,2,3,4,5,6]) ==[1,2,3,5,6]
    assert Unique_num([87,32,12,67,67]) == [87,89]
def test_first_occurance():
    assert first_occurance([1,3,3,5,[2,3]],3)


