from sympy import symbols, MatrixSymbol, trace, latex

n = symbols('n')
A = MatrixSymbol("A", n, n)
expr = trace(A**2)

print("LaTeX representation of trace(A**2):")
print(latex(expr))
print("\nExpected output should be something like:")
print("\\mathrm{tr}\\left(A^{2}\\right)")
