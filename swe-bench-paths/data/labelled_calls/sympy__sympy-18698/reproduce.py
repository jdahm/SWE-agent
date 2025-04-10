from sympy import symbols, sqf_list, sqf
from sympy.polys import Poly

x = symbols('x')

# Example 1 from PR description
f1 = (x**2 + 1) * (x - 1)**2 * (x - 2)**3 * (x - 3)**3
result1 = sqf_list(f1)
print("Example 1 (current behavior):")
print(f"sqf_list({f1})")
print(f"Result: {result1}")
print()

# Example 2 from PR description
f2 = x**5 - 2*x**4 - 2*x**3 + 4*x**2 + x - 2
result2 = sqf_list(f2)
print("Example 2 (correct behavior):")
print(f"sqf_list({f2})")
print(f"Result: {result2}")
print()

# Let's also check the sqf function for both examples
sqf_result1 = sqf(f1)
print("sqf result for Example 1:")
print(f"sqf({f1})")
print(f"Result: {sqf_result1}")
print()

sqf_result2 = sqf(f2)
print("sqf result for Example 2:")
print(f"sqf({f2})")
print(f"Result: {sqf_result2}")
