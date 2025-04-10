import json
import sys
from trace_calls import CallPathFinder
finder = CallPathFinder(target_end='get_class_members', white_list='sphinx-doc')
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
        # Create example.py
        with open(os.path.join(temp_dir, "example.py"), "w") as f:
            f.write("""
class Foo:
    \"\"\"docstring\"\"\"
    attr1: int  #: docstring


class Bar(Foo):
    \"\"\"docstring\"\"\"
    attr2: str  #: docstring
""")
    
        # Create index.rst
        with open(os.path.join(temp_dir, "index.rst"), "w") as f:
            f.write("""
Test
====

.. autoclass:: example.Bar
   :members:
   :inherited-members:
""")
    
        # Create conf.py
        with open(os.path.join(temp_dir, "conf.py"), "w") as f:
            f.write("""
import os
import sys

sys.path.insert(0, os.path.abspath('.'))

extensions = ['sphinx.ext.autodoc']
master_doc = 'index'
""")
    
        # Run sphinx-build
        os.chdir(temp_dir)
        result = subprocess.run(
            ["sphinx-build", "-b", "html", ".", "_build"],
            capture_output=True,
            text=True
        )
        
        print("STDOUT:")
        print(result.stdout)
        
        print("STDERR:")
        print(result.stderr)
        
        # Check if the HTML output contains attr1
        with open(os.path.join(temp_dir, "_build", "index.html"), "r") as f:
            html_content = f.read()
            if "attr1" in html_content:
                print("SUCCESS: attr1 is documented")
            else:
                print("FAILURE: attr1 is not documented")
                
        # Now try with undoc-members option
        with open(os.path.join(temp_dir, "index.rst"), "w") as f:
            f.write("""
Test
====

.. autoclass:: example.Bar
   :members:
   :inherited-members:
   :undoc-members:
""")
        
        # Run sphinx-build again
        result = subprocess.run(
            ["sphinx-build", "-b", "html", ".", "_build"],
            capture_output=True,
            text=True
        )
        
        # Check if the HTML output contains attr1 with undoc-members
        with open(os.path.join(temp_dir, "_build", "index.html"), "r") as f:
            html_content = f.read()
            if "attr1" in html_content:
                print("With :undoc-members: option, attr1 IS documented")
            else:
                print("With :undoc-members: option, attr1 is still not documented")
    
    finally:
        # Clean up
        shutil.rmtree(temp_dir)
        print(f"Removed temporary directory: {temp_dir}")
except Exception as ex:
    err = ex
    print(ex)
sys.settrace(None)
results = {'paths': finder.paths, 'indirect_fns': finder.saved_indirect_calls, 'error': str(err)}
results['fn'] = 'get_class_members'
f = open('results.jsonl', 'a')
f.write(json.dumps(results) + '\n')
f.close()