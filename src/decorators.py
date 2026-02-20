def my_decorator(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper
@my_decorator
def greet():
    print("hello")

@my_decorator
def goodbye():
    print("bye")
@my_decorator
def age_validitae():
    age=int(input("enter a age"))

    if age>18:

        print("valid")
    else:
        print("invalid")

age_validitae()
goodbye()

def my_practice(func):
    def wrapper():
        print("before runnimng code")
        func()
        print("after running original code")
    return wrapper
@my_practice

def dispaly_name():
    print("my name is Jeevana")
@my_practice
def today_mood():
    print("today is Productive")

@my_practice
def display():
    print("Welcome to decorators")
@my_practice
def motivation():
    print("today is my day")
@my_practice
def goodbye():
    print("good bye for the day")

dispaly_name()
today_mood()
motivation()
display()
goodbye()