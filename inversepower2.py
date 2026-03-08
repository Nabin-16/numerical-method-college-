# Inverse Power Method to find the smallest eigenvalue and eigenvector
import numpy as np
import pandas as pd

n = int(input("Enter the order of square matrix: "))
A = []
for i in range(n):
    A.append(list(map(float, input(f"Enter row {i+1}: ").split())))
A = np.array(A)
print("Matrix A:\n", A)

x = np.array(list(map(float, input("Enter the initial vector: ").split())))
e = float(input("Enter tolerable error: "))
N = int(input("Enter maximum number of iterations: "))

itr = 1
T = []
oldev = 0

try:
    A_inv = np.linalg.inv(A)
except np.linalg.LinAlgError:
    print("Matrix is singular, inverse does not exist.")
    exit()

while itr <= N:
    y = np.dot(A_inv, x)
    maxev = max(y, key=abs)
    x = y / maxev
    inv_ev = 1 / maxev

    T.append([itr, inv_ev] + list(x))
    err = abs(inv_ev - oldev)
    if err < e:
        break
    oldev = inv_ev
    itr += 1

if itr > N:
    print(f"No converging smallest eigenvalue found within {N} iterations.")
else:
    print("\nThe solution is:")
    print("Eigenvalue (smallest):", inv_ev)
    print("Eigenvector:", x)

    T = pd.DataFrame(T, columns=['Iteration', 'Eigenvalue'] + [f'x{i+1}' for i in range(n)])
    print(T.to_string(index=False))