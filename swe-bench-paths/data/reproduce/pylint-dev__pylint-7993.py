#!/usr/bin/env python3
"""Script to reproduce the issue with custom braces in message template."""

import subprocess
import sys

def run_pylint(template):
    """Run pylint with the given message template."""
    cmd = ["pylint", "test.py", f"--msg-template='{template}'"]
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print("\nOutput:")
    print(result.stdout)
    print("\nErrors:")
    print(result.stderr)
    return result

# Test with the problematic template
template = '{{ "Category": "{category}" }}'
run_pylint(template)

# For comparison, test with a simple template
print("\n\nTesting with a simple template for comparison:")
simple_template = '{category}: {msg}'
run_pylint(simple_template)