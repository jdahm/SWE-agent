from sympy.integrals.intpoly import decompose
from sympy.abc import x, y

# Test with separate=True
expr = 9 * x ** 2 + y + 4 * x + x ** 3 + y ** 2 * x + 3
result1 = decompose(expr, True)
print("Result with separate=True:")
print(result1)

# Test with separate=False
result2 = decompose(expr, False)
print("\nResult with separate=False:")
print(result2)

# Show that the order of values can change
print("\nConverting dict values to list multiple times:")
for i in range(3):
    print(f"Run {i+1}: {list(result2.values())}")
