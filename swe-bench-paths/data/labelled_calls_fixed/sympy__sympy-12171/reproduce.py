from sympy import symbols, Function, Derivative, mathematica_code

# Test case for Derivative
t = symbols('t')
f = Function('f')
derivative_expr = Derivative(f(t), t)
print("Original derivative expression:", derivative_expr)
print("Mathematica code:", mathematica_code(derivative_expr))
print("Expected Mathematica code: D[f[t], t]")
print()

# Test case for Float with exponent
float_expr = 1.0e-4
print("Original float expression:", float_expr)
print("Mathematica code:", mathematica_code(float_expr))
print("Expected Mathematica code: 1.0*^-4")
