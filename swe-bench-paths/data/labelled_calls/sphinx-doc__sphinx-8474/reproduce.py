#!/usr/bin/env python3
import os
import tempfile
import shutil
import sys
import warnings
from pathlib import Path

from sphinx.cmd.build import build_main
from sphinx.util.console import color_terminal

# Capture warnings
import io
from contextlib import redirect_stderr

# Ignore the meta node warning
warnings.filterwarnings("ignore", message="node class 'meta' is already registered")

# Create a temporary directory for our test
temp_dir = tempfile.mkdtemp()
try:
    # Create a minimal Sphinx project
    os.makedirs(os.path.join(temp_dir, 'source'))
    
    # Create conf.py
    with open(os.path.join(temp_dir, 'source', 'conf.py'), 'w') as f:
        f.write("""
import sys
import os
sys.path.insert(0, os.path.abspath('/testbed'))

project = 'Test Project'
copyright = '2023, Test'
author = 'Test'

extensions = []
templates_path = ['_templates']
exclude_patterns = []
html_theme = 'alabaster'
numfig = True
""")
    
    # Create index.rst with a table without a caption
    with open(os.path.join(temp_dir, 'source', 'index.rst'), 'w') as f:
        f.write("""
Test Project
===========

.. _table-label:

+-------+-------+
| Col 1 | Col 2 |
+=======+=======+
| A     | B     |
+-------+-------+

See :numref:`table-label`
""")
    
    # Create a build directory
    os.makedirs(os.path.join(temp_dir, 'build'))
    
    # Run Sphinx build
    sys.path.insert(0, '/testbed')
    
    f = io.StringIO()
    with redirect_stderr(f):
        args = ['-b', 'singlehtml', os.path.join(temp_dir, 'source'), os.path.join(temp_dir, 'build')]
        result = build_main(args)
    
    stderr_output = f.getvalue()
    print("Build output:")
    print(stderr_output)
    
    # Check if the warning is present
    if "WARNING: no number is assigned for table" in stderr_output:
        print("\nFound the issue: WARNING: no number is assigned for table")
    
finally:
    # Clean up
    shutil.rmtree(temp_dir)
