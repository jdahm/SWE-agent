#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with iter_content(decode_unicode=True) returning bytes
instead of unicode when requesting an application/json document.
"""

import requests
import sys

def main():
    # Make a request to a JSON endpoint
    url = "https://httpbin.org/json"
    r = requests.get(url)
    
    # Check the content type
    print("Content-Type:", r.headers.get('content-type'))
    
    # Get the first chunk using iter_content with decode_unicode=True
    iter_content_chunk = next(r.iter_content(16*1024, decode_unicode=True))
    
    # Get the text property
    text_content = r.text
    
    # Print the types
    print("\nTypes:")
    print("Type of iter_content chunk:", type(iter_content_chunk))
    print("Type of text content:", type(text_content))
    
    # Print a sample of the content
    print("\nSample content:")
    print("iter_content sample:", iter_content_chunk[:50])
    print("text content sample:", text_content[:50])
    
    # Check if they're equal
    print("\nAre they equal?", text_content == iter_content_chunk)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
