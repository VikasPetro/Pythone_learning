from functools import reduce
numbers = [1,2,3,4,5,6];

def sum(a,b):
    return a+b;

new = reduce(lambda a,b:a+b,numbers)
print(new)