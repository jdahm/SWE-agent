from sympy import symbols, Max
from sympy.printing import mathematica_code

x = symbols('x')
result = mathematica_code(Max(x, 2))
print(f"Result: {result}")
print(f"Expected: 'Max[x,2]'")
