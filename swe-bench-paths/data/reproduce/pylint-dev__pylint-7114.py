#!/usr/bin/env python3
import os
import subprocess
import sys

# Create the directory structure
os.makedirs("a", exist_ok=True)

# Create empty files
with open("a/a.py", "w") as f:
    pass

with open("a/b.py", "w") as f:
    pass

# Try to run pylint on the directory
print("Running pylint on directory 'a' with a/a.py present:")
result = subprocess.run(["pylint", "a"], capture_output=True, text=True)
print(f"Return code: {result.returncode}")
print(f"Output:\n{result.stdout}")
print(f"Error:\n{result.stderr}")

# Rename a.py to c.py and try again
os.rename("a/a.py", "a/c.py")
print("\nRunning pylint on directory 'a' after renaming a/a.py to a/c.py:")
result = subprocess.run(["pylint", "a"], capture_output=True, text=True)
print(f"Return code: {result.returncode}")
print(f"Output:\n{result.stdout}")
print(f"Error:\n{result.stderr}")

# Create __init__.py and try with a.py again
os.rename("a/c.py", "a/a.py")
with open("a/__init__.py", "w") as f:
    pass
print("\nRunning pylint on directory 'a' with a/a.py and a/__init__.py present:")
result = subprocess.run(["pylint", "a"], capture_output=True, text=True)
print(f"Return code: {result.returncode}")
print(f"Output:\n{result.stdout}")
print(f"Error:\n{result.stderr}")

# Clean up
os.remove("a/a.py")
os.remove("a/b.py")
os.remove("a/__init__.py")
os.rmdir("a")