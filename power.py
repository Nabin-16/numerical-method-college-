# To find the dominant eigen value and corresponding eigen vector of a square matrix using Power method
import numpy as np
import pandas as pd
n = int(input('Enter the order of square matrix:'))
A =[]
for i in range (n):
    A.append(list(map(float, input(f'Enter {i+1}th row:').split())))
A = np.array(A)
print('The matrix is A:\n', np.matrix(A))
x = np.array(list(map(float, input('Enter the initial vector:').split())))
x= np.array(x)
e, N = float(input("Enter the tolerable error")), int(input("Enter the max no. of iterations"))
itr =1
T=[]
oldev=0
while itr<=N:
    y=np.dot(A,x)
    maxev= abs(max(y, key=abs))
    for i in range(n):
        x=y/maxev
    T.append([itr, maxev]+ [x[i] for i in range(n)])
    err = abs(oldev-maxev)
    if err<e:
        break
    oldev=maxev
    itr+=1
if itr>N:
    print(f'No Dominant eigenvalue found in {N} iteration!')

else:
    print('the solution is:')
    print(x)
    T=pd.DataFrame(T, columns=['Iteration','Max_eigen_value']+[f'x{i+1}' for i in range(n)])
    print(T.to_string(index=False))
    
   
