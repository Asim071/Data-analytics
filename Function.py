# def hello():
#     print("Hi")
#
# hello()
#
# def add():
#     x=56
#     y=78
#     print(x+y)
# add()

# def add(x,y):
#     print(x+y)
#
# add(12,45)
# add(20,75)
#
# def hello(*name):
#     print("hell, my name is", name[1])
#
# hello("john","lisa","Parker")
#
# def hi():
#     return("Go on")
# print(hi())
#
# def add(a,b):
#     return (a+b)
# print(add(45,75))
#
# #Recursion
# def hell():
#     print("Yo")
#     return hell()
#
# print(hell())

# def fact(n):
#     if n==1:
#         return 1
#     else:
#         return n*fact(n-1)
# print(fact(5))

#Lambda
a=lambda b:b*5
print(a(4))

x=lambda a,b,c:(a+b)*c
print(x(3,7,3))