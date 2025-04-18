import sys
from pytest import skip_module

# This should work correctly
if True:
    skip_module("Skipping the entire module")

def test_something():
    assert True
