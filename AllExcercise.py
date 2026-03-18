# age = int(input("enter your age :"))
# if(age>18):
#     print("you can  drive",int(age));
# elif(age==18):
#     print("you have to go through a test",int(age));
# else:
#     print("you cant drive !");
# for i in range(1,6):
# #     print(i);
#  n = int(input("enter a number :"))
# if n > 1:
#     for i in range(2, n):
#         if (n % i == 0):
#             print("this is not prime number:", n)
#             break
#         else:
#             print("this is prime number:", n)
# else:
#     print("this is not prime number:", n)
# n = 5;
# for i in range(1,n+1):
#     print("*"*i)
# for i in range(n,0,-1):
#     print("*"*i);
# n = 11
# for i in range(1,n):
#     print("56 X",i,"=",56*i)
# for i in range(1, 11):  # Complete the range
#      print("56 x " + str(i) + " = " + str(56*i))
# for i in range(1, 11):  # Complete the range
#   print(f"56 X {i} = {56 * i}")
# # this is first assigment for if else statement
# num = int(input("enter a number:"));
# if(num >0 ):
#     print(num,"is positive");
# elif(num==0):
#     print(num,"is zero")
# else:
#     print(num,"is negitive")
# # this is for vote task
# num = int(input("enter a number:"));
# if(num>=18):
#     print("you can vote buddy !");
# else:
#     print("you cannot vote buddy...")
# # odd and even number
# num = int(input("enter a number:"));
# if num > 0:
#     if (num % 2 == 0):
#         print(num, "is even");
#     else:
#             print(num,"is odd");
# else:
#      print("enter a positive number !")
# num = int(input("enter a number:"));
# match num:
#     case 1:
#         print("Monday");
#     case 2:
#         print("Tuesday");
#     case 3:
#         print("thursday");
#     case 4:
#         print("wednesday");
#     case 5:
#         print("friday");
#     case 6:
#         print("saturday");
#     case 7:
#         print("sunday");
#     case _:
#         print("enter a valid number!");
# num1 = int(input("enter a number:"));
# num2 = int(input("enter b number:"));
# opertaion = input("enter a operation")
# match opertaion:
#     case "+":
#         print("here is your ans:",num1+num2);
#     case "-":
#         print("here is your ans:",num1-num2);
#     case "*":
#         print("here is your ans:",num1*num2);
#     case "/":
#         if (num2==0 or num1==0):
#           print("one cant be zero for this opertaion !");
#         else:
#             print("here is your ans:",num1/num2);
#     case "_":
#         print("please enter a valid opertaion !");
# num1 = int(input("enter a number:"));
# for i in range(1,num1+1):
#     print(i);
# num1 = int(input("enter a number:"));
# for i in range(1,11):
#     print(f"{num1} X {i} = {num1*i}")
# n = int(input("enter a number:"));
# print(f"sum of all number is {(n*(n+1))/2}");
# num = input("enter a number:")
# print(int(str(num)[::-1]));
# for i in range(1,11):
#     if(i==5):
#         continue;
#     print(i);
# n = int(input('enter a number :'))
# for i in range(0,n):
#     if(i==5):
#      continue;  
#     print(i)  
# name = "vikas sharma";
# print(name[0]);
# print(name[-1]);
# print(len(name));
# h = "hello";
# w = "world";
# print(h+" "+w)
# text = "python programming";
# print(text[0:7]);
# print(text[-6:]);
# print(text[::2]);
# print(text[::-1]);
# print(text);
# print(text.tittle());
# count = 0;
# text = " i love python programming ".strip();
# for i in range(len(text)):
#    if(text[i]=="o"):
#     count +=1;
# print(count);
# string = "123abc";
# print(string.isalnum());
# name = "Vikas";
# age = 25;
# print(f"My name is {name} and I am {age} years old")
# sentence = "Coding in python is fun"
# print(sentence.replace("fun","awesome"));
# print(sentence.find("python"))
# print(sentence.upper());
# str1 = "aeiou";
# count = 0;
# for i in range(len(str1)):
#     if(str1[i]=="a" or str1[i]=="e" or str1[i]=="i" or str1[i]=="o" or str1[i]=="u" ):
#       count +=1;
# print(count);
# str1 = input("Enter a string: ")
# # if(str1==str1[::-1]):
# #     print("this is a palindrom")
# # else:
# #     print("this is not a palindrom")
# i = 0
# j = len(str1) - 1

# while i < j:
#     if str1[i] != str1[j]:
#         print("This is not a palindrome")
#         break
#     i += 1
#     j -= 1
# else:
#     print("This is a palindrome");

# def greet():
#     print("Hello,Python Learner!")

# greet()
# x = int(input("enter the number for square:"));
# def square(x):
#     return x*x;
# # print(square(x))
# first = input("enter your first name: ");
# last = input("enter your last name: ");
# def full_name(first,last):
#     return f"{first} {last}";
# print(full_name(first,last)) 
# x = [1,2,3,4,5]

# sum = lambda x :x+2
# x = list(map(sum,x));
# print(x);
# n = int(input("enter a number :"))
# def factorial(n):
#     if(n==1): 
#         return 1;
#     return n * factorial(n-1);
# print(factorial(n));
# def sum_of_digits(n):
#     if(n==0):
#      return 0;
#     return n%10 +sum_of_digits(n//10);  
# print(sum_of_digits(2345));
# print(sum_of_digits(1000));
# def hello(a,b):
#     ''' hello bhai chal gaya '''
#     return a+b;
# this is the code of lists --------->
# print(hello.__doc__)
# marks = [23,1,21,53,67];
# print(marks);
# marks[0] = "vikas";
# print(marks);
# fruits = ["apple","banana","cherry"];
# print(fruits[0]);
# fruits[1] = "orange";
# print(fruits)
# print(len(fruits));
# list = [i for i in range(1,11)]
# print(list[0:3])
# print(list[-3:])
# numbers = [5,2,9,1,7];
# numbers.sort();
# print(numbers);
# numbers.append(10);
# print(numbers);
# names = ["Alice","Bob","charlie"];
# names.insert(1,"david")
# print(names);
