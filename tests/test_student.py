from src.student import Student
import pytest

def test_student():
    marks=[67,90,67]
    student=Student("ths",marks)
    avg=student.get_average()
    grade=student.get_grade()
    print("Average:", avg)
    print("Grade:", grade)

    expected_avg=sum(marks)/len(marks)
    print(expected_avg)

    assert round(avg, 2) == round(expected_avg,2)
    assert grade == "c"

def test_invalid():
    marks=[]
    student1=Student("fgs",marks)
    avg=student1.get_average()
    grade=student1.get_grade()
    print(avg)
    print(grade)
    expected=sum(marks)/len(marks)
    assert round(avg) == round(expected,2)

