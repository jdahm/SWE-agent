from sympy import Matrix

# Test matrix multiplication
A = Matrix([[1, 2], [3, 4]])
B = Matrix([[2, 3], [1, 2]])

print("Matrix @ Matrix:")
print(A@B)

print("\nScalar @ Matrix:")
print(2@B)

print("\nMatrix @ Scalar:")
print(B@2)
