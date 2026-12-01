import numpy as np
arr1=np.array([1,2])
arr2=np.array([[1,2],[3,4]])
arr3=np.array([[[1,2,3.6],[1,2.7,3]],[[1,2,3],[1,2,3]]])
print(f'''shape:{arr1.shape} dimension:{arr1.ndim} 
size:{arr1.size} data type:{arr1.dtype}''')
print(f'''shape:{arr2.shape} dimension:{arr2.ndim} 
size:{arr2.size} data type:{arr2.dtype}''')
print(f'''shape:{arr3.shape} dimension:{arr3.ndim} 
size:{arr3.size} data type:{arr3.dtype}''')