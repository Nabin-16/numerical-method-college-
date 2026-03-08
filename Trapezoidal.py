# to evaluate finite integral of f(x) from a to b using trapezoidal rule
import numpy as np
import matplotlib.pyplot as plt
a=float(input("Enter the lower limit a: "))
b=float(input("Enter the upper limit b: "))
n=int(input("Enter the number of subintervals n: "))
h=(b-a)/n
func = input("Enter the intergrand function f(x) using python syntax: ")
def f(x, func):
    return eval(func)
def y(x):
    return f(x, func)
x = np.linspace(a, b, n+1)
I=0
S=0
for i in range(1, n):
    S += y(x[i])
I = (h/2) * (y(x[0]) + 2*S + y(x[n]))
print(f"the approximate value of the integral from {a} to {b} is: {I}")
plt.plot(x, [y(x) for x in x], label='f(x)', color='blue')
x_val = np.linspace(a-10, b+10, 1000)
plt.plot(x_val, [y(x) for x in x_val], color='red', label='f(x) - Extended')
y_val = [y(x) for x in x]
for i in range(n):
    xs= [x[i], x[i], x[i+1], x[i+1]]
    ys = [0, y_val[i], y_val[i+1], 0]
    plt.fill(xs, ys, color='green', edgecolor='blue', alpha=0.3)
plt.title('Trapezoidal Rule Integration')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid()
plt.legend()
plt.show()


