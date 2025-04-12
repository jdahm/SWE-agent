import sympy as sm

# Create a 6x6 identity matrix
M = sm.eye(6)
print("Original matrix M:")
print(M)

# Create a 6x2 matrix filled with 2s
V = 2 * sm.ones(6, 2)
print("\nMatrix V to insert:")
print(V)

# Insert V at column 3 of M
result = M.col_insert(3, V)
print("\nResult of M.col_insert(3, V):")
print(result)

# Expected result would be the identity matrix with two columns of 2s inserted at position 3
# The issue is that the columns after the insertion are not correctly positioned
