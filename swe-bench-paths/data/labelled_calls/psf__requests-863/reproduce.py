#!/usr/bin/env python
# Script to reproduce the hook issue described in the PR

import sys
import os
sys.path.insert(0, os.path.abspath('/testbed'))

from requests.models import Request
from requests.sessions import Session
from requests.hooks import dispatch_hook

def hook1(r, *args, **kwargs):
    print("Hook 1 called")
    return r

def hook2(r, *args, **kwargs):
    print("Hook 2 called")
    return r

# Let's examine the issue directly by looking at the code
print("Examining the issue with hooks initialization:")

# Create a request with a list of hooks
hooks_dict = {'response': [hook1, hook2]}
req = Request(
    method='GET',
    url='http://example.com',
    headers={},
    hooks=hooks_dict
)

# Print the hooks to see what happened
print(f"Original hooks dict: {hooks_dict}")
print(f"Hooks in request: {req.hooks}")

# Let's try to manually dispatch the hooks to see the issue
print("\nTrying to dispatch hooks:")
try:
    # This simulates what happens when the hooks are consumed
    response_obj = "mock response"
    result = dispatch_hook('response', req.hooks, response_obj)
    print("Hooks dispatched successfully!")
except Exception as e:
    print(f"Error when dispatching hooks: {e}")
    print(f"Error type: {type(e)}")

print("\nWorkaround using register_hook method:")
# Current workaround
req2 = Request(
    method='GET',
    url='http://example.com',
    headers={}
)
req2.register_hook('response', hook1)
req2.register_hook('response', hook2)
print(f"Hooks in request with workaround: {req2.hooks}")

# Try dispatching with the workaround
try:
    result = dispatch_hook('response', req2.hooks, "mock response")
    print("Hooks dispatched successfully with workaround!")
except Exception as e:
    print(f"Error with workaround: {e}")
