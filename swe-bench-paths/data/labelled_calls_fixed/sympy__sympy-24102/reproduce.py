#!/usr/bin/env python3

# Test script to reproduce the error with Greek characters in parse_mathematica

from sympy.parsing.mathematica import mathematica, parse_mathematica

print("Testing with old 'mathematica' function:")
try:
    result = mathematica('λ')
    print(f"Success: {result}")
except Exception as e:
    print(f"Error: {e}")

print("\nTesting with new 'parse_mathematica' function:")
try:
    result = parse_mathematica('λ')
    print(f"Success: {result}")
except Exception as e:
    print(f"Error: {e}")
