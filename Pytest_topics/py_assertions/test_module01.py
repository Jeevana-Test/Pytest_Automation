def vowels(str):
    vowels="aeiou"
    for ch in str:
        if ch in vowels:
            return True
    return False
def test_vowels():
    assert vowels("Donkey")
    assert vowels("moon")

def test_equals():
    assert "abc"=="abcd"
    assert "a"=="a"
def test_math():
    assert 4 >=4
    assert 1==1