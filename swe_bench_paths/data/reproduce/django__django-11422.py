#!/usr/bin/env python
import os
import sys
import tempfile
import time
import subprocess
from pathlib import Path

# Create a temporary directory for our test project
temp_dir = tempfile.mkdtemp()
print(f"Created temporary directory: {temp_dir}")

# Change to the temporary directory
os.chdir(temp_dir)

# Create a simple Django project
print("Creating Django project...")
subprocess.run([sys.executable, "-m", "django", "startproject", "test_project"])

# Change to the project directory
os.chdir("test_project")

# Create a modified manage.py file with a print statement
manage_py_path = Path("manage.py")
original_content = manage_py_path.read_text()

# Add a print statement to the main function
modified_content = original_content.replace(
    "def main():", 
    "def main():\n    print('ORIGINAL MANAGE.PY')"
)
manage_py_path.write_text(modified_content)

print("Starting Django development server...")
# Start the Django development server in a subprocess
server_process = subprocess.Popen(
    [sys.executable, "manage.py", "runserver", "--nothreading"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    universal_newlines=True
)

# Wait for the server to start
time.sleep(3)

# Now modify manage.py again
print("Modifying manage.py...")
modified_content = original_content.replace(
    "def main():", 
    "def main():\n    print('MODIFIED MANAGE.PY')"
)
manage_py_path.write_text(modified_content)

# Wait to see if the server reloads
print("Waiting to see if server reloads...")
time.sleep(5)

# Kill the server process
server_process.terminate()
server_process.wait()

# Print the server output
stdout, stderr = server_process.communicate()
print("\nServer stdout:")
print(stdout)
print("\nServer stderr:")
print(stderr)

# Clean up
print(f"Cleaning up temporary directory: {temp_dir}")