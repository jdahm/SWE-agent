from sympy import symbols, Sum, oo, pprint

x = symbols('x')
expr = Sum(x, (x, 1, oo)) + 3

print("Current output:")
pprint(expr)
