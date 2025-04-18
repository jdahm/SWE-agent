from sympy import *
from sympy.physics.quantum import *

U = Operator('U')
V = Operator('V')
P = TensorProduct(2*U - V, U + V)
print("Original TensorProduct:")
print(P)
print("\nExpanded TensorProduct (with bug):")
print(P.expand(tensorproduct=True))

# Expected result should be:
# 2*UxU + 2*UxV - VxU - VxV
print("\nExpected result (manually calculated):")
print("2*UxU + 2*UxV - VxU - VxV")
