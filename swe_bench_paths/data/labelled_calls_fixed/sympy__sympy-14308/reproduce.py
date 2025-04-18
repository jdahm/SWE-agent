from sympy.vector import *
from sympy import symbols
from sympy.physics.vector.printing import vpprint

e = CoordSysCartesian('e')
x, y, t = symbols('x y t')

# Reproduce the error from the PR description
expr = (x/y)**t*e.j

print("Pretty printing of (x/y)**t*e.j:")
vpprint(expr)

# Let's also try a simpler expression to see how it's handled
print("\nPretty printing of x**t*e.j:")
vpprint(x**t*e.j)

print("\nPretty printing of (x/y)*e.j:")
vpprint((x/y)*e.j)
