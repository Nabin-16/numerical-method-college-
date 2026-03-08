# To find lagrange interpolation polynomial for a given data
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
n = int(input('Enter the number of data: '))
X=np.array(list(map(float, input('Enter the x data: ').split())))
y=np.array(list(map(float, input('Enter the y data: ').split())))
xp=float(input('Enter point to interpolate: '))
x= sp.symbols('x')
poly = 0
for i in range(n):
    lf = 1
    for j in range(n):
        if i != j:
            lf *= (x-X[j]) / (X[i]-X[j])
    poly += y[i] * lf
poly = sp.simplify(poly)
print('The lagrange interpolation polynomial is:\n', poly)
int_value = poly.subs(x, xp)
print(f'The interpolated value at x={xp} is: {int_value}')
f= sp.lambdify(x, poly, 'numpy')
x_vals = np.linspace(min(X)-1, max(X)+1, 1000)
# Visualize the output
plt.figure()
plt.plot(x_vals, f(x_vals), label='Lagrange Polynomial', color='blue')
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.title('Lagrange Interpolation')
plt.scatter(X, f(X), color="blue")
for i, val in enumerate(X):
    plt.text(val, f(val), f'{val}')
plt.scatter(xp, f(xp), color="red")
plt.show()



