#!/usr/bin/env python
from sympy import var, exp, log, latex, pprint, init_printing

# Initialize pretty printing
init_printing()

# Test case 1: exp(-x)*log(x) with positive x
print("Test case 1: exp(-x)*log(x) with positive x")
var('x', positive=True)
expr1 = exp(-x)*log(x)
print("LaTeX output:")
print(latex(expr1))
print("\nPretty print output:")
pprint(expr1)
print("\n")

# Test case 2: 1/(x + y)/2
print("Test case 2: 1/(x + y)/2")
var('x y')
expr2 = 1/(x + y)/2
print("LaTeX output:")
print(latex(expr2))
print("\nPretty print output:")
pprint(expr2)
