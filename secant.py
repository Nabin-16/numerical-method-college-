import numpy as np
import pandas as pd
import sympy as sp

eqn = input("Enter the equation in terms of x (use Python syntax, e.g., sin(x) + x**2 - 3): ")

x = sp.Symbol('x')
f_sympy = sp.sympify(eqn)
f_lambda = sp.lambdify(x, f_sympy, 'numpy')

# Secant Method with Table Output
def secant_method(x0, x1, tol, max_iter):
    iterations = []

    for itr in range(1, max_iter + 1):
        f_x0 = f_lambda(x0)
        f_x1 = f_lambda(x1)
        if f_x1 - f_x0 == 0:
            print("Zero denominator encountered. Stopping iteration.")
            break

        x2 = x1 - f_x1 * (x1 - x0) / (f_x1 - f_x0)
        f_x2 = f_lambda(x2)

        iterations.append([itr, x0, x1, x2, f_x0, f_x1, f_x2])

        if abs(f_x2) < tol:
            print(f"\nRoot found at x = {x2} after {itr} iterations.")
            break

        x0, x1 = x1, x2

    # Create and display DataFrame
    df = pd.DataFrame(iterations, columns=['Iteration', 'x0', 'x1', 'x2', 'f(x0)', 'f(x1)', 'f(x2)'])
    print("\nIteration Table:")
    print(df.to_string(index=False))

    return x2

# User input
x0 = float(input("Enter first initial guess: "))
x1 = float(input("Enter second initial guess: "))
tol = float(input("Enter error tolerance: "))
max_iter = int(input("Enter maximum number of iterations: "))
secant_method(x0, x1, tol, max_iter)