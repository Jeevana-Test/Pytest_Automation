"""Decorator Using *args and **kwargs"""
import time
def my_decorator(func):
    def wrapper(*args,**kwargs):
        print("before running")
        res=func(*args,**kwargs)
        print("after running")
        return res
    return wrapper

@my_decorator

def greet(*names):
    return f"hello {','.join(names)}"

print(greet("jeevana","pandu","thonk"))


"""Write a decorator named logger that"""

def logger(func):
    def wrapper(*args):
        print("before running")
        res=func(*args)
        print(res)
        print("after running")
        return res
    return wrapper

@logger
def full_name(first,second):
    return f"the first name is{first} {second}"
full_name("jeevana","theja")


def logger(func):
    def wrapper(*args,**kwargs):
        start=time.time()
        for a in args:
            if not isinstance(a,(int,float)):
              print("inavalid data")
              return None
        res=func(*args,**kwargs)
        print(res)
        end=time.time()
        print(f"time looging is{end-start}seconds")
    return wrapper
#
# @logger
#
# def total_num(*nums):
#     total=0
#     for nun in nums:
#         total+=nun
#     return total
# total_num(2,3,4,4)

@logger

def user_info(name,age,city="unknown"):
    return f"{name},{age} years old and lives in {city}"
print(user_info("jfcs",98,"canada"))
