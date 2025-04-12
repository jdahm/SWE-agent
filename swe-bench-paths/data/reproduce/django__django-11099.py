#!/usr/bin/env python3
import sys
import os

# Add the testbed directory to the Python path
sys.path.insert(0, "/testbed")

from django.contrib.auth.validators import ASCIIUsernameValidator, UnicodeUsernameValidator

def test_validators():
    ascii_validator = ASCIIUsernameValidator()
    unicode_validator = UnicodeUsernameValidator()
    
    # Test with normal username
    normal_username = "user123"
    print(f"Testing normal username '{normal_username}':")
    try:
        ascii_validator(normal_username)
        print("  ASCIIUsernameValidator: Valid ✓")
    except Exception as e:
        print(f"  ASCIIUsernameValidator: Invalid ✗ - {str(e)}")
    
    try:
        unicode_validator(normal_username)
        print("  UnicodeUsernameValidator: Valid ✓")
    except Exception as e:
        print(f"  UnicodeUsernameValidator: Invalid ✗ - {str(e)}")
    
    # Test with username containing trailing newline
    newline_username = "user123\n"
    print(f"\nTesting username with trailing newline 'user123\\n':")
    try:
        ascii_validator(newline_username)
        print("  ASCIIUsernameValidator: Valid ✓ (This is the bug!)")
    except Exception as e:
        print(f"  ASCIIUsernameValidator: Invalid ✗ - {str(e)}")
    
    try:
        unicode_validator(newline_username)
        print("  UnicodeUsernameValidator: Valid ✓ (This is the bug!)")
    except Exception as e:
        print(f"  UnicodeUsernameValidator: Invalid ✗ - {str(e)}")

if __name__ == "__main__":
    test_validators()