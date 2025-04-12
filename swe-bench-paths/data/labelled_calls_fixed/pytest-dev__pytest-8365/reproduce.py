import os
import tempfile
from pathlib import Path
import getpass

# Simulate the problematic username
os.environ["LOGNAME"] = "contoso\\john_doe"

# Print the username that would be used
print(f"Username from getpass.getuser(): {getpass.getuser()}")

# Simulate the code from _pytest/tmpdir.py
temproot = Path(tempfile.gettempdir()).resolve()
user = getpass.getuser()
print(f"User: {user}")

# Try to create the directory
rootdir = temproot.joinpath(f"pytest-of-{user}")
print(f"Trying to create directory: {rootdir}")

# Simulate Windows behavior where backslash is not allowed in directory names
# On Windows, this would fail with a FileNotFoundError
if '\\' in user:
    print("Simulating Windows error:")
    print(f"FileNotFoundError: [WinError 3] The system cannot find the path specified: '{rootdir}'")
else:
    try:
        rootdir.mkdir(exist_ok=True)
        print("Directory created successfully")
    except Exception as e:
        print(f"Error creating directory: {e}")
