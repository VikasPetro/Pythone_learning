# A function that takes another function and returns a new function with extra behavior
def decorator(func):
    def wrapper():
        print("I am about to execute a function...  ");
        func()
        print("I have executed this function...")
    return wrapper; 
   
def say_hello():
    print("hello!");

#say_hello();
f = decorator(say_hello)
f();
# original function
#       ↓
# decorator
#       ↓
# enhanced function