#!/usr/bin/env python3

from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import NumpyDocstring

# Create a config with napoleon_use_param set to True
config = Config(napoleon_use_param=True)

# Create a docstring with both Parameters and Other Parameters sections
docstring = """
Parameters
----------
x : int
    Description of x

Other Parameters
----------------
y : float
    Description of y
"""

# Parse the docstring
parsed = NumpyDocstring(docstring, config)

# Print the result
print(str(parsed))
