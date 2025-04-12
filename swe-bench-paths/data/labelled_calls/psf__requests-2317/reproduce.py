#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with binary method strings in requests.
"""

import requests
import sys

def main():
    print("Python version:", sys.version)
    
    # Create a session
    session = requests.Session()
    
    # Try with a normal string method (should work)
    try:
        resp = session.request('GET', 'http://httpbin.org/get')
        print("\nNormal string method 'GET':")
        print("Status code:", resp.status_code)
        print("Success!")
    except Exception as e:
        print("Error with normal string method:", e)
    
    # Try with a binary string method (should fail in Python 3)
    try:
        resp = session.request(b'GET', 'http://httpbin.org/get')
        print("\nBinary string method b'GET':")
        print("Status code:", resp.status_code)
        print("Success!")
    except Exception as e:
        print("\nError with binary string method:", e)
    
    # Print what happens when we convert a binary string with builtin_str
    from requests.compat import builtin_str
    print("\nConverting b'GET' with builtin_str:", builtin_str(b'GET'))
    
    # Print what happens when we convert a binary string with to_native_string
    from requests.utils import to_native_string
    print("Converting b'GET' with to_native_string:", to_native_string(b'GET'))

if __name__ == '__main__':
    main()
