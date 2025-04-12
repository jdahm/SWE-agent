import sympy
from sympy import Array, Matrix

print(f"SymPy version: {sympy.__version__}")

print("\nTrying to create an empty Array:")
try:
    a = Array([])
    print(f"Success! Created empty Array: {a}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("\nTrying to create an empty Matrix:")
try:
    m = Matrix([])
    print(f"Success! Created empty Matrix: {m}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
