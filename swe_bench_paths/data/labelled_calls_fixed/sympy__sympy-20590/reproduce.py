#!/usr/bin/env python3

import sys
sys.path.insert(0, '/testbed')

import sympy

# Check if Symbol has __dict__ attribute
symbol = sympy.Symbol('s')
try:
    print("Symbol __dict__:", symbol.__dict__)
    print("Symbol has __dict__: True")
except AttributeError as e:
    print(f"Symbol has __dict__: False - {e}")

# Check if Symbol has __slots__ attribute
try:
    print("Symbol __slots__:", symbol.__slots__)
except AttributeError as e:
    print(f"Symbol has no __slots__ attribute: {e}")

# Check parent classes
print("\nSymbol parent classes:")
for cls in sympy.Symbol.__mro__:
    print(f"- {cls.__name__}")
    try:
        print(f"  __slots__: {cls.__slots__}")
    except AttributeError:
        print("  No __slots__ attribute")