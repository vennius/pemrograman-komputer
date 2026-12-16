'''
integer -> integer, unsigned integer
floating point
complex
boolean
string
object
datetime
'''
import numpy as np
from numpy._core import array, dtype

# arr = np.array([1, 2, 3], dtype=np.int16)
# print(arr)
# print(arr.dtype)
# print(arr.itemsize)

# arr = np.array([5], dtype=np.uint8)
# print(arr - 7)
# print(arr.dtype)
# print(arr.itemsize)

# arr = np.array([3.14159265], dtype=np.float64)
# print(arr[0])

# arr = np.array([2 + 3j, 3 - 4j], dtype=np.complex64)
# print(arr)
# print(arr.dtype)

# arr = np.array([True, False, False, True], dtype=bool)
# print(arr)
# print(arr.dtype)

# arr = np.array(["Riski", "Nopal", "Nizwa"], dtype='U10')
# arr = np.array([b'hello', b'apa kabar'], dtype='S10')
# print(arr)
# print(arr.dtype)

# arr = np.array([[1,2], {'b': 1}, lambda x: x ** 2], dtype=object)
# print(arr)
# print(arr.dtype)

arr = np.array(["2020-01-01", "2026-12-12"], dtype="datetime64[D]")
print(arr)
print(arr.dtype)
print(arr[1] - arr[0])
