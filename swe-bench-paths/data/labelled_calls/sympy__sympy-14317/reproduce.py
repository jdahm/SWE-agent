from sympy import symbols, Poly, latex, pretty

# Define symbols
a, b, c, x = symbols('a b c x')

# Create polynomial
p = Poly([a, 1, b, 2, c, 3], x)

# Print representations
print("String representation:")
print(p)
print("\nPretty representation:")
print(pretty(p))
print("\nLaTeX representation:")
print(latex(p))
