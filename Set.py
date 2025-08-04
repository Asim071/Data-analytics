# a={"Cat","Dog","Rat","Goat","Hen"}
# # print(a)
# print(type(a))
# for x in a:
#     print(x)
#
# #add
# a.add("chick")
# print(a)
#
# #pop
# a.pop()
# print(a)
#
# #remove
# a.remove("Rat")
# print(a)
#
# #discard
# a.discard("Cat")
# print(a)
#
# #copy
# a.copy()
# print(a)

a={"Cat","Dog","Rat","Goat","Hen"}
b={"Bug","Fly","Dog"}
c={"Dog", "Rat", "Cat"}
# #isdisjoint
# print(a.isdisjoint(b))
#
# #issubset
# print(c.issubset(a))
#
# #issuperset
# print(a.issuperset(c))
#
# #update
# a.update(b)
# print(a)
#
# #clear
# # print(a.clear())
# # print(a)
#
# #Union
# print(a.union(b))
# print(a)
#
# #Difference
# print(a.difference(b))

#difference update
# x=a.difference_update(b)
# print(x)

#intersection
# print(a.intersection(c))
#
# #intesection update
# a.intersection_update(c)
# print(a)

#Symetric difference
x=a.symmetric_difference(b)
print(x)

#symetric differnce update
a.symmetric_difference_update(b)
print(a)
