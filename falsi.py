import numpy as np
import pandas as pd
import sympy as sp

# Get user-defined equation
eqn = input("Enter the equation in terms of x (use Python syntax, e.g., sin(x) + x**2 - 3): ")

# Define function to evaluate safely
x = sp.Symbol('x')
f_sympy = sp.sympify(eqn)  # Converts string equation to symbolic expression
f_lambda = sp.lambdify(x, f_sympy, 'numpy')  # Converts to numerical function using NumPy

# Regula Falsi Method with Table Output
def regula_falsi(a, b, tol, max_iter):
    if f_lambda(a) * f_lambda(b) >= 0:
        print("No root found in the given interval.")
        return None

    iterations = []  # List to store iteration details

    for itr in range(1, max_iter + 1):
        c = a - (f_lambda(a) * (b - a)) / (f_lambda(b) - f_lambda(a))

        # Store iteration data
        iterations.append([itr, a, b, c, f_lambda(a), f_lambda(b), f_lambda(c)])

        # Stop if root is found within tolerance
        if abs(f_lambda(c)) < tol:
            print(f"\nRoot found at x = {c:.6f} after {itr} iterations.")
            break

        if f_lambda(a) * f_lambda(c) < 0:
            b = c
        else:
            a = c

    # Create and display DataFrame
    df = pd.DataFrame(iterations, columns=['Iteration', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)'])
    print("\nIteration Table:")
    print(df.to_string(index=False))

    return c

# User input
a = float(input("Enter first initial guess: "))
b = float(input("Enter second initial guess: "))
tol = float(input("Enter error tolerance: "))
max_iter = int(input("Enter maximum number of iterations: "))

# Execute Regula Falsi method
regula_falsi(a, b, tol, max_iter)