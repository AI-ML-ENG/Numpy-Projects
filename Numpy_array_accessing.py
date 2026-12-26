import numpy as np
m1=np.array([[1,2,4],[6,7,8],[1,5,8]])
m2=np.array([[6,7],[1,2],[8,7]])
n=input('enter array')
ii=len(m1)
iii=len(m2)
l=int(input('enter list index'))
m=int(input('index you want 0 to ...'))
if n == 'm1':
    if l < ii:
        i = len(m1[l])
        if m <= i:
            print(m1[l][0:m])
        else:
            print('dumb2')
    else:
        print('dumb1')
if n == 'm2':
    if l < iii:
        i2 = len(m2[l])
        if m <= i2:
            print(m2[l][0:m])
        else:
            print('dumb2')
    else:
        print('dumb1')


