def decoretor(func):
    def wraper():
        func()
        print("Function exicuted")
    return wraper
        
@decoretor  
def hello():
    print("Hello")


hello()