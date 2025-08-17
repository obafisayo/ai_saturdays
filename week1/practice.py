import numpy as np
import array as arr

# newArr = arr.array('i', [1, 3, 5, 6, 7])
# print("printing new array of integers")
# print(newArr)

days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
# daysArray = arr.array(days)
# print("printing days array")
# print(daysArray)

# monthArr = arr.array('i', ['jan', 'feb', 'march', 'april', 'may', 'june']) # cannot work
# print("printing month array")
# print(monthArr)

my_arr = np.arange(0,100)
print("printing an array from 0 to 99")
print(my_arr)

my_arr2 = np.arange(0, 1, 0.3);
print("printing array two")
print(my_arr2)

print("printing array of zeros")
zeroarray = np.zeros(4);
print(zeroarray)

print("Printing arrays of ones")
onesarray = np.ones(4);
print(onesarray)

print("printing arrays of one * 4")
arrayoffours = 4 * np.ones(4)

print("printing a 2d array")
twodarray = np.array([[2, 3, 4], [1, 5, 8]])
print(twodarray)

print("reshaping a 2 d array")
print(twodarray.reshape(3, 2))

print("slicing 2d array")
print(twodarray[1, :])
print(twodarray[::2])

print("printing a 3d array")
threedarray = np.array([[[2, 3, 4], [3, 4, 5]], [[2, 3, 4], [3, 4, 5]], [[2, 3, 4], [3, 4, 5]]])
print(threedarray)

twobythree = np.ones((2, 3))
print(twobythree)

arRange = np.arange(0, 10, 2)
print(arRange)

linspaceRange = np.linspace(0, 1, 5)
print(linspaceRange)

TuplesArr = np.array(((2, 3), (3, 4), (5, 6)), dtpye="complex")
print(TuplesArr)
