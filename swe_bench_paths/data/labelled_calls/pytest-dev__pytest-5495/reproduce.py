import pytest

def test_b():
    assert b"" == b"42"

def test_b2():
    assert b"" == b"1"

if __name__ == "__main__":
    pytest.main(["-v", __file__])
