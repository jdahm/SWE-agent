import sympy

# Test case 1: evaluate=False
expr1 = sympy.sympify('4*ceiling(x/4 - 3/4)', evaluate=False)
simplified1 = expr1.simplify()
print("Test case 1 (evaluate=False):")
print("Original:", expr1)
print("Simplified:", simplified1)
print()

# Test case 2: evaluate=True
expr2 = sympy.sympify('4*ceiling(x/4 - 3/4)', evaluate=True)
simplified2 = expr2.simplify()
print("Test case 2 (evaluate=True):")
print("Original:", expr2)
print("Simplified:", simplified2)
print()

# Check if they are equal
print("Are the simplified expressions equal?", simplified1 == simplified2)
