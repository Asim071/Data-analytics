a=123
b=1.23
print(type(a))
print(type(b))
#implicit conversion type
c=a+b
print(c)
a=int(a)
#explicit conversion type
print("after conversion",type(a))


