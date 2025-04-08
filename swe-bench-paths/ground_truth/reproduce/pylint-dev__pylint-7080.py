#!/usr/bin/env python3

import os
import sys
import subprocess
from pathlib import Path

# Create a test directory structure
def setup_test_environment():
    # Create a test directory with a structure similar to the one in the PR description
    os.makedirs("test_project/src/gen", exist_ok=True)
    
    # Create a pyproject.toml file with the ignore-paths configuration
    with open("test_project/pyproject.toml", "w") as f:
        f.write("""
[tool.pylint.MASTER]
ignore-paths = [
  # Auto generated
  "^src/gen/.*$",
]
""")
    
    # Create some Python files
    with open("test_project/src/gen/about.py", "w") as f:
        f.write("""
# 

# 

class Ui_AboutAutoSplitWidget(object):
    def setupUi(self, AboutAutoSplitWidget):
        # This is a generated file that should be ignored
        self.ok_button = 1
        self.created_by_label = 2
        self.version_label = 3
        self.donate_text_label = 4
        self.donate_button_label = 5
        self.icon_label = 6
        
    def retranslateUi(self, AboutAutoSplitWidget):
        pass
""")
    
    with open("test_project/src/region_selection.py", "w") as f:
        f.write("""
# This is a regular file that should be checked
def complex_function():
    a = 1
    b = 2
    c = 3
    d = 4
    e = 5
    f = 6
    g = 7
    h = 8
    i = 9
    j = 10
    k = 11
    l = 12
    m = 13
    n = 14
    o = 15
    p = 16
    q = 17  # Too many local variables
    return a + b + c + d + e + f + g + h + i + j + k + l + m + n + o + p + q
""")

def run_pylint_tests():
    # Change to the test directory
    os.chdir("test_project")
    
    # Run pylint without recursive option
    print("Running pylint without recursive option:")
    result1 = subprocess.run(["pylint", "src/"], capture_output=True, text=True)
    print(result1.stdout)
    
    # Check if the gen directory is being linted
    if "src/gen/about.py" in result1.stdout:
        print("ERROR: gen directory is being linted without recursive option!")
    else:
        print("SUCCESS: gen directory is not being linted without recursive option.")
    
    # Run pylint with recursive option
    print("\nRunning pylint with recursive option:")
    result2 = subprocess.run(["pylint", "--recursive=y", "src/"], capture_output=True, text=True)
    print(result2.stdout)
    
    # Check if the gen directory is being linted
    if "src/gen/about.py" in result2.stdout:
        print("ERROR: gen directory is being linted with recursive option!")
    else:
        print("SUCCESS: gen directory is not being linted with recursive option.")

if __name__ == "__main__":
    # Setup the test environment
    setup_test_environment()
    
    # Run the tests
    run_pylint_tests()