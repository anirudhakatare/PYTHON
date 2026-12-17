def decorator (func):
    def Wrapper():
        print("I am about to run a function....")
        func()
        print("function complited")
    return Wrapper
        


@decorator
def say_hello():
    print("Hello!")

say_hello()