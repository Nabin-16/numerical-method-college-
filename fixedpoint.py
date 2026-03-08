import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# User input for g(x) and f(x)
gx = input("Enter the iteration function g(x) using python syntax (e.g., 'np.cos(x)'): ")
fx = input("Enter the original function f(x) using python syntax (e.g., 'x - np.cos(x)'): ")

def g(x):
    return eval(gx)

def f(x):
    return eval(fx)

x0 = float(input("Enter the initial guess: "))
tol = float(input("Enter the error tolerance: "))
max_iter = int(input("Enter the maximum number of iterations: "))

iterations = []
X = [x0]

for itr in range(1, max_iter + 1):
    x1 = g(x0)
    error = abs(x1 - x0)
    iterations.append([itr, x0, x1, error, f(x1)])
    X.append(x1)
    if error < tol:
        print(f"\nRoot found at x = {x1} after {itr} iterations.")
        break
    x0 = x1

df = pd.DataFrame(iterations, columns=['Iteration', 'x0', 'x1', 'Error', 'f(x1)'])
print("\nIteration Table:")
print(df.to_string(index=False))

# Plotting
x_vals = np.linspace(-10, 10, 1000)
plt.plot(x_vals, f(x_vals), label='f(x)', color='red')
plt.plot(x_vals, g(x_vals), label='g(x)', color='green', linestyle='--')
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.scatter(X, f(np.array(X)), color='blue')
for i, val in enumerate(X):
    plt.text(val, f(val), f'{i+1}')
plt.title('Fixed Point Iteration Method')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid()
plt.show()