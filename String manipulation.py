# a="hello world"
# print(type(a))
# print(a)
#
# print(len(a))
#
# print(a.index("o",6,11))
#
# name=" Asim "
# b= "My name is {}"
# print(b.format(name))
#
# print(a.center(20," "))

a= "hello"
b="Hello123"
c="123456"
d="HELLO"
e=" "
f="Hello 123@"
g="1.234"
h="Hello World"

#isalnum
print(a.isalnum())
print(c.isalnum())

#isalpha
print(a.isalpha())

#isdecimal
print(g.isdecimal())
print(c.isdecimal())

#isdigit
print(g.isdigit())
print(c.isdigit())

#isnumeric
print(b.isnumeric())
print(c.isnumeric())

#islower
print(a.islower())
print(d,d.islower())

#isupper
print(a,a.isupper())
print(d.isupper())

#isspace
print(e.isspace())
print(f.isspace())

#istitle
print(d.istitle())
print(h.istitle())

#endswith()
print(h.endswith("d"))

#startwith()
print(h.startswith("H"))

#swapcase()
print(h,h.swapcase())

#strip()
i= "  222Gold is currency ### "
print(i.strip("2,#, "))

#split()
j="#GOLD#IS#CURRENCY#"
print(j.split("#"))

#ljust()
a= " Dark Knight "
x=a.ljust (20,"-")
print(x, " is an epic movie")

#rjust
y=a.rjust(20,"$")
print(y, " is an epic movie")

#replace()
a="my name is john"
print(a.replace("john","Bruce"))

#rindex()
k= "Dark knight rises"
print(k.rindex("Dark"))

#rfind()

# String slicing
a="Dark knight"
print(a[0:4])
print(a[:4])

print(a[-6:])

b="0123456789"
print(b[::2])
print(b[::-1])
print(b[:6:-1])