from sympy import *
from sympy.core.cache import clear_cache

# Test case 1: Without real=True (should work)
clear_cache()
x, y, z = symbols('x y z')
expr = exp(sinh(Piecewise((x, y > x), (y, True)) / z))
print("Test 1 (without real=True):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 2: With real=True (should fail)
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(sinh(Piecewise((x, y > x), (y, True)) / z))
print("\nTest 2 (with real=True):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 3: With real=True but without clearing cache (should work)
print("\nTest 3 (with real=True, without clearing cache):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 4: With cosh instead of sinh
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(cosh(Piecewise((x, y > x), (y, True)) / z))
print("\nTest 4 (with cosh):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 5: With tanh instead of sinh
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(tanh(Piecewise((x, y > x), (y, True)) / z))
print("\nTest 5 (with tanh):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 6: Without division by z
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(sinh(Piecewise((x, y > x), (y, True))))
print("\nTest 6 (without division by z):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 7: Without exp
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = sinh(Piecewise((x, y > x), (y, True)) / z)
print("\nTest 7 (without exp):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 8: With sin instead of sinh
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(sin(Piecewise((x, y > x), (y, True)) / z))
print("\nTest 8 (with sin):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Test case 9: With log instead of sinh
clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(log(Piecewise((x, y > x), (y, True)) / z))
print("\nTest 9 (with log):")
try:
    result = expr.subs({1: 1.0})
    print("Success! Result:", result)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))
