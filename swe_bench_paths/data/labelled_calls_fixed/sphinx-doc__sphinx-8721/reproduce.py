import json
import sys
from trace_calls import CallPathFinder
finder = CallPathFinder(target_end='collect_pages', white_list='sphinx-doc')
sys.settrace(finder.trace_function)
err = None
try:
    #!/usr/bin/env python3
    """
Script to reproduce the issue where viewcode creates pages for epub
even if viewcode_enable_epub=False on `make html epub`
"""
    
    import os
    import shutil
    import tempfile
    import subprocess
    from pathlib import Path
    
    # Create a temporary directory for our test project
    temp_dir = tempfile.mkdtemp()
    print(f"Created temporary directory: {temp_dir}")
    
    try:
        # Create a minimal Sphinx project
        os.makedirs(os.path.join(temp_dir, "source"))
        
        # Create a simple Python module to document
        os.makedirs(os.path.join(temp_dir, "source", "mymodule"))
        with open(os.path.join(temp_dir, "source", "mymodule", "__init__.py"), "w") as f:
            f.write("""
\"\"\"
My test module.
\"\"\"

def test_function():
    \"\"\"A test function.\"\"\"
    return "Hello, world!"

class TestClass:
    \"\"\"A test class.\"\"\"
    
    def method(self):
        \"\"\"A test method.\"\"\"
        return "Hello from method!"
""")
        
        # Create conf.py
        with open(os.path.join(temp_dir, "source", "conf.py"), "w") as f:
            f.write("""
import sys
import os

# Add the module directory to the path so that autodoc can find it
sys.path.insert(0, os.path.abspath('.'))

extensions = ['sphinx.ext.autodoc', 'sphinx.ext.viewcode']

# General configuration
project = 'Test Project'
copyright = '2023, Test'
author = 'Test'

# The full version, including alpha/beta/rc tags
release = '1.0'
version = '1.0'

# viewcode configuration
viewcode_enable_epub = False
""")
        
        # Create index.rst
        with open(os.path.join(temp_dir, "source", "index.rst"), "w") as f:
            f.write("""
Welcome to Test Project's documentation!
========================================

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   module

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
""")
        
        # Create a Python module to document
        with open(os.path.join(temp_dir, "source", "module.rst"), "w") as f:
            f.write("""
Test Module
==========

.. automodule:: mymodule
   :members:
""")
        
        # Instead of using a Makefile, directly call sphinx-build
        os.chdir(temp_dir)
        
        # Build HTML
        print("Building HTML documentation...")
        subprocess.run(["sphinx-build", "-M", "html", "source", "build"], check=True)
        
        # Build EPUB
        print("Building EPUB documentation...")
        subprocess.run(["sphinx-build", "-M", "epub", "source", "build"], check=True)
        
        # Check if _modules directory exists in the epub build
        epub_modules_dir = Path(temp_dir) / "build" / "epub" / "_modules"
        html_modules_dir = Path(temp_dir) / "build" / "html" / "_modules"
        
        print(f"HTML _modules directory exists: {html_modules_dir.exists()}")
        print(f"EPUB _modules directory exists: {epub_modules_dir.exists()}")
        
        if epub_modules_dir.exists():
            print("BUG CONFIRMED: _modules directory exists in EPUB build even though viewcode_enable_epub=False")
            # List files in the epub _modules directory
            print("Files in EPUB _modules directory:")
            for file in epub_modules_dir.glob("**/*"):
                if file.is_file():
                    print(f"  {file.relative_to(epub_modules_dir)}")
        else:
            print("No bug: _modules directory does not exist in EPUB build when viewcode_enable_epub=False")
    
    finally:
        # Clean up
        shutil.rmtree(temp_dir)
        print(f"Cleaned up temporary directory: {temp_dir}")
except Exception as ex:
    err = ex
    print(ex)
sys.settrace(None)
results = {'paths': finder.paths, 'indirect_fns': finder.saved_indirect_calls, 'error': str(err)}
results['fn'] = 'collect_pages'
f = open('results.jsonl', 'a')
f.write(json.dumps(results) + '\n')
f.close()