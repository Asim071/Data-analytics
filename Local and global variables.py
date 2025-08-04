# Local variable
x=24
print(x)
def hi():
    x=25
    return x
print(hi())
print(x)

#Global variable
x=24
print(x)
def hi():
    global x
    x=25
    return x
print(hi())
print(x)
