#To evaluate the integral of a f(x) from a to b using simpon's 3/8 rule
import numpy as np
import matplotlib.pyplot as plt
a = float(input("Enter the lower limit a: "))
b = float(input("Enter the upper limit b: "))
n=int(input("Enter the number of subintervals n: "))
if n % 3 != 0:
    raise ValueError("n must be a multiple of 3 for Simpson's 3/8 Rule.")
h=(b-a)/n
func = input("Enter the intergrand function f(x) using python syntax: ")
def f(x, func):
    return eval(func)
def y(x):
    return f(x, func)
x = np.linspace(a, b, n+1)
I=0
S1=0
S2=0
for i in range(1, n):
    if i % 3 == 0:
        S2 += y(x[i])
    else:
        S1 += y(x[i])
I = ((3*h)/8) * (y(x[0]) + 3*S1 + 2*S2 + y(x[n]))
print(f"The approximate value of the integral from {a} to {b} is: {I}")
plt.plot(x, [y(x) for x in x], label='f(x)', color='blue')
x_val = np.linspace(a-10, b+10, 1000)
plt.plot(x_val, [y(x) for x in x_val], color='red', label='f(x) - Extended')
y_val = [y(x) for x in x]
for i in range(0,n,3):
    xs=x[i:i+4]
    ys=y_val[i:i+4]
    plt.fill_between(xs, ys, color='lightblue')
plt.title('Simpson\'s 3/8 Rule Integration')
plt.grid()
plt.legend()
plt.show()