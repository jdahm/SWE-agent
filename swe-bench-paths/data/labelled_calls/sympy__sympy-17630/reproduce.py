from sympy import MatrixSymbol, ZeroMatrix, BlockMatrix, Matrix, block_collapse
from sympy.core.numbers import Zero

# Create a simple test case
a = MatrixSymbol("a", 2, 2)
z = ZeroMatrix(2, 2)
b = BlockMatrix([[a, z], [z, z]])

# Create a matrix with Zero objects instead of ZeroMatrix
zero_obj = Zero()
manual_matrix = Matrix([[a**2, zero_obj], [zero_obj, zero_obj]])

# Print information about the objects
print("ZeroMatrix object:", z)
print("ZeroMatrix type:", type(z))
print("ZeroMatrix shape:", z.shape)
print("ZeroMatrix has 'cols' attribute:", hasattr(z, 'cols'))
if hasattr(z, 'cols'):
    print("ZeroMatrix cols:", z.cols)

print("\nZero object:", zero_obj)
print("Zero type:", type(zero_obj))
print("Zero has 'cols' attribute:", hasattr(zero_obj, 'cols'))

# Test the colblocksizes method with a matrix containing Zero objects
print("\nTesting colblocksizes with Zero objects:")
try:
    # Create a BlockMatrix with Zero objects
    test_matrix = BlockMatrix([[a, zero_obj], [zero_obj, zero_obj]])
    print("Colblocksizes:", test_matrix.colblocksizes)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

# Test the colblocksizes method with a matrix containing ZeroMatrix objects
print("\nTesting colblocksizes with ZeroMatrix objects:")
try:
    print("Colblocksizes:", b.colblocksizes)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
