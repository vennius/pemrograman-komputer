'''
# ndarray

ndarray -> N Dimensional Arrray

1d -> vektor [1, 2, 3, 4, 5]
2d -> matriks [[1, 2, 3], [4, 5, 6]]
3d -> Tensor []

'''

import numpy as np

arr_1d = np.array([1, 2, 3])
print("Array 1D:\n", arr_1d, "\n")

arr_2d = np.array([[1, 2], [3, 4]])
print("Array 2D:\n", arr_2d, "\n")

arr_3d = np.array([ [ [1, 2, 3], [4, 5, 6] ], [ [7,8,9], [10,11,12]]])
print("Array 3D:\n", arr_3d, "\n")
