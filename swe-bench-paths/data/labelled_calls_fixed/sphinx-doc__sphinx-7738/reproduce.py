#!/usr/bin/env python3
from sphinx.ext.napoleon.docstring import GoogleDocstring, NumpyDocstring
from sphinx.ext.napoleon import Config

# Test with a simple docstring containing an attribute with a trailing underscore
docstring = """
Attributes
----------
hello_: int
    hi
"""

# Parse with NumpyDocstring
config = Config(napoleon_use_ivar=False)
parsed = NumpyDocstring(docstring, config).lines()

print("Parsed docstring:")
for line in parsed:
    print(f"  {line}")

# Check if the issue is present
for line in parsed:
    if "hello\\_" in line:
        print("\nIssue found: 'hello\\_' in the output")
        break
else:
    print("\nIssue not found: 'hello\\_' not in the output")
