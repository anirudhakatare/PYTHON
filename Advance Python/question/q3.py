def decorator(fun):
    def wrapper(a):
        result = fun(a)
        print(result.upper())
    return wrapper


@decorator
def string(a):
    return(a)
    
string("ani")
    
        