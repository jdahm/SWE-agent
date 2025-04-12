#!/usr/bin/env python
# Script to reproduce the socket.error issue

import socket
import requests
from requests.packages.urllib3.response import HTTPResponse

# Mock a socket error during reading
class MockRaw(object):
    def stream(self, chunk_size, decode_content=True):
        # Simulate a socket error
        raise socket.error(104, 'Connection reset by peer')

# Create a response object with our mocked raw
response = requests.Response()
response.raw = MockRaw()

# Try to access the content, which should trigger the error
try:
    content = response.content
    print("No error occurred, but we expected one!")
except socket.error as e:
    print("Socket error was raised directly: {}".format(e))
    print("This is the issue we need to fix!")
except requests.exceptions.ConnectionError as e:
    print("ConnectionError was raised (this is what we want): {}".format(e))
