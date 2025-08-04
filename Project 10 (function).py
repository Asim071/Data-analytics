#Write a function to find maximum of three numbers in python
# def maximum(val1,val2,val3):
#       if val1> val2 and val1> val3:
#           print("The greatest number", val1)
#       elif val2> val1 and val2> val3:
#           print("The greatest number", val2)
#       else:
#          print("The greatest number", val3)
#
# maximum(23,56,74)

#Write a python function to create and print a list where the values are square pf number between 1 and 30

# def create_list():
#     l=[]
#     for i in range (1,31):
#         l.append(i**2)
#
#     return l
# print(create_list())

#Write a program take a number as parameter and check if it's prime or not

# def check_prime(num):
#     if num==1:
#         print("It is not a prime number")
#     if num==2:
#         print("It is prime number")
#     if num>2:
#        for i in range(2,num):
#           if num%i==0:
#             print("It is not a prime number")
#             break
#        else:
#         print("It is a prime number")
#
# check_prime(11)

#Write a function to sum all the number in a list
# def add(num):
#     total=0
#     for i in num:
#         total+=i
#     return (total)
#
# print(add([12,74,54,23,14]))

#Using Recursion
# def add(num):
#     if len(num)==1:
#         return (num[0])
#     else:
#        return (num[0])+ add(num[1:])
#
# print(add([12,74,54,23,14]))

#Write a python program to solve the Fibonacci sequence using Recursion

def fs(num):
    if num==1:
        return (0)
    elif num==2:
        return (1)
    else:
        return (fs(num-1)+fs(num-2))

print(fs(14))

