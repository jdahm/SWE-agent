import sympy

def test_blockdiag_matrix_conversion():
    print("Testing BlockDiagMatrix with one element...")
    M = sympy.Matrix([[1, 2], [3, 4]])
    D = sympy.BlockDiagMatrix(M)
    print("BlockDiagMatrix created successfully:")
    print(D)
    
    try:
        B = sympy.Matrix(D)
        print("Conversion to Matrix successful:")
        print(B)
    except Exception as e:
        print("Error during conversion to Matrix:")
        print(type(e).__name__, ":", e)
    
    print("\nTesting BlockDiagMatrix with two elements...")
    D2 = sympy.BlockDiagMatrix(M, M)
    print("BlockDiagMatrix with two elements created successfully:")
    print(D2)
    
    try:
        B2 = sympy.Matrix(D2)
        print("Conversion to Matrix successful:")
        print(B2)
    except Exception as e:
        print("Error during conversion to Matrix:")
        print(type(e).__name__, ":", e)

if __name__ == "__main__":
    test_blockdiag_matrix_conversion()
