#To fit the second order curve y=a+bx+cx^2 to the given data using least squares method
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
x = np.array(list(map(float, input("Enter the x values separated by space: ").split())))
y = np.array(list(map(float, input("Enter the y values separated by space: ").split())))
n = len(x)
A=[[n, np.sum(x), np.sum(x**2)],
   [np.sum(x), np.sum(x**2), np.sum(x**3)],
   [np.sum(x**2), np.sum(x**3), np.sum(x**4)]]
B=[[np.sum(y)], [np.sum(x*y)], [np.sum(x**2*y)]]
print(f'The coefficients matrix of normal equations:\n',np.matrix(A))
print(f'The constants of normal equations:\n',np.matrix(B))
inv_A= np.linalg.inv(A)
coefficients = np.dot(inv_A, B)
a= coefficients[0]
b= coefficients[1]
c= coefficients[2]
print(f'The curve of best fit is: y = {a} + {b}x + {c}x^2')
X = np.linspace(min(x)-10, max(x)+10, 1000)
Y = a + b * X + c * X**2
plt.plot(X, Y, color='blue', label='y=a + bx + cx^2')
plt.scatter(x, y, color='red', label='Data Points')
plt.title('Least Squares Fit of Second Order Curve')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.grid()
plt.show()

