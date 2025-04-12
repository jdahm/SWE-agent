from sympy import symbols
from sympy.solvers.polysys import solve_poly_system

x, y = symbols('x y')

# First case - should raise NotImplementedError
try:
    result1 = solve_poly_system((x - 1,), x, y)
    print("First case result:", result1)
except Exception as e:
    print("First case exception:", type(e).__name__, str(e))

# Second case - currently returns [(1,)] but should raise NotImplementedError
try:
    result2 = solve_poly_system((y - 1,), x, y)
    print("Second case result:", result2)
except Exception as e:
    print("Second case exception:", type(e).__name__, str(e))
