import os

os.system("pip isntall numpy")
os.system("pip isntall cython")

from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np


# Create a matrix symbol
x = MatrixSymbol('x', 2, 1)

# Expression that doesn't depend on x
expr = 1.0

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='cython')

# Try to call the function
result = f(np.array([[1.0], [2.0]]))
print(f"Result: {result}")
