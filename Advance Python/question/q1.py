def decorator(func):
    def wrapere():
        print("Welcome to python!")
        func()
        print("Have a nice day!")
    return wrapere

@decorator
def say_hello():
    print("Hello Anirudha Katare")
    
    
say_hello()

        