#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with urllib3 exceptions passing through requests API.
"""

import requests
import sys

def test_decode_error():
    """
    Test to reproduce the DecodeError exception passing through.
    We'll force a DecodeError by manipulating the response content.
    """
    try:
        # This is a hack to force a DecodeError
        # We'll monkey patch the urllib3 Response object to raise a DecodeError
        from requests.packages.urllib3.response import HTTPResponse
        original_read = HTTPResponse.read
        
        def patched_read(self, *args, **kwargs):
            # Force a DecodeError on the first call
            from requests.packages.urllib3.exceptions import DecodeError
            raise DecodeError("Simulated DecodeError")
            
        HTTPResponse.read = patched_read
        
        # Make a request that will trigger our patched method
        response = requests.get("http://httpbin.org/get")
        
    except Exception as e:
        print(f"Caught exception: {type(e).__name__} - {e}")
        # Check if it's the raw urllib3 exception or a wrapped requests exception
        print(f"Exception type: {type(e)}")
        print(f"Exception module: {type(e).__module__}")
        if "urllib3.exceptions" in type(e).__module__:
            print("ISSUE CONFIRMED: urllib3 DecodeError is passing through!")
        else:
            print("DecodeError is properly wrapped")
    finally:
        # Restore the original method
        HTTPResponse.read = original_read

def test_timeout_error():
    """
    Test to reproduce the TimeoutError exception passing through.
    """
    try:
        # Monkey patch to force a TimeoutError
        from requests.packages.urllib3.connectionpool import HTTPConnectionPool
        original_urlopen = HTTPConnectionPool.urlopen
        
        def patched_urlopen(self, *args, **kwargs):
            # Force a TimeoutError
            from requests.packages.urllib3.exceptions import TimeoutError
            raise TimeoutError("Simulated TimeoutError")
            
        HTTPConnectionPool.urlopen = patched_urlopen
        
        # Make a request that will trigger our patched method
        response = requests.get("http://httpbin.org/get")
        
    except Exception as e:
        print(f"Caught exception: {type(e).__name__} - {e}")
        # Check if it's the raw urllib3 exception or a wrapped requests exception
        print(f"Exception type: {type(e)}")
        print(f"Exception module: {type(e).__module__}")
        if "urllib3.exceptions" in type(e).__module__:
            print("ISSUE CONFIRMED: urllib3 TimeoutError is passing through!")
        else:
            print("TimeoutError is properly wrapped")
    finally:
        # Restore the original method
        HTTPConnectionPool.urlopen = original_urlopen

if __name__ == "__main__":
    print("Testing DecodeError...")
    test_decode_error()
    
    print("\nTesting TimeoutError...")
    test_timeout_error()
