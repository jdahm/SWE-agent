import sympy as sy

# Test case from PR description
curlyx = sy.symbols("{x}")
v = sy.MatrixSymbol("v", 2, 1)
curlyv = sy.MatrixSymbol("{v}", 2, 1)

print("Testing lambdify with curly braces in symbol name:")
curlyScalarId = sy.lambdify(curlyx, curlyx)
print(f"curlyScalarId({curlyx}) = {curlyScalarId(1)}")

print("\nTesting lambdify with MatrixSymbol:")
vectorId = sy.lambdify(v, v, modules="sympy")
print(f"vectorId({v}) = {vectorId(sy.Matrix([[1], [2]]))}")

print("\nTesting lambdify with curly braces in MatrixSymbol name:")
try:
    curlyVectorId = sy.lambdify(curlyv, curlyv, modules="sympy")
    print(f"curlyVectorId({curlyv}) = {curlyVectorId(sy.Matrix([[1], [2]]))}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

print("\nTesting lambdify with curly braces in MatrixSymbol name and dummify=True:")
try:
    curlyVectorIdDummified = sy.lambdify(curlyv, curlyv, dummify=True, modules="sympy")
    print(f"curlyVectorIdDummified({curlyv}) = {curlyVectorIdDummified(sy.Matrix([[1], [2]]))}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
