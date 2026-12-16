import numpy as np

data = [[1, 2, 3], [4, 5, 6]]

# arr = np.array(data, dtype=np.int32)
# arr_copy = np.asarray(arr)
#
# print(arr)
# print(arr.dtype)
#
#
# print(arr_copy)
# print(arr_copy.dtype)

# Zeros
# arr = np.zeros((2,3), dtype=np.int32)
# print(arr)
# print(arr.dtype)

# Ones
# arr = np.ones((2,3), dtype=np.float32)
# print(arr)
# print(arr.dtype)

# Full
# arr = np.full((3,3), 255, dtype=np.int32)
# arr -= 300
# print(arr)
# print(arr.dtype)

# Arange
# arr = np.arange(0, 100, 2)
# print(arr)

# Linspace
# arr = np.linspace(0, 1, 5)
# print(arr)

# Matriks Identitass
# arr = np.eye(3)
# print(arr)

# arr = np.identity(3)
# print(arr)

# Matriks diagonal
# arr = np.diag([1, 3, 5])
# print(arr)

# Array Random
# arr = np.random.rand(2,3)
# print(arr)
# arr = np.random.randn(2,2)
# print(arr)
# arr = np.random.randint(1, 100, size=(3,3))
# print(arr)

def hitung(i, j):
    return i + j

arr = np.fromfunction(hitung, (3,3))
print(arr)
