# Employee_data={"name":"John","age":24,"gender":"male"}
# print(Employee_data["gender"])

#Iteration in dictionary
Employee_data={"name":"John","age":24,"gender":"male"}

#printing all key names one by one
# for x in Employee_data:
#     print(x)
#
# # printing values
# for x in Employee_data:
#     print(Employee_data[x])
#
# #using value function
# for x in Employee_data.values():
#     print(x)
#
# # using item function
# for x,y in Employee_data.items():
#     print(x,"-",y)

#get
x=Employee_data.get("name")
print(x)

#item
a=Employee_data.items()
print(a)

#keys
b=Employee_data.keys()
print(b)

#value
c=Employee_data.values()
print(c)

#copy
d=Employee_data.copy()
print(d)

#setdefault
x=Employee_data.setdefault("age",89)
print(x)

#Nested dict
Employees={1:{"Name":"Bruce","Age":23, "Gender":"male"},
             2:{"Name":"Lisa","Age":45,"Gender":"female"},
           3:{"Name":"Kayden","Age":22,"Gender":"female"}}
print(Employees[2]["Age"])

