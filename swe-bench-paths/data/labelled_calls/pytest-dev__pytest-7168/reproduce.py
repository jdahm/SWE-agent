import pytest

class SomeClass:
    def __getattribute__(self, attr):
        raise
    def __repr__(self):
        raise
        
def test():
    SomeClass().attr

if __name__ == "__main__":
    pytest.main(["-v", __file__])
