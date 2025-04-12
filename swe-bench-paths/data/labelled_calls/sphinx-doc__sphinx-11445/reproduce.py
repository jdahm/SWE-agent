import json
import sys
from trace_calls import CallPathFinder
finder = CallPathFinder(target_end='prepend_prolog', white_list='sphinx-doc')
sys.settrace(finder.trace_function)
err = None
try:
    #!/usr/bin/env python3
    import os
    import shutil
    import subprocess
    import tempfile
    
    # Create a temporary directory for our test
    temp_dir = tempfile.mkdtemp()
    print(f"Created temporary directory: {temp_dir}")
    
    try:
        # Change to the temporary directory
        os.chdir(temp_dir)
        
        # Run sphinx-quickstart
        subprocess.run([
            "sphinx-quickstart", 
            "--no-sep", 
            "--project", "mypackage", 
            "--author", "me", 
            "-v", "0.1.0", 
            "--release", "0.1.0", 
            "--language", "en", 
            "docs"
        ], check=True)
        
        # Create index.rst
        with open("docs/index.rst", "w") as f:
            f.write("Welcome\n=======\n\n.. toctree::\n\n   mypackage\n")
        
        # Create mypackage.rst
        with open("docs/mypackage.rst", "w") as f:
            f.write(":mod:`mypackage2`\n=================\n\nContent\n\nSubheading\n----------\n")
        
        # Modify conf.py to add rst_prolog
        with open("docs/conf.py", "a") as f:
            f.write('rst_prolog = """\n.. |psf| replace:: Python Software Foundation\n"""\n')
        
        # Build the documentation
        os.chdir("docs")
        subprocess.run(["sphinx-build", "-b", "html", ".", "_build"], check=True)
        
        # Check if mypackage2 is in the index.html
        with open("_build/index.html", "r") as f:
            content = f.read()
        
        if "mypackage2" in content:
            print("SUCCESS: 'mypackage2' found in index.html")
        else:
            print("FAILURE: 'mypackage2' not found in index.html")
            
        # Print the relevant part of the HTML for inspection
        print("\nSearching for mypackage2 in index.html:")
        subprocess.run(["grep", "-A", "10", "-B", "10", "toctree", "_build/index.html"], check=False)
        
        # Also check the mypackage.html file
        print("\nChecking mypackage.html for the heading:")
        if os.path.exists("_build/mypackage.html"):
            subprocess.run(["grep", "-A", "10", "<h1", "_build/mypackage.html"], check=False)
        else:
            print("mypackage.html not found")
    
    finally:
        # Clean up
        shutil.rmtree(temp_dir)
        print(f"Removed temporary directory: {temp_dir}")
except Exception as ex:
    err = ex
    print(ex)
sys.settrace(None)
results = {'paths': finder.paths, 'indirect_fns': finder.saved_indirect_calls, 'error': str(err)}
results['fn'] = 'prepend_prolog'
f = open('results.jsonl', 'a')
f.write(json.dumps(results) + '\n')
f.close()