import numpy as np
import pandas as pd
import sympy as sp

# Define symbols
x, y = sp.symbols('x y')

# User input for the two equations
f1_str = input("Enter the first equation in terms of x and y (e.g., 'x**2 + y**2 - 4'): ")
f2_str = input("Enter the second equation in terms of x and y (e.g., 'x - y - 1'): ")

# Convert to sympy expressions
f1 = sp.sympify(f1_str)
f2 = sp.sympify(f2_str)

# Jacobian matrix
J = sp.Matrix([[sp.diff(f1, x), sp.diff(f1, y)],
               [sp.diff(f2, x), sp.diff(f2, y)]])

# Lambdify functions for fast evaluation
F = sp.lambdify((x, y), [f1, f2], 'numpy')
J_func = sp.lambdify((x, y), J, 'numpy')

# Initial guesses and parameters
x0 = float(input("Enter initial guess for x: "))
y0 = float(input("Enter initial guess for y: "))
tol = float(input("Enter error tolerance: "))
max_iter = int(input("Enter maximum number of iterations: "))

iterations = []
for itr in range(1, max_iter + 1):
    F_val = np.array(F(x0, y0), dtype=float)
    J_val = np.array(J_func(x0, y0), dtype=float)
    try:
        delta = np.linalg.solve(J_val, -F_val)
    except np.linalg.LinAlgError:
        print("Jacobian is singular. Cannot proceed.")
        break
    x1 = x0 + delta[0]
    y1 = y0 + delta[1]
    error = np.linalg.norm([x1 - x0, y1 - y0], ord=np.inf)
    iterations.append([itr, x0, y0, F_val[0], F_val[1], x1, y1, error])
    if error < tol:
        print(f"\nSolution found at x = {x1}, y = {y1} after {itr} iterations.")
        break
    x0, y0 = x1, y1

df = pd.DataFrame(iterations, columns=['Iteration', 'x0', 'y0', 'f1(x0,y0)', 'f2(x0,y0)', 'x1', 'y1', 'Error'])
print("\nIteration Table:")
print(df.to_string(index=False))