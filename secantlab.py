import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
eqn = input("Enter the equation in terms of x using python syntax: ")
def F(x, eqn):
    return eval(eqn)
def f(x):
    return F(x, eqn)
a,b= float(input("Enter the first initial guess: ")), float(input("Enter the second guess: "))
if f(a)==f(b):
    print('The value becomes infinite. Try another guess.')
else:
    e, N = float(input("Enter the error tolerance: ")), int(input("Enter the maximum number of iterations: "))
    itr = 1
    A= []
    E= []
    while itr <= N:
        fa = f(a)
        fb = f(b)
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        error = abs(fc)
        A.append([itr, a, b, c, fa, fb, fc])
        E.append(c)
        if error < e:
             A = pd.DataFrame(A, columns=['Iteration', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)'])
             print(A.to_string(index=False))
             print(f'The approx. root is {c} after {itr} iterations with error tolerance {e}')
             break
        if fc == 0.0:
            print(f'Root found at x = {c} after {itr} iterations')
            break
        a,b = b,c
        if fa==fb:
            print('The value becomes infinite. Change the initial guess.')
            break
        itr += 1
    if itr > N:
        print(f'No root found within the error tolerance {e} after {N} iterations')
x = np.linspace(-10, 10, 1000)
E = np.array(E)
plt.plot(x, f(x), color='r', label=eqn)
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.title('Secant Method for Root Finding')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid()
plt.scatter(E, f(E), color='blue')
for i, val in enumerate(E):
        plt.text(val, f(val), f'{i+1}')
plt.show()