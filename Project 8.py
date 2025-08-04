#Write a program to start a dictionary by value
# a={"a":12,"b":89,"c":76,"d":23,"e":9}
# a=sorted(a.values())
# print(a)
#
# #Write a python script to print dictionary where keys are number between 1 and 15 and values are square of keys
# a={}
# for i in range (1,16):
#     a[i]= i*i
# print(a)

#Write a program to multiply all item in dictionary
a={"a":12,"b":89,"c":76,"d":23,"e":9}
print(a["c"])
prod=1
for i in a:
    prod*=a[i]
print(prod)

#Write a program to sort a dictionary by key
a={"a":12,"b":89,"c":76,"d":23,"e":9}
a=sorted(a.keys())
print(a)