import sympy as sp

print("Testing with evaluate(False):")
try:
    with sp.evaluate(False):
        result = sp.S('Point2D(Integer(1),Integer(2))')
        print("Result:", result)
except Exception as e:
    print("Error:", e)
    print("Error type:", type(e).__name__)

print("\nTesting without evaluate(False):")
try:
    result = sp.S('Point2D(Integer(1),Integer(2))')
    print("Result:", result)
except Exception as e:
    print("Error:", e)
    print("Error type:", type(e).__name__)

print("\nTesting with evaluate=False parameter:")
try:
    result = sp.S('Point2D(Integer(1),Integer(2))', evaluate=False)
    print("Result:", result)
except Exception as e:
    print("Error:", e)
    print("Error type:", type(e).__name__)
