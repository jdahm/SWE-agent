
import os
import tempfile
import shutil
import subprocess

# Create a temporary directory for our test
temp_dir = tempfile.mkdtemp()
try:
    # Create the example.py file
    with open(os.path.join(temp_dir, 'example.py'), 'w') as f:
        f.write("""
__all__ = []


def foo():
    "docstring"


def bar():
    "docstring"


def baz():
    "docstring"
""")

    # Create the index.rst file
    with open(os.path.join(temp_dir, 'index.rst'), 'w') as f:
        f.write("""
Test Module
==========

.. automodule:: example
   :members:
""")

    # Create a minimal conf.py file
    with open(os.path.join(temp_dir, 'conf.py'), 'w') as f:
        f.write("""
project = 'Test'
copyright = '2023, Test'
author = 'Test'

extensions = ['sphinx.ext.autodoc']
""")

    # Run sphinx-build to generate the documentation
    result = subprocess.run(
        ['sphinx-build', '-b', 'html', temp_dir, os.path.join(temp_dir, '_build')],
        capture_output=True,
        text=True
    )
    
    # Check if the build was successful
    if result.returncode != 0:
        print("Build failed:")
        print(result.stderr)
    else:
        print("Build successful")
        
        # Check the generated HTML to see if functions are documented
        with open(os.path.join(temp_dir, '_build', 'index.html'), 'r') as f:
            html_content = f.read()
            
        if 'foo' in html_content or 'bar' in html_content or 'baz' in html_content:
            print("ISSUE REPRODUCED: Functions are documented despite empty __all__")
        else:
            print("Functions are not documented, as expected")
            
finally:
    # Clean up the temporary directory
    shutil.rmtree(temp_dir)
