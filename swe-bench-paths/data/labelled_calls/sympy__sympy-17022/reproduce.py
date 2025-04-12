import os
os.system("pip install numpy")

from sympy import symbols, MatrixSymbol, Identity, lambdify
import numpy as np
import inspect

# Reproduce the error
n = symbols('n', integer=True)
A = MatrixSymbol("A", n, n)
a = np.array([[1, 2], [3, 4]])

# Create a lambdified function
f = lambdify(A, A + Identity(n))

# Print the result
print("Result of f(a):")
print(f(a))
print("\nExpected result:")
print(np.array([[2, 2], [3, 5]]))

# Inspect the source code of the function
print("\nSource code of f:")
print(inspect.getsource(f))

# Check the globals
print("\nValue of I in f.__globals__:")
print(f.__globals__['I'])
