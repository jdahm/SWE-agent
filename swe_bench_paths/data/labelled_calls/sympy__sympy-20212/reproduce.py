#!/usr/bin/env python3
from sympy import S, zoo

# Test the current behavior
result = 0**-S.Infinity
print(f"0**-oo evaluates to: {result}")
print(f"Expected result according to documentation: {zoo}")
print(f"Are they equal? {result == zoo}")
