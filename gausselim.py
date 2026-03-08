#To solve the system of linear equations using Gauss Elimination method with partial pivoting using python programming
import numpy as np
n= int(input("Enter the number of variables: "))
print("Enter the augmented matrix:")
A = []
for i in range(n):
    A.append(list(map(float, input(f'Enter {i+1}th row:').split())))
A = np.array(A)
print("The augmented matrix is:\n", A)
for i in range(n):
    # Partial pivoting
    pivot_row = np.argmax(np.abs(A[i:, i])) + i
    A[[i, pivot_row]] = A[[pivot_row, i]]
    
    # Forward elimination
    for j in range(i + 1, n):
        A[j] = A[j]-A[j, i] *A[i]/ A[i, i]
print("The upper triangular matrix is:\n")
print(A)
# Back substitution
x = np.zeros(n)
for i in range(n - 1, -1, -1):
    for j in range(n):
        if j != i:
            x[i] = (A[i,-1] - np.sum(A[i, i+1:n] * x[i+1:n])) / A[i, i]
  
print("The solution is:")
for i in range(n):
    print(f'x{i + 1} = {x[i]}')

