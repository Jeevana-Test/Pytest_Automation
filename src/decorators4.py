import time
def valiadte_list(func):
    def wrapper(data):
        start=time.time()
        if not isinstance(data,list):
            print("Invalid input")
            return None
        result=func(data)
        end=time.time()
        print(f"logging time is :{end-start}seconds")
        return result
    return wrapper

@valiadte_list

def longest_str(strings):
    longest=""
    for str in strings:
        if len(str)>len(longest):
            longest =str
    return longest

print(longest_str(["hi","hello","goodd"]))


def even_decorator(func):
    def wrapper(nums):
        if not isinstance(nums,list):
            print("invalid data")
            return None
        return func(nums)
    return wrapper

@even_decorator

def even_checks(numbers):
    res=[]
    for num in numbers:
        if num %2 ==0:
            res.append(f"{num} is even number")
        else:
            res.append(f"{num} is odd")
    return res
print(even_checks([23,34,67,98,2345]))


@even_decorator

def get_even(numbers):
    evens=[]
    for nums in numbers:
        if nums%2==0:
            evens.append(nums)
    return evens

print(get_even([45,22,9876,976542]))
