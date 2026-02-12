def add(a,b):
    return a+b
def divide(a,b):
    if b==0:
        raise ZeroDivisionError("zero is not divisble")
    return a/b
def is_eligible(age):
    return age >= 18
