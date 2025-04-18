import matplotlib
import sys

# Print current version
print(f"Current matplotlib version: {matplotlib.__version__}")

# Try to access version_info (which doesn't exist yet)
try:
    print(f"Version info: {matplotlib.version_info}")
except AttributeError as e:
    print(f"Error: {e}")

# Show how version comparison is currently done
print("\nCurrent way to compare versions:")
print(f"Is version >= 3.0.0? {matplotlib.__version__ >= '3.0.0'}")
print(f"Is version >= 3.10.0? {matplotlib.__version__ >= '3.10.0'}")  # This will be incorrect with string comparison

# The issue is that string comparison will incorrectly compare '3.5.0' < '3.10.0'
# because '5' < '1' in lexicographical ordering
