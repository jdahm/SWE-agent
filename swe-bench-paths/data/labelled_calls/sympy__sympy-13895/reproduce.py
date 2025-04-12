from sympy import *
import sys

def test_issue():
    x = Symbol('x')
    e = (-x/4 - S(1)/12)**x - 1
    print("Original expression:")
    print(e)
    
    f = simplify(e)
    print("\nSimplified expression:")
    print(f)
    
    a = S(9)/5
    
    print("\nSubstituting x = 9/5 in original expression:")
    print(simplify(e.subs(x, a)))
    
    print("\nSubstituting x = 9/5 in simplified expression:")
    print(simplify(f.subs(x, a)))
    
    print("\nNumerical evaluation of original expression at x = 9/5:")
    print(N(e.subs(x, a)))
    
    print("\nNumerical evaluation of simplified expression at x = 9/5:")
    print(N(f.subs(x, a)))

if __name__ == "__main__":
    test_issue()
