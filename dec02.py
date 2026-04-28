def debugger(func):
    def wrapper(*args, **kwargs):
        print(f"Function name is {func.__name__}")

        for item in args:
            print(f"{item}")

        for key,value in kwargs.items():
            print(f"{key} : {value}")

        return func(*args,**kwargs)
    return wrapper    





@debugger
def greeting(name,greeting="Namaste Ji"):
    print(f"{greeting} {name}")

greeting("Aditya",greeting="Hello Ji")
