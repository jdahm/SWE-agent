from django.utils.dateparse import parse_duration

# Test various duration formats
print("=== Testing parse_duration function ===")
test_cases = [
    "14:00",       # MM:SS format
    "0:14:00",     # H:MM:SS format
    "14",          # Just seconds
    "0:14",        # MM:SS format with 0 minutes
    "1:14:00.123", # H:MM:SS.micro format
]

for value in test_cases:
    result = parse_duration(value)
    print(f"parse_duration('{value}') = {result}")

# Print the current error message format
print("\n=== Current error message in model field ===")
print("'%(value)s' value has an invalid format. It must be in [DD] [HH:[MM:]]ss[.uuuuuu] format.")

# Print the correct format according to PR description
print("\n=== Correct format according to PR description ===")
print("'%(value)s' value has an invalid format. It must be in [DD] [[HH:]MM:]ss[.uuuuuu] format.")