from sympy import Integral, Derivative
from sympy import MatrixSymbol
from sympy.abc import x
A = MatrixSymbol('A', 2, 2)
i = Integral(A, x)
print("Integral kind:", i.kind)
d = Derivative(A, x)
print("Derivative kind:", d.kind)
