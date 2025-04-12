from sympy import symbols, exp, I, trigsimp, sin, sinc

k = symbols('k')

# Test case 1: Should simplify to sin(k)
f1 = 1 / 2 * (-I*exp(I*k) + I*exp(-I*k))
print("Original expression 1:", f1)
result1 = trigsimp(f1)
print("After trigsimp:", result1)
print("Expected: sin(k)")
print()

# Test case 2: Should simplify to sinc(k)
f2 = 1 / 2 / k * (-I*exp(I*k) + I*exp(-I*k))
print("Original expression 2:", f2)
result2 = trigsimp(f2)
print("After trigsimp:", result2)
print("Expected: sinc(k)")
