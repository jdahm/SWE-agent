import re

# Try to compile a regex with \p{Han} - this should fail
try:
    pattern = re.compile(r'[\p{Han}a-z_][\p{Han}a-z0-9_]{2,30}$')
    print("Successfully compiled pattern (unexpected)")
except re.error as e:
    print(f"Error compiling pattern: {e}")

# Let's see what happens with a simple \p{Han} pattern
try:
    pattern = re.compile(r'\p{Han}')
    print("Successfully compiled simple pattern (unexpected)")
except re.error as e:
    print(f"Error compiling simple pattern: {e}")