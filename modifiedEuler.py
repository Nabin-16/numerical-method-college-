# To solve initial value problem of 1st order by using Heunn's(modified Euler's) method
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
    y_predict = y + h * f(x, y)
    y_correct = y + (h / 2) * (f(x, y) + f(x + h, y_predict))
    y = y_correct
    x += h
    L.append([x, y])
    x_list.append(x)
    y_list.append(y)
L = pd.DataFrame(L, columns=['x', 'y'])
print("The solution of the ODE using RK-4 method is:")
print(L)
plt.plot(x_list, y_list, marker='o', label='RK-4 Solution', color='blue')
plt.xlabel('x')
plt.ylabel('y')
plt.title('RK-4 Method for ODE')
plt.grid()
plt.legend()
plt.show()