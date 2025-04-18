from sympy import symbols
from sympy.solvers.diophantine import diophantine

m, n = symbols("m n", integer=True)

# Test case 1: syms=(m,n)
result1 = diophantine(n**4 + m**4 - 2**4 - 3**4, syms=(m,n), permute=True)
print("Test case 1 (syms=(m,n)):")
print(result1)
print(f"Number of solutions: {len(result1)}")

# Test case 2: syms=(n,m)
result2 = diophantine(n**4 + m**4 - 2**4 - 3**4, syms=(n,m), permute=True)
print("\nTest case 2 (syms=(n,m)):")
print(result2)
print(f"Number of solutions: {len(result2)}")
