# Write a program to get Fibonacci series up to 10
# a=0
# b=1
# n=int(input("Enter a number here: "))
# if n==1:
#     print(1)
# else:
#     print(a)
#     print(b)
#
#     for i in range (2,n):
#      c=a+b
#      a=b
#      b=c
#      print(c)
from idlelib.zoomheight import get_window_geometry

#Write a program to check whether a number is prime no. or not
# num= int(input("Enter a number is here"))
#
# if num<=1:
#     print("it is not prime")
# else:
#     for i in range(2,num):
#         if num%i==0:
#             print("number is not a prime number")
#             break
#     else:
#         print("number is a prime number")

# Write a palindrome

# num=int(input("Enter a number"))
# temp=num
# rev=0
# while num>0:
#     dig=num%10
#     rev=rev*10+dig
#     num=num//10
# if rev==temp:
#     print("it is palindrome")
# else:
#     print("it is not palindrome")

#area calculator
print("***Area calculator***")
while True:
    print("""presss 1 to get area of square
    press 2 to get area of rectangle
    press 3 to get area of circle
    press 4 to get area of triangle""")

    choice=int(input("enter a number between 1-4"))

    if choice==1:
      while True:
          side = float(input("enter the length of one side"))
          area = side ** 2
          print("the area of square is", area)
          repeat = input("do yo want to try square again?")
          if repeat == "no":
           break




    elif choice==2:
      while True:
         length = float(input("enter the length of one side"))
         breadth = float(input("enter the length of one side"))
         area = length * breadth
         print("the area of rectangle is", area)
         repeat = input("do yo want to try rectangle again?")
         if repeat == "no":
           break


    elif choice==3:
        while True:
            radius= float(input("enter the radius of circle"))
            area=(22/7)*(radius**2)
            print("the area of circle is", area)
            repeat = input("do yo want to try circle again?")
            if repeat == "no":
                break

    elif choice==4:
        while True:
            base= float(input("enter the base of triangle"))
            height= float(input("enter the height of triangle"))
            area=0.5*base*height
            print("the area of triangle is", area)
            repeat = input("do yo want to try triangle again?")
            if repeat == "no":
                break
    else:
      print("Invalid input")
    repeat1=input("do you want to repeat menu again? ")
    if repeat1=="no":
        break
