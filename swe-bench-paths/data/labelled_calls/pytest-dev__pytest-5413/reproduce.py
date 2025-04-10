import pytest

print("Test 1: Regular exception handling")
try:
    raise LookupError(
        f"A\n"
        f"B\n"
        f"C"
    )
except LookupError as e:
    print(str(e))

print("\nTest 2: pytest.raises context manager")
with pytest.raises(LookupError) as e:
    raise LookupError(
        f"A\n"
        f"B\n"
        f"C"
    )

print(str(e))
print("\nTest 3: Using e.value")
print(str(e.value))
