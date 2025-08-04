import numpy as np

arr= np.array([[10,20,30,40],[50,60,70,80],[20,40,80,70]])
#
# print(arr)
# print(type(arr))

#Slicing
print(arr[0:3])
print(arr[3:])
print(arr[0:2, 0:2])
print(arr[1,0:3])
print(np.shape(arr))
print(np.size(arr))
print(np.ndim(arr))
print(arr.dtype)

