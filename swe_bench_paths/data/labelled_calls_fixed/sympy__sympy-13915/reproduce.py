from sympy import symbols, limit

a, b = symbols('a,b')

# Create the expression from the PR description
r = (1/(a+b) + 1/(a-b))/(1/(a+b) - 1/(a-b))

# Print the original expression
print("Original expression:")
print(r)

# Try the substitution
print("\nAfter substitution b->a:")
print(r.subs(b, a))

# Try the limit
print("\nLimit as b->a:")
print(r.limit(b, a))
