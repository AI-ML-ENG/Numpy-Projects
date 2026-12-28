import numpy as np
a1=np.array([[1,2,3],[8,9,5]])
a2=np.array([[[1,2,3],[8,9,5]],[[4,6,7],[3,9,2]],[[1,2,3],[8,9,5]]])
print(np.max(a1,axis=0))
print(np.max(a1,axis=1))

print(np.max(a2,axis=0))
print(np.max(a2,axis=1))
print(np.max(a2,axis=2))
