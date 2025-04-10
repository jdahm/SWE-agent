#!/usr/bin/env python3
import re
from sphinx.domains.std import option_desc_re

# The current regex pattern
print(f"Current regex pattern: {option_desc_re.pattern}")

# Test the pattern with a valid option
valid_option = "--help"
match = option_desc_re.match(valid_option)
print(f"\nTesting with valid option '{valid_option}':")
if match:
    print(f"  Match found: {match.groups()}")
else:
    print("  No match found")

# Test the pattern with the problematic option
problem_option = "[enable=]PATTERN"
match = option_desc_re.match(problem_option)
print(f"\nTesting with problematic option '{problem_option}':")
if match:
    print(f"  Match found: {match.groups()}")
else:
    print("  No match found")

# Let's create a more permissive pattern that would accept the problematic option
# This new pattern should accept any string as an option name
new_pattern = r'([^\s]+)(=?\s*.*)'
new_regex = re.compile(new_pattern)
print(f"\nProposed new regex pattern: {new_pattern}")

# Test the new pattern with the problematic option
match = new_regex.match(problem_option)
print(f"\nTesting new pattern with problematic option '{problem_option}':")
if match:
    print(f"  Match found: {match.groups()}")
else:
    print("  No match found")

# Test the new pattern with a valid option to ensure it still works
match = new_regex.match(valid_option)
print(f"\nTesting new pattern with valid option '{valid_option}':")
if match:
    print(f"  Match found: {match.groups()}")
else:
    print("  No match found")
