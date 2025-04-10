#!/usr/bin/env python
from sympy import symbols, cos, sin, sqrt, trigsimp
from sympy.core.symbol import Symbol

# Define a complex symbol
x = symbols('x', complex=True)

# The expression mentioned in the PR description
expr = cos(x) + sqrt(sin(x)**2)

# Print the original expression
print("Original expression:", expr)

# Apply trigsimp
simplified = trigsimp(expr)
print("After trigsimp:", simplified)

# This should be cos(x) + |sin(x)| for complex x, not cos(x) + sin(x)
print("Is simplified equal to cos(x) + sin(x)?", simplified == cos(x) + sin(x))

# For comparison, let's try with a real symbol
y = symbols('y', real=True)
expr_real = cos(y) + sqrt(sin(y)**2)
simplified_real = trigsimp(expr_real)
print("\nWith real symbol y:")
print("Original expression:", expr_real)
print("After trigsimp:", simplified_real)
print("Is simplified equal to cos(y) + sin(y)?", simplified_real == cos(y) + sin(y))
