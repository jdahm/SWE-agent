#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with Session.resolve_redirects
"""

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.response import HTTPResponse
from io import BytesIO
import logging

# Enable logging to see what's happening
logging.basicConfig(level=logging.DEBUG)

# Create a mock adapter to simulate the redirect chain
class MockAdapter(HTTPAdapter):
    def __init__(self):
        super(MockAdapter, self).__init__()
        self.request_count = 0
        
    def send(self, request, **kwargs):
        self.request_count += 1
        resp = requests.Response()
        resp.request = request
        
        # First request: POST to /do_something
        if self.request_count == 1:
            print(f"Request #{self.request_count}: {request.method} {request.url}")
            resp.status_code = 303  # See Other
            resp.headers['Location'] = 'http://server.example.com/new_thing_1513'
            resp.url = 'http://server.example.com/do_something'
            
            # Create a mock urllib3 response
            raw_response = HTTPResponse(
                body=BytesIO(b''),
                headers={'Location': 'http://server.example.com/new_thing_1513'},
                status=303,
                version=11,
                reason='See Other',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        # Second request: should be GET to /new_thing_1513
        elif self.request_count == 2:
            print(f"Request #{self.request_count}: {request.method} {request.url}")
            resp.status_code = 307  # Temporary Redirect
            resp.headers['Location'] = 'http://failover.example.com/new_thing_1513'
            resp.url = 'http://server.example.com/new_thing_1513'
            
            # Create a mock urllib3 response
            raw_response = HTTPResponse(
                body=BytesIO(b''),
                headers={'Location': 'http://failover.example.com/new_thing_1513'},
                status=307,
                version=11,
                reason='Temporary Redirect',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        # Third request: should be GET to failover.example.com/new_thing_1513
        else:
            print(f"Request #{self.request_count}: {request.method} {request.url}")
            resp.status_code = 200  # OK
            resp.url = 'http://failover.example.com/new_thing_1513'
            
            # Create a mock urllib3 response
            raw_response = HTTPResponse(
                body=BytesIO(b'Success'),
                headers={},
                status=200,
                version=11,
                reason='OK',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        return resp

# Create a session and mount our mock adapter
session = requests.Session()
adapter = MockAdapter()
session.mount('http://', adapter)

# Make the initial POST request
print("Making initial POST request to http://server.example.com/do_something")
response = session.post('http://server.example.com/do_something', data={'key': 'value'})

print(f"\nFinal response: {response.status_code}")
print(f"Total requests made: {adapter.request_count}")
print("\nIf the third request used POST instead of GET, then the bug is present.")
