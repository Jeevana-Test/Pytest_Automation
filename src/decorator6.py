import time
def audit_logger(func):
    def wrapper(*args,**kwargs):
        start =time.time()
        print("\n audit start")
        print("args:",args)
        print("kwargs:",kwargs)
        res=func(*args,**kwargs)
        print(res)
        end=time.time()
        print(f"execution time is:{end-start}seconds")
        return res
    return wrapper