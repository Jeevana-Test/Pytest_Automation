import time
def audit_logger(func):
    def wrapper(*args,**kwargs):
        for value in args:
            if not isinstance(value,(str,int,float,dict)):
                print("invalid input")
                return None
        for key,value in kwargs.items():
            if not isinstance(value, (str, int, float, dict)):
                print("Invalid input")
                return None

        print("Audit Start")
        print("args:",args)
        print("kwargs:",kwargs)

        start =time.time()
        res=func(*args,**kwargs)
        end=time.time()

        print(res)
        print("Audit End")
        print(f"the execution time is : {end - start }seconds")
        return res
    return wrapper