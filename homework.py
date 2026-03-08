import math

def f(x):
    return x * math.tan(x) + 1  # Define the function

def regula_falsi(a, b, tol):
    if f(a) * f(b) >= 0:
        print("Invalid initial guesses, f(a) and f(b) must have opposite signs.")
        return None
    
    iterations = 0
    while True:
        iterations += 1
        x_c = b - (f(b) * (b - a)) / (f(b) - f(a))  # Regula Falsi formula
        
        if abs(f(x_c)) < tol:  # Check for convergence
            break
        
        if f(a) * f(x_c) < 0:
            b = x_c  # Update b
        else:
            a = x_c  # Update a
    
    return iterations

# Set initial values
a, b = -2, -1  # Interval
tol = 0.0001    # Error tolerance

iterations_needed = regula_falsi(a, b, tol)

print(f"Number of iterations needed: {iterations_needed}")