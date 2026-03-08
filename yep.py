# To find a real root of a non-linear equation using the Regula Falsi method in Python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

eqn = input("Enter the equation in terms of x using python syntax: ")
def F(x, eqn):
    return eval(eqn)
def f(x):
    return F(x, eqn)

a = float(input("Enter the first initial guess: "))
b = float(input("Enter the second guess: "))
if f(a) * f(b) > 0:
    print(f'No root found in the interval [{a}, {b}]')
else:
    e, N = float(input("Enter the error tolerance: ")), int(input("Enter the maximum number of iterations: "))
    itr = 1
    A = []
    E = []
    while itr <= N:
        fa= f(a)
        fb = f(b)
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        fc= f(c)
        A.append([itr, a, b, c, f(a), f(b), f(c)])
        E.append(c)
        error = abs(fc)
        if error < e:
            break
        if fc == 0.0:
            print(f'Root found at x = {c} after {itr} iterations')
            break
        elif fa * fc < 0:
            b = c
        else:
            a = c
        
        if abs(b-a) < e:

            break
        itr += 1
    A = pd.DataFrame(A, columns=['Iteration', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)'])
    print(A.to_string(index=False))
    if itr <= N:
        print(f'The approx. root is {c} after {itr} iterations with error tolerance {e}')
    else:
        print(f'No root found within the error tolerance {e} after {N} iterations')

x = np.linspace(-5, 5, 1000)
E = np.array(E)
plt.plot(x, f(x), color='r', label=eqn)
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.title('Regula Falsi Method for Root Finding')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid()
plt.scatter(E, f(E), color='blue')
for i, val in enumerate(E):
        plt.text(val, f(val), f'{i+1}')
plt.show()