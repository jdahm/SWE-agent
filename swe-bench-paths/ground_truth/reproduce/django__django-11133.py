from django.http import HttpResponse
from django.conf import settings
import os

# Configure Django settings
settings.configure(
    DEBUG=True,
    SECRET_KEY="your-secret-key",
    DEFAULT_CHARSET="utf-8"
)

# String content
response = HttpResponse("My Content")
print("String content:")
print(response.content)

# Bytes content
response = HttpResponse(b"My Content")
print("\nBytes content:")
print(response.content)

# memoryview content
response = HttpResponse(memoryview(b"My Content"))
print("\nmemoryview content:")
print(response.content)