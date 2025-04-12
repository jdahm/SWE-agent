#!/usr/bin/env python
from sympy import IndexedBase, Symbol, printing
from sympy.printing.mathml import MathMLContentPrinter

# Create symbols
a = Symbol('a')
b = Symbol('b')

# Create an indexed object
indexed_obj = IndexedBase(a)[b]

print("Indexed object:", indexed_obj)

# Let's manually try to iterate over the Indexed object
try:
    print("Trying to iterate over Indexed object:")
    for arg in indexed_obj:
        print(arg)
except Exception as e:
    print("Error:", type(e).__name__, "-", str(e))

# Let's check if there's a _print_Indexed method in the MathML printer
printer = MathMLContentPrinter()
has_method = hasattr(printer, '_print_Indexed')
print(f"MathML printer has _print_Indexed method: {has_method}")

# Let's check if there's a _print_IndexedBase method in the MathML printer
has_method = hasattr(printer, '_print_IndexedBase')
print(f"MathML printer has _print_IndexedBase method: {has_method}")

# Let's check what happens when we try to print the IndexedBase
try:
    base = IndexedBase(a)
    mathml_output = printing.mathml(base)
    print("MathML output for IndexedBase:", mathml_output)
except Exception as e:
    print("Error printing IndexedBase:", type(e).__name__, "-", str(e))
