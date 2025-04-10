import sympy

# Test case 1: Object with repr that causes attribute access
print("Test case 1: Object with repr that causes attribute access")
class C:
    def __repr__(self):
        return 'x.y'

try:
    _ = sympy.Symbol('x') == C()
    print("No error occurred (unexpected)")
except Exception as e:
    print(f"Error occurred (expected): {type(e).__name__}: {e}")

# Test case 2: Object with repr that matches a symbol name
print("\nTest case 2: Object with repr that matches a symbol name")
class D:
    def __repr__(self):
        return 'x'

result = sympy.Symbol('x') == D()
print(f"Symbol('x') == D() returned: {result} (should be False)")
