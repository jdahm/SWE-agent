import numpy as np
from astropy.nddata import NDDataRef

# Create test data
array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])

# Create NDDataRef objects
nref_nomask = NDDataRef(array)
nref_mask = NDDataRef(array, mask=mask)

print("Testing mask propagation in NDDataRef arithmetic operations:")

# Test 5: multiply mask by no mask (mask * no mask)
print("\nTest 5: multiply mask by no mask (mask * no mask)")
try:
    result = nref_mask.multiply(nref_nomask, handle_mask=np.bitwise_or)
    print(f"Result mask: {result.mask}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
