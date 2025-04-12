from sympy import symbols, MatrixSymbol, latex

i, j, k = symbols("i j k")
M = MatrixSymbol("M", k, k)
N = MatrixSymbol("N", k, k)
print("LaTeX output for (M*N)[i, j]:")
print(latex((M*N)[i, j]))
