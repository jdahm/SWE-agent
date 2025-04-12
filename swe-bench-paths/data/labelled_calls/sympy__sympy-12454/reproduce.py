#!/usr/bin/env python
from sympy import zeros

# Create a 4x2 matrix of zeros
A = zeros(4, 2)
print("Matrix A:")
print(A)

# Try to access the is_upper property
try:
    print("A.is_upper =", A.is_upper)
    print("No error occurred!")
except Exception as e:
    print("Error occurred:")
    print(type(e).__name__ + ":", str(e))
