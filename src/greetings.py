def say_hello(name:str):
    return f"name is {name}"
def say_goodbye(name:str):
    return f"goodbye {name}"
def check_age(age:int):
    if age < 0:
        print("invalid age")
    else:
        return f"my age is {age}"
def work_role(age:int,work:str):
    if age <=18:
        raise ValueError("age should be greater than 18")
    else:
        return f"my role is {work}"
