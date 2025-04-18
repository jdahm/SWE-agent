import sympy as sy

# Test case 1: Empty matrices with different column counts
M1 = sy.Matrix.zeros(0, 0)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 2)
M4 = sy.Matrix.zeros(0, 3)
result1 = sy.Matrix.hstack(M1, M2, M3, M4)
print("Test case 1 (empty matrices with different column counts):")
print(f"Shape: {result1.shape}")
print(f"Expected in sympy 1.0: (0, 6)")

# Test case 2: Non-empty matrices with different column counts
M1 = sy.Matrix.zeros(1, 0)
M2 = sy.Matrix.zeros(1, 1)
M3 = sy.Matrix.zeros(1, 2)
M4 = sy.Matrix.zeros(1, 3)
result2 = sy.Matrix.hstack(M1, M2, M3, M4)
print("\nTest case 2 (non-empty matrices with different column counts):")
print(f"Shape: {result2.shape}")
print(f"Expected: (1, 6)")

# Test case 3: Empty matrices with vstack
M1 = sy.Matrix.zeros(0, 1)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 1)
result3 = sy.Matrix.vstack(M1, M2, M3)
print("\nTest case 3 (empty matrices with vstack):")
print(f"Shape: {result3.shape}")
