import time
 
def timer(func):
    def wrapper(*args,**kwargs):
        startTime = time.time()
        result = func(*args,**kwargs)
        endTime = time.time()
        print(f"{func.__name__} took {endTime-startTime} time")
        return result
    
    return wrapper

@timer
def exampleFunction(n):
    time.sleep(n)

exampleFunction(2)