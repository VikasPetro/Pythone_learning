# problem 1
# def logger(func):
#     def wrapper():
#         print("Function is being called !");
#         func()
      
#     return wrapper;
# @logger
# def Say_hello():
#     print("hello!");
    
# Say_hello()
# problem 2
# from time import time 
# def timer(func):
#     def wrapper(n):
#         t1 = time();
#         func(n);
#         t2 = time();
#         print(t2-t1);
#     return wrapper;

# @timer
# def sum_1m(n):
#     ans = 0;
#     for i in range(1,n+1):
#         ans += i;
#     return ans;

# a = sum_1m(1000000);
# print(a)

