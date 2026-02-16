def debug(func):
    def wrapper(*args,**kwargs):
        args_values = ', '.join(str(arg) for arg in args)
        kwargs_values = ', '.join(f"{k}={v}" for k,v in kwargs.items())
        print(f"calling:{func.__name__} with args {args_values} and kwargs: {kwargs_values}")
        return func(*args,**kwargs)
    return wrapper


@debug
def greet(name,greeting="hello"):
    print(1)
    return
greet("ulka", greeting="namaste")




try:
    x=4/0
except:
    print("invalid")



try:
    x=4/0
except Exception as e:
    print(e)

try:
    x=3/0
except ZeroDivisionError as v:
    print(v)