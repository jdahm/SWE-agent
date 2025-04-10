from sympy import symbols, exp, Eq, Function
from sympy.geometry.util import idiff

x, y = symbols('x y')
f = Function('f')

print("Test 1: Using Eq object")
try:
    result = idiff(Eq(y*exp(y), x*exp(x)), y, x)
    print("Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, e)

print("\nTest 2: Using function expression f(x)")
try:
    result = idiff(f(x)*exp(f(x)) - x*exp(x), f(x), x)
    print("Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, e)

print("\nTest 3: Working case for comparison")
try:
    result = idiff(y*exp(y) - x*exp(x), y, x)
    print("Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, e)
