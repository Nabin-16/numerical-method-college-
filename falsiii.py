import numpy as np
import pandas as pd
import math

# Get user-defined equation
eqn = input("Enter the equation in terms of x (e.g., 'math.sin(x) + x**2 - 3'): ")

# Define function using eval() (with restricted dictionary)
def f(x):
    return eval(eqn, {"__builtins__": None}, {"x": x, **math.__dict__})

# Regula Falsi Method with Table Output
def regula_falsi(a, b, tol, max_iter):
    if f(a) * f(b) >= 0:
        print("No root found in the given interval.")
        return None

    iterations = []  # Store iteration details

    for itr in range(1, max_iter + 1):
        c = (a*f(b) -b*f(a)) / (f(b) - f(a))

        # Store iteration data
        iterations.append([itr, a, b, c, f(a), f(b), f(c)])

        # Stop if root is found within tolerance
        if abs(f(c)) < tol:
            print(f"\nRoot found at x = {c:.6f} after {itr} iterations.")
            break

        if f(a) * f(c) < 0:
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