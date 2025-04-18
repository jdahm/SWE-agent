import os
os.system("pip install antlr4-python3-runtime")

from sympy import symbols, Mul, Pow
from sympy.parsing.latex import parse_latex

# Define symbols
a, b, c = symbols('a b c')

# The problematic expression as described in the PR
problematic = ((a**3 + b)/c)/1/(c**2)
print("Problematic:", problematic)

# The expected expression
expected = ((a**3 + b)/c)/(1/(c**2))
print("Expected:", expected)

# Simplify both to see if they're equivalent
print("Problematic simplified:", problematic.simplify())
print("Expected simplified:", expected.simplify())
print("Are they equivalent?", problematic.simplify() == expected.simplify())
