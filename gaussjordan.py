#To solve the system of linear equations using Gauss Elimination method with partial pivoting using python programming
import numpy as np
np.set_printoptions(precision=4, suppress=True)
n= int(input("Enter the number of variables: "))
print("Enter the augmented matrix:")
A = []
for i in range(n):
    A.append(list(map(float, input(f'Enter {i+1}th row:').split())))
A = np.array(A)
print("The augmented matrix is:\n", A)
for i in range(n):
    pivot_row = np.argmax(np.abs(A[i:, i])) + i
    A[[i, pivot_row]] = A[[pivot_row, i]]
    A[i] = A[i] / A[i, i]
    for j in range(n):
        if j != i:
            A[j] = A[j] - A[j, i] * A[i]
print("The upper triangular matrix is:\n")
print(A)
x = A[:, -1]
print("The solution is:")
print(x)