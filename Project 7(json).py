# convert the following dictionary to json
import json
# Student_data={"name":"David","age":13,"marks":87}
# print(type(Student_data))
# data=json.dumps(Student_data)
# print(data)
# print(type(data))
#
# #Access the value of age from the given json data
# Student_data="""{"name":"David","age":13,"marks":87}"""
# data1=json.loads(Student_data)
# print(data1["age"])

#Pretty print following json data
# Student_data={"name":"David","age":13,"marks":87}
# data=json.dumps(Student_data,indent=4,separators=(",","="))
# print(data)

#Sort the following Json key and write  them into file
# Student_data={"name":"David","age":13,"marks":87}
# f=open("demo.json","w")
# data=json.dumps(Student_data,indent=4,sort_keys=True)
# f.write(data)
# print("the data has been added to file",data)

#Access the nested key marks from the following nested data
import json
Student_data="""{"Student":
                 { "grade":
                  {"name":"David","marks":87,}
                 }
                }"""

data=json.loads(Student_data)
print(data["Student"]["grade"]["marks"])