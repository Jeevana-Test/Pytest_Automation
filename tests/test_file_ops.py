from src.file_ops import even_lines, even_word
import os
import pytest
Base_Dir=os.path.dirname(os.path.dirname(__file__))
file_path=os.path. join(Base_Dir,"test_files","sample.txt")

def test_even_lines():
    lines=even_lines(file_path)
    assert len(lines) == 3
    assert "Automation testing is powerful" in lines
    assert "We love writing test cases" in lines
def test_even_word():
    words=even_word(file_path)
    assert words[0] == ["is", "to"]
    assert len(words) == 5