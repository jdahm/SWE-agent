#!/usr/bin/env python3
"""
Script to reproduce the issue with duplicate Symbols sections in the index.
"""

import os
import tempfile
import shutil
from pathlib import Path

# Create a minimal Sphinx project
def create_test_project():
    project_dir = tempfile.mkdtemp()
    print(f"Created test project at: {project_dir}")
    
    # Create source directory
    source_dir = os.path.join(project_dir, 'source')
    os.makedirs(source_dir)
    
    # Create conf.py
    with open(os.path.join(source_dir, 'conf.py'), 'w') as f:
        f.write("""
project = 'Test Project'
copyright = '2023, Test'
author = 'Test'
extensions = []
templates_path = ['_templates']
exclude_patterns = []
html_theme = 'alabaster'
""")
    
    # Create index.rst with index entries
    with open(os.path.join(source_dir, 'index.rst'), 'w') as f:
        f.write("""
Test Project
===========

This is a test project to demonstrate the issue with duplicate Symbols sections.

.. index:: @test
.. index:: £test
.. index:: ←test
.. index:: atest
.. index:: btest
.. index:: ztest

Content
-------

Some content here.
""")
    
    return project_dir

def build_project(project_dir):
    source_dir = os.path.join(project_dir, 'source')
    build_dir = os.path.join(project_dir, 'build')
    os.makedirs(build_dir, exist_ok=True)
    
    # Build the project using Sphinx
    from sphinx.cmd.build import build_main
    args = ['-b', 'html', source_dir, build_dir]
    build_main(args)
    
    return build_dir

def check_genindex(build_dir):
    # Check the generated index.html file
    index_path = os.path.join(build_dir, 'genindex.html')
    with open(index_path, 'r') as f:
        content = f.read()
    
    # Count occurrences of "Symbols" in the index
    symbols_count = content.count('<h2 id="Symbols">Symbols</h2>')
    print(f"Found {symbols_count} 'Symbols' sections in the index")
    
    # Check if there are two links to Symbols in the index
    symbols_links = content.count('<a href="#Symbols">Symbols</a>')
    print(f"Found {symbols_links} links to 'Symbols' in the index")
    
    # Print the relevant part of the HTML for inspection
    import re
    symbols_sections = re.findall(r'<h2 id="Symbols">Symbols</h2>.*?<dt>.*?</dt>', content, re.DOTALL)
    print("\nSymbols sections content:")
    for i, section in enumerate(symbols_sections):
        print(f"\nSection {i+1}:")
        print(section)
    
    return symbols_count > 1

if __name__ == "__main__":
    project_dir = create_test_project()
    try:
        build_dir = build_project(project_dir)
        has_issue = check_genindex(build_dir)
        if has_issue:
            print("\nIssue confirmed: There are multiple 'Symbols' sections in the index.")
        else:
            print("\nNo issue found: There is only one 'Symbols' section in the index.")
    finally:
        # Uncomment to clean up the temporary directory
        # shutil.rmtree(project_dir)
        print(f"Test project directory: {project_dir}")
