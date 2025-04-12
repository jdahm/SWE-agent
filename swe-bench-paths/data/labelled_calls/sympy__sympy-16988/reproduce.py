from sympy import symbols, S
from sympy.sets import Intersection, FiniteSet

x = symbols('x')

# Test case 1: Intersection with duplicates
result1 = Intersection(FiniteSet(1), FiniteSet(1), FiniteSet(x))
print("Test case 1: Intersection({1}, {1}, {x})")
print(f"Result: {result1}")
print()

# Test case 2: Intersection without duplicates
result2 = Intersection(FiniteSet(1), FiniteSet(x))
print("Test case 2: Intersection({1}, {x})")
print(f"Result: {result2}")
print()

# Expected result according to PR description
print("Expected result for Test case 1 should be:")
print("Piecewise(({1}, Eq(x, 1)), (S.EmptySet, True))")
print("or remain unevaluated")
