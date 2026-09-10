#creating arrays
#0 dimension array
import numpy as np
arr0 = np.array(23)
print(arr0)
print("_"*40)

#1 dimension array
import numpy as np
arr1 = np.array([20,30,40,50])
print(arr1)
print("_"*40)

#2 dimension array
import numpy as np
arr2 = np.array([[10, 20, 30, 40],[50, 60, 70, 80]])
print(arr2)
print("_"*40)

#3 dimension array
import numpy as np
arr3 = np.array([[[10, 20, 30, 40],[40, 50, 60, 70]], [[80, 90, 100,110],[120, 130, 140, 150]]])
print(arr3)
print("_"*40)

import numpy as np
a1 = np.array([[12,56,77],[23,44,80]])
print(a1)
print(a1.size)
print(a1.ndim)
print(a1.dtype)
print(a1.itemsize)
print("="*40)


print("Array Indexsing in numpy")
# array indexsing in 1 dimension array

import numpy as np
arr1 = np.array([20, 30, 40, 50])
print(arr1[0])






# array sorting
import numpy as np

arr = np.array([7, 6, 3, 3, 8, 4, 5, 9])
print("\n sorting array",np.sort(arr))

arr = np.zeros((4,5))
print("\n Zeros array",arr)

arr = np.ones((4,5))
print("\n ones array",arr)

arr_reshape = np.arange(0, 11, 2)
print("\n arange array",arr_reshape)

arr1 = arr_reshape.reshape(3,2)
print("\n reshape array",arr)

arr = arr1.ndim
print("\n dimention array",arr)

arr = np.size(arr1)
print("\n size array",arr)

arr = np.shape(arr1)
print("\n shape array",arr)

arr = np.full((4,5), 100)
print("\n ones array",arr)

arr = np.eye((4))
print("\n ones array",arr)

arr = np.linspace(1, 5, 4)
print("\n linspace array",arr)

arr = np.logspace(4,5,7)
print("\n logspace array",arr)

arr = np.random.randint(0,15,10)
print("\n random integer array",arr)

arr = np.random.rand(1,5)
print("\n random floating array",arr)

arr = np.empty((2,2))
print("\n Empty random array",arr)

print("\n=====Mathmatical function=====")
arr_a = np.array([[4, 5, 2, 6],
                  [3, 7, 8, 4]])
 
arr_b = np.array([[2, 5, 9, 4],
                  [7, 6, 5, 2]])
sum_num =  np.sum((arr_a, arr_b))
print("\n sum number",sum_num)
sum_ind = np.sum(arr_a[1:2], axis = 0)
print("\n row and colum sum",sum_ind)




