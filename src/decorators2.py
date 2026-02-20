#
# """ Decorator that prints the function name"""
# def my_decorator(func):
#     def wrapper():
#         print(f"calling function:{func.__name__}")
#         func()
#         print("after code")
#     return wrapper
# @my_decorator
#
# def greet():
#     print("my name is eejhh")
# greet()
#
# """start and end"""
# def my_decorator(func):
#     def wrapper():
#         print("start")
#         func()
#         print("end")
#     return wrapper
# @my_decorator
#
# def greet():
#     print("my name is eejhh")
# greet()

""" Decorator that counts how many times a function is called"""

def count_calls(func):
    count=0
    def wrapper():
        nonlocal count
        count+=1
        print(f"Function called {count} times")
        func()
        print("after")
    return wrapper

@count_calls
def greet():
    print("hello")
@count_calls
def bye():
    print("bye")
greet()
bye()
greet()
