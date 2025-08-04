a=["Ross","Rachel","Monica","Joey"]
#Write a program to swap first and fourth
a[0],a[3]=a[3],a[0]
print(a)

#Write a program to add new value at second position
a.insert(1,"Chandler")
print(a)

#Write a program to delete
a.pop(2)
print(a)

b=[12,3,45,67]
#Write a program  to multiply all num

mul=1
for i in b:
    mul*=i
print(mul)

# Write a program to get the largest and smallest number from list
b.sort()
print(b)

print(b[-1])

print(b[0])

