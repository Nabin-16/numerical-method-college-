import numpy as np
import scipy.linalg as slg
n=int(input('No. of variables:  '))
A=[]
for i in range (n):
    A.append(list(map(float, input(f'Enter {i+1}th row:').split())))
print('The matrix is A:\n', np.matrix(A))
B=np.array(list(map(float, input('Enter the constant vector: ').split())))
B = np.array(B)
print('The output vector is B:\n', np.matrix(B))
A = np.array(A)
P, L, U = slg.lu(A)
lum=slg.lu_factor(A)
print('The lower triangular matrix is L:\n', L)
print('The upper triangular matrix is U:\n', U)
print('The permutation matrix is P:\n', P)
x = slg.lu_solve(lum, B)
print('The solution is:\n')
print(x)