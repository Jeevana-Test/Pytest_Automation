"""Decorator that converts the output of a function to UPPERCASE"""
import time
def to_uppercase(func):
    def wrapper():
        res=func()
        upper_result=res.upper()
        return upper_result
    return wrapper

@to_uppercase

def uppercase():
    return "hello world"

print(uppercase())

def len_decorator(fun):
    def wrapper():
        res=fun()
        lent=len(res)
        return lent
    return wrapper

@len_decorator

def get_text():
    return "hello"

print(get_text())

"""Write a decorator that logs the function name before running it"""

def log_decorator(func):
    def wrapper():
        print(f"the function name is: {func.__name__}")
        func()
        print("done")
    return wrapper
@log_decorator
def greet():
    print("hello")
greet()

"""Decorator that measures execution time"""

def time_logging(func):
    def wrapper():
        start=time.time()
        func()
        end=time.time()
        print(f"the execution time:{end-start}seconds")
    return wrapper

@time_logging

def greet():
    print("hello")
greet()

"""Decorator that checks if a number is even before running the function"""

def even_check(func):
    def wrapper(num):
        if num %2 ==0:
            print("number is even, function is running")
            return func(num)
        else:
            print("num is  odd")
    return wrapper

@even_check

def square(num):
    print(num * num)
square(5)
square(6)
