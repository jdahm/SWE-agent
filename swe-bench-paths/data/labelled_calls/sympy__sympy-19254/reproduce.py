#!/usr/bin/env python
"""
Test script to compare the original Mignotte bound with the new Knuth-Cohen bound.
"""

from sympy.polys.domains import ZZ
from sympy.polys.densebasic import dup_from_raw_dict
from sympy.polys.factortools import dup_zz_mignotte_bound, dmp_zz_mignotte_bound
from math import sqrt

# Original Mignotte bound implementation for comparison
def original_mignotte_bound(f, K):
    """Original Mignotte bound for univariate polynomials in `K[x]`. """
    from sympy.polys.densearith import dup_max_norm
    from sympy.polys.densebasic import dup_LC, dup_degree
    
    a = dup_max_norm(f, K)
    b = abs(dup_LC(f, K))
    n = dup_degree(f)

    return K.sqrt(K(n + 1))*2**n*a*b

def original_dmp_mignotte_bound(f, u, K):
    """Original Mignotte bound for multivariate polynomials in `K[X]`. """
    from sympy.polys.densearith import dmp_max_norm
    from sympy.polys.densebasic import dmp_ground_LC, dmp_degree_list
    
    a = dmp_max_norm(f, u, K)
    b = abs(dmp_ground_LC(f, u, K))
    n = sum(dmp_degree_list(f, u))

    return K.sqrt(K(n + 1))*2**n*a*b

def test_univariate_polynomials():
    """Test the bounds on various univariate polynomials."""
    print("Testing univariate polynomials:")
    print("=" * 50)
    
    # Test case 1: Simple quadratic polynomial
    f1 = [ZZ(1), ZZ(0), ZZ(-1)]  # x^2 - 1
    print(f"Polynomial: x^2 - 1")
    orig_bound = original_mignotte_bound(f1, ZZ)
    new_bound = dup_zz_mignotte_bound(f1, ZZ)
    print(f"Original Mignotte bound: {orig_bound}")
    print(f"New Knuth-Cohen bound: {new_bound}")
    print(f"Improvement ratio: {orig_bound / new_bound:.2f}x")
    print()
    
    # Test case 2: Higher degree polynomial with larger coefficients
    f2 = [ZZ(5), ZZ(-3), ZZ(0), ZZ(7), ZZ(-2)]  # 5x^4 - 3x^3 + 7x - 2
    print(f"Polynomial: 5x^4 - 3x^3 + 7x - 2")
    orig_bound = original_mignotte_bound(f2, ZZ)
    new_bound = dup_zz_mignotte_bound(f2, ZZ)
    print(f"Original Mignotte bound: {orig_bound}")
    print(f"New Knuth-Cohen bound: {new_bound}")
    print(f"Improvement ratio: {orig_bound / new_bound:.2f}x")
    print()
    
    # Test case 3: Sparse polynomial
    f3 = [ZZ(10), ZZ(0), ZZ(0), ZZ(0), ZZ(0), ZZ(0), ZZ(0), ZZ(0), ZZ(0), ZZ(0), ZZ(3)]  # 10x^10 + 3
    print(f"Polynomial: 10x^10 + 3")
    orig_bound = original_mignotte_bound(f3, ZZ)
    new_bound = dup_zz_mignotte_bound(f3, ZZ)
    print(f"Original Mignotte bound: {orig_bound}")
    print(f"New Knuth-Cohen bound: {new_bound}")
    print(f"Improvement ratio: {orig_bound / new_bound:.2f}x")
    print()
    
    # Test case 4: Dense polynomial with all terms
    f4 = [ZZ(1), ZZ(2), ZZ(3), ZZ(4), ZZ(5)]  # x^4 + 2x^3 + 3x^2 + 4x + 5
    print(f"Polynomial: x^4 + 2x^3 + 3x^2 + 4x + 5")
    orig_bound = original_mignotte_bound(f4, ZZ)
    new_bound = dup_zz_mignotte_bound(f4, ZZ)
    print(f"Original Mignotte bound: {orig_bound}")
    print(f"New Knuth-Cohen bound: {new_bound}")
    print(f"Improvement ratio: {orig_bound / new_bound:.2f}x")
    print()

def test_multivariate_polynomials():
    """Test the bounds on various multivariate polynomials."""
    print("Testing multivariate polynomials:")
    print("=" * 50)
    
    # Test case 1: Simple bivariate polynomial
    # f(x,y) = x^2*y + x*y^2 + 1
    f1 = [[ZZ(1), ZZ(1)], [ZZ(1)], [ZZ(0), ZZ(0), ZZ(1)]]
    print(f"Polynomial: x^2*y + x*y^2 + 1")
    orig_bound = original_dmp_mignotte_bound(f1, 1, ZZ)
    new_bound = dmp_zz_mignotte_bound(f1, 1, ZZ)
    print(f"Original Mignotte bound: {orig_bound}")
    print(f"New Knuth-Cohen bound: {new_bound}")
    print(f"Improvement ratio: {orig_bound / new_bound:.2f}x")
    print()
    
    # Test case 2: More complex bivariate polynomial
    # f(x,y) = 3x^2*y^2 + 2x*y - 5
    f2 = [[ZZ(3), ZZ(0)], [ZZ(0), ZZ(2)], [ZZ(-5)]]
    print(f"Polynomial: 3x^2*y^2 + 2x*y - 5")
    orig_bound = original_dmp_mignotte_bound(f2, 1, ZZ)
    new_bound = dmp_zz_mignotte_bound(f2, 1, ZZ)
    print(f"Original Mignotte bound: {orig_bound}")
    print(f"New Knuth-Cohen bound: {new_bound}")
    print(f"Improvement ratio: {orig_bound / new_bound:.2f}x")
    print()

if __name__ == "__main__":
    print("Comparing Mignotte bound with Knuth-Cohen bound")
    print("=" * 50)
    test_univariate_polynomials()
    test_multivariate_polynomials()
