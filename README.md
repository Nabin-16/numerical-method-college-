# Numerical Methods in Python


## Dependencies

```
numpy  pandas  matplotlib  sympy  scipy
```

---

## Navigation

### Root-Finding Methods

| File | Method | Description |
|------|--------|-------------|
| [first.py](first.py) | Bisection Method | Brackets a root by halving an interval |
| [second.py](second.py) | Bisection Method | Alternate/lab version of bisection |
| [newtonrapson.py](newtonrapson.py) | Newton-Raphson | Fast convergence using derivative |
| [fixedpoint.py](fixedpoint.py) | Fixed-Point Iteration | Iterates `x = g(x)` until convergence |
| [secant.py](secant.py) | Secant Method | Newton-Raphson without explicit derivative |
| [secantlab.py](secantlab.py) | Secant Method | Lab version of the secant method |
| [falsi.py](falsi.py) | Regula Falsi | False-position bracketing method (sympy-based) |
| [false.py](false.py) | Regula Falsi | Alternate false-position implementation |
| [falsiii.py](falsiii.py) | Regula Falsi | Another Regula Falsi variant |
| [regula.py](regula.py) | Regula Falsi | Classic false-position with tabular output |
| [twovariable.py](twovariable.py) | Newton-Raphson (2 vars) | Solves a system of two non-linear equations |

---

### Systems of Linear Equations

| File | Method | Description |
|------|--------|-------------|
| [gausselim.py](gausselim.py) | Gaussian Elimination | Forward elimination + back substitution with partial pivoting |
| [gaussjordan.py](gaussjordan.py) | Gauss-Jordan Elimination | Full row reduction to reduced row-echelon form |
| [gaussseidal.py](gaussseidal.py) | Gauss-Seidel Iteration | Iterative solver for diagonally dominant systems |
| [LU.py](LU.py) | LU Decomposition | Factorises matrix using `scipy.linalg` |

---

### Eigenvalue Problems

| File | Method | Description |
|------|--------|-------------|
| [power.py](power.py) | Power Method | Finds the dominant eigenvalue and eigenvector |
| [inversepower.py](inversepower.py) | Inverse Power Method | Finds the smallest eigenvalue using matrix inverse |
| [inversepower2.py](inversepower2.py) | Inverse Power Method | Alternate inverse power implementation |

---

### Interpolation & Curve Fitting

| File | Method | Description |
|------|--------|-------------|
| [lagrangeinter.py](lagrangeinter.py) | Lagrange Interpolation | Builds and evaluates the Lagrange polynomial with plot |
| [lagrangeinter2.py](lagrangeinter2.py) | Lagrange Interpolation | Alternate Lagrange implementation |
| [least_square.py](least_square.py) | Least Squares Fit | Fits a quadratic `y = a + bx + cx²` to data |

---

### Numerical Integration

| File | Method | Description |
|------|--------|-------------|
| [Trapezoidal.py](Trapezoidal.py) | Trapezoidal Rule | Integrates `f(x)` over a defined interval |
| [trapezoidalfinite.py](trapezoidalfinite.py) | Trapezoidal Rule | Finite integral variant with plot |
| [simpson1/3.py](simpson1/3.py) | Simpson's 1/3 Rule | Composite Simpson's 1/3 integration |
| [simpson1/8.py](simpson1/8.py) | Simpson's 3/8 Rule | Composite Simpson's 3/8 integration |

---

### ODE Solvers (Initial Value Problems)

| File | Method | Description |
|------|--------|-------------|
| [Euler's.py](Euler's.py) | Euler's Method | Basic explicit method for 1st-order IVP |
| [modifiedEuler.py](modifiedEuler.py) | Modified Euler / Heun's | Predictor-corrector improvement over Euler's |
| [1stRK4.py](1stRK4.py) | Runge-Kutta 4 | 4th-order RK method for 1st-order ODE |

---