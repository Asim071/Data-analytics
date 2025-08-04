# fruits=["apple","mango","banana"]
# print(fruits)
# print(type(fruits))
#
# #Slicing
# print(fruits[-2])
# print(fruits[0:2])
# print(fruits[::2])
# print(fruits[-1:-3:-1])

#List iteration
#for loop
a=["Hulk","Thor","Iron man","Antman"]
for i in a:
    print(i)

#Iteration using range and length
# for i in range(len(a)):
#     print(a[i])

#Iteration using while loop
# i=0
# while i< len(a):
#     print(a[i])
#     i+=1
#
# #Short hand for loop
# [print(i) for i in a]

#len()
print(len(a))

#to count of occurrence
print(a.count("Thor"))

#to append
a.append("Spiderman")
print(a)

#to add at specific location
a.insert(1,"vision")
print(a)

#to remove
a.remove("Thor")
print(a)

#to remove at specific location
print(a.pop(1))
print(a)

#to create a copy of list
b=a.copy()
print(b)

# to access an element
print(a.index("Antman"))

#to extend the list
c=["Thor","Vision"]
a.extend(c)
print(a)

#to reverse the list
a.reverse()
print(a)

#to sort the list
a.sort()
print(a)

#to clear all data from list
# a.clear()
# print(a)

#List
l1=[30,40,50,60]
l2=[]
for i in l1:
     if i>45:
         l2.append(i)

print(l1,"\n",l2)

#List comprehension
l3=[i for i in l1 if i >45]
print(l3)