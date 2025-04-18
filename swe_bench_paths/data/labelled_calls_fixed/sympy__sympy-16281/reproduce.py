from sympy import symbols, Product, oo, pprint

n = symbols('n')

# Test cases from PR description
print("Test case 1:")
pprint(Product(1, (n, 1, oo)))
print("\nTest case 2:")
pprint(Product(1/n, (n, 1, oo)))
print("\nTest case 3:")
pprint(Product(1/n**2, (n, 1, oo)))
print("\nTest case 4:")
pprint(Product(1, (n, 1, oo)), use_unicode=False)
print("\nTest case 5:")
pprint(Product(1/n, (n, 1, oo)), use_unicode=False)
print("\nTest case 6:")
pprint(Product(1/n**2, (n, 1, oo)), use_unicode=False)
