#!/usr/bin/env python3
"""
Script to reproduce the issue with man page generation.
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path

# Add the testbed directory to the Python path
sys.path.insert(0, os.path.abspath('/testbed'))

from sphinx.application import Sphinx
from sphinx.util.osutil import ensuredir

# Create a temporary directory for our test
temp_dir = tempfile.mkdtemp()
try:
    # Create source directory
    src_dir = os.path.join(temp_dir, 'source')
    ensuredir(src_dir)
    
    # Create build directory
    build_dir = os.path.join(temp_dir, 'build')
    ensuredir(build_dir)
    
    # Create a simple RST file
    with open(os.path.join(src_dir, 'index.rst'), 'w') as f:
        f.write("""
Test Document
============

This is a test document.

Section 1
---------

Some content in section 1.

Section 2
---------

Some content in section 2.
""")
    
    # Create a conf.py file with man_pages configuration
    with open(os.path.join(src_dir, 'conf.py'), 'w') as f:
        f.write("""
project = 'Test Project'
copyright = '2023, Test Author'
author = 'Test Author'
version = '1.0'
release = '1.0'

extensions = []

# Man page configuration
man_pages = [
    ('index', 'testdoc', 'Test Document', ['Test Author'], 1),
    ('index', 'testlib', 'Test Library', ['Test Author'], 3),
]
""")
    
    # Build the documentation with the man builder
    app = Sphinx(
        srcdir=src_dir,
        confdir=src_dir,
        outdir=os.path.join(build_dir, 'man'),
        doctreedir=os.path.join(build_dir, 'doctrees'),
        buildername='man',
    )
    app.build()
    
    # Print the structure of the build directory
    print("\nBuild directory structure:")
    for root, dirs, files in os.walk(os.path.join(build_dir, 'man')):
        level = root.replace(build_dir, '').count(os.sep)
        indent = ' ' * 4 * level
        print(f"{indent}{os.path.basename(root)}/")
        sub_indent = ' ' * 4 * (level + 1)
        for file in files:
            print(f"{sub_indent}{file}")
    
    # Check if the man pages are in the correct section directories
    man1_dir = os.path.join(build_dir, 'man', 'man1')
    man3_dir = os.path.join(build_dir, 'man', 'man3')
    
    print("\nCurrent structure:")
    print(f"man1 directory exists: {os.path.exists(man1_dir)}")
    print(f"man3 directory exists: {os.path.exists(man3_dir)}")
    print(f"testdoc.1 in root: {os.path.exists(os.path.join(build_dir, 'man', 'testdoc.1'))}")
    print(f"testlib.3 in root: {os.path.exists(os.path.join(build_dir, 'man', 'testlib.3'))}")
    
    print("\nDesired structure:")
    print(f"testdoc.1 should be in: {os.path.join('man', 'man1', 'testdoc.1')}")
    print(f"testlib.3 should be in: {os.path.join('man', 'man3', 'testlib.3')}")
    
finally:
    # Clean up
    shutil.rmtree(temp_dir)
