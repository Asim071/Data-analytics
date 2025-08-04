a="apple","mango","banana",1,34,47
b="Cat",
# print(type(b))
#
# #slicing
# print(a[0:3])
# print(a[2:])
#
# print(a[::2])
# print(a[2::-1])
#
# #for loop
# for i in a:
#     print(i)
#
# #along with range and len
# for i in range(len(a)):
#     print(a[i])
#
# #while loop
# i=0
# while i< len(a):
#     print(a[i])
#     i+=1

#How to add something to a tuple convert to list and add something and convert back to tuple
print(type(a))

a=list(a)
a.append("98")
print(a)
a=tuple(a)
print(a)

# count
print(a.count("banana"))

#index
print(a.index("banana"))