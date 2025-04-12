import json
import sys
from trace_calls import CallPathFinder
finder = CallPathFinder(target_end='FunctionDocumenter.format_signature', white_list='sphinx-doc')
sys.settrace(finder.trace_function)
err = None
try:
    import os
    import tempfile
    import shutil
    import subprocess
    
    # Create a temporary directory for our test
    temp_dir = tempfile.mkdtemp()
    print(f"Created temporary directory: {temp_dir}")
    
    try:
        # Create the example.py file
        example_py = os.path.join(temp_dir, "example.py")
        with open(example_py, "w") as f:
            f.write("""from typing import overload


@overload
def foo(x: int) -> int:
    ...


@overload
def foo(x: float) -> float:
    ...


def foo(x):
    return x
""")
    
        # Create the conf.py file
        conf_py = os.path.join(temp_dir, "conf.py")
        with open(conf_py, "w") as f:
            f.write("""
import os
import sys
sys.path.insert(0, os.path.abspath('.'))

project = 'Test Project'
copyright = '2023, Test'
author = 'Test'

extensions = ['sphinx.ext.autodoc']
autodoc_typehints = 'none'
""")
    
        # Create the index.rst file
        index_rst = os.path.join(temp_dir, "index.rst")
        with open(index_rst, "w") as f:
            f.write("""
Test Documentation
=================

.. automodule:: example
   :members:
   :undoc-members:
""")
    
        # Run Sphinx build
        os.chdir(temp_dir)
        result = subprocess.run(["sphinx-build", "-b", "html", ".", "_build/html"], 
                               capture_output=True, text=True)
        
        print("Build output:")
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print(result.stderr)
        
        # Check the generated HTML
        with open(os.path.join(temp_dir, "_build/html", "index.html"), "r") as f:
            html_content = f.read()
            
        # Look for typehints in the HTML
        if "int" in html_content or "float" in html_content:
            print("ISSUE FOUND: Typehints are still showing despite autodoc_typehints = 'none'")
        else:
            print("No typehints found in the output, which is expected with autodoc_typehints = 'none'")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # Clean up
        shutil.rmtree(temp_dir)
        print(f"Removed temporary directory: {temp_dir}")
except Exception as ex:
    err = ex
    print(ex)
sys.settrace(None)
results = {'paths': finder.paths, 'indirect_fns': finder.saved_indirect_calls, 'error': str(err)}
results['fn'] = 'FunctionDocumenter.format_signature'
f = open('results.jsonl', 'a')
f.write(json.dumps(results) + '\n')
f.close()