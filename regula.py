#To find a real root of a non-linear equation using the regula falsi using python programming
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math
eqn = input("Enter the equation in terms of x using python syntax");
def F(x, eqn):
    return eval(eqn, {"__builtins__": None}, {"x": x, **math.__dict__})
def f(x):
   return F(x, eqn)
a,b =float(input("Enter the first initial guess: ")), float(input("Enter the second guess: "))
if f(a)*f(b) > 0:
    print(f'No root found in the interval [{a}, {b}]')
else:
    e,N= float(input("Enter the error tolerance: ")), int(input("Enter the maximum number of iterations: "))
    itr=1
    A=[]
    E=[]
    while itr <= N:
        c = a-((b-a)*f(a))/(f(b)-f(a))
        A.append([itr, a, b, c, f(a), f(b), f(c)])
        E.append(c)
        if f(c) == 0.0:
            print(f'Root found at x = {c} after {itr} iterations')
            break
        elif f(a) * f(c) < 0:
            b = c
        else:
            a = c
        error= abs(b - a)
        if error < e:
            break
        itr += 1
    else:
        print(f'No root found within the error tolerance {e} after {N} iterations')
    A=pd.DataFrame(A, columns=['Iteration', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)'])
    print(A.to_string(index=False))
    print(f'The approx. root is {c}after {itr} iterations with error tolerance {e}')        
    x= np.linspace(-5, 5, 1000)
    E = np.array(E)
    plt.plot(x, f(x), color='r',label=eqn)
    plt.axhline(0, color='black')
    plt.axvline(0, color='black')
    plt.title('Bisection Method for Root Finding')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.legend()
    plt.grid()
    plt.scatter(E, f(E), color='blue')
    for i, val in enumerate(E):
        plt.text(val, f(val),f'{i+1}')
    plt.show()