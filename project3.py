# write a program to find the sum of even number uptil  50
# sum=0
# for i in range(1,51):
#     if i%2==0:
#         sum+=i
#
# print("sum of all the even number",sum)
#
# # write a program to write a number and its square
# for i in range (1,21):
#     print(i,i**2)

# write a program to add first odd number using while loop
# sum=0
# n=0
# while n<=20:
#     if n%2 !=0:
#         sum+=n
#     n+=1
# print("sum of first 10 odd number",sum)

#Write a program to check if a number is divible by 8,12 upto 100 number
# for i in range (1,101):
#     if i%8==0 and i%12==0:
#         print(i)

# write a program to create billing statement of supermarket
# while True:
#     name=input("enter the customer name")
#     total=0

    # while True:
    #     print("enter the amound and quantity")
    #     amount =float(input("enter the amount:"))
    #     quantity=float(input("enter the qunatity:"))
    #     total= amount*quantity
    #     repeat= input('do you want to add more item? (yes/no):')
    #     if repeat== "no" or repeat== "NO":
    #         break
    # print("-"*40)
    # print("Name:",name)
    # print("Amount to be paid:", total)
    # print("-"*40)
    # print("****** Happy shopping ******")
    #
    # repeat1= input("do you want to go to next customr? (yes/no)")
    # if  repeat1=="no" or repeat1=="NO":
    #     break

# # Pattern problem
# for i in range(1,6):
#     for j in range (1,i+1):
#         print(j, end=" ")
#     print()
#
# # Pattern problem 2
# for i in range(1,6):
#     for j in range (1,i+1):
#         print(i, end=" ")
#     print()

#Pattern problem 3
# for i in range(1,6):
#     for j in range (6,i,-1):
#         print(i, end=" ")
#     print()

#Pattern Problem 4
# for i in range(1,6):
#     for j in range (5,i,-1):
#         print(" ", end =" ")
#     for k in range(i):
#         print("*", end =" ")
#     print()
#
# #Pattern Problem 5
# for i in range(1,6):
#     for j in range(i, 0, -1):
#         print(j, end=" ")
#     print()

#Pattern Problem 6
for i in range(1,6):
     for j in range(1, i+1):
         print("*", end=" ")
     print()
for i in range(5,0,-1):
    for k in range(0,i-1):
        print("*", end=" ")
    print()

# Pattern problem 7
for i in range(1,11):
    for j in range(1,i+1):
        print(i*j, end=" ")
    print()
