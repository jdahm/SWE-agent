from sympy.ntheory.residue_ntheory import nthroot_mod, is_nthpow_residue

def test_case(a, n, p):
    print(f"\nTesting nthroot_mod({a}, {n}, {p})")
    print(f"a % p = {a % p}")
    print(f"is_nthpow_residue({a}, {n}, {p}) = {is_nthpow_residue(a, n, p)}")
    print(f"Verification: Is 0^{n} ≡ {a} (mod {p})? {pow(0, n, p) == a % p}")
    
    try:
        result = nthroot_mod(a, n, p)
        print(f"nthroot_mod({a}, {n}, {p}) = {result}")
        
        all_roots = nthroot_mod(a, n, p, all_roots=True)
        print(f"nthroot_mod({a}, {n}, {p}, all_roots=True) = {all_roots}")
        
        # Verify all roots
        if all_roots:
            for root in all_roots:
                print(f"Verification: Is {root}^{n} ≡ {a} (mod {p})? {pow(root, n, p) == a % p}")
    except Exception as e:
        print(f"Error: {e}")

# Test the specific case from PR description
test_case(17*17, 5, 17)

# Test a case that fails
test_case(49, 3, 7)

# Test a few more cases
test_case(25, 2, 5)
test_case(121, 5, 11)
