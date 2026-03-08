# To solve initial value problem of 1st order by using Euler's method
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
ode = input("Enter the ODE in terms of x and y using python syntax: ")
def F(x,y,ode):
    return eval(ode)
def f(x, y):
    return F(x,y,ode)
x = float(input("Enter initial value of x:"))
y = float(input("Enter initial value of y:"))
h= float(input("Enter the step size h: "))
n= float(input("Enter number of steps:"))
L=[]
x_list = []
y_list = []
for i in range(int(n)):
    k = h * f(x, y)
    y += k
    x += h
    L.append([x, y])
    x_list.append(x)
    y_list.append(y)
L = pd.DataFrame(L, columns=['x', 'y'])
print("The solution of the ODE using Euler's method is:")
print(L)
plt.plot(x_list, y_list, marker='o', label='Euler\'s Solution', color='blue')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Euler\'s Method for ODE')
plt.grid()
plt.legend()
plt.show()