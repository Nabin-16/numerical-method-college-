import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
eqn = input("Enter the equation in terms of x using python syntax: ")
def F(x, eqn):
    return eval(eqn)
def f(x):
    return F(x, eqn)
def g(f,x,h=1e-5):
    return (f(x+h) - f(x-h)) / (2*h)
a = float(input("Enter the first initial guess: "))
if g(f, a) == 0:
    print(f'The derivative at the initial guess is zero. Try another guess.')
else:
    e, N = float(input("Enter the error tolerance: ")), int(input("Enter the maximum number of iterations: "))
    itr = 1
    A = []
    E = []
    while itr <= N:
        b = a - f(a) / g(f, a)
        A.append([itr, a, b, f(a), g(f, a)])
        E.append(b)
        if abs(f(b)) < e:
            A = pd.DataFrame(A, columns=['Iteration', 'a', 'b', 'f(a)', 'g(f,a)'])
            print(A.to_string(index=False))
            print(f'The approx. root is {b} after {itr} iterations with error tolerance {e}')
            break
        a = b
        if g(f, a) == 0:
            print(f'The derivative at the new guess is zero. Try another guess.')
            break
        itr += 1
    else:
        print(f'No root found within the error tolerance {e} after {N} iterations')
x = np.linspace(-10, 10, 1000)
E = np.array(E)
plt.plot(x, f(x), color='r', label=eqn)
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.title('Newton-Rapshon Method for Root Finding')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid()
plt.scatter(E, f(E), color='blue')
for i, val in enumerate(E):
        plt.text(val, f(val), f'{i+1}')
plt.show()