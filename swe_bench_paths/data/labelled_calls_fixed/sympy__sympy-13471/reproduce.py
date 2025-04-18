import sympy
from sympy.core.numbers import Float

# Directly test the problematic code
# In Python 2, long integers in hexadecimal format have an 'L' suffix
# This simulates a Float object being unpickled from Python 2 to Python 3

try:
    # Create a tuple similar to what would be unpickled from Python 2
    # The second element is a string with an 'L' suffix, which is the issue
    num = [0, '1L', 0, 2]
    
    # This is the problematic line from numbers.py:1045
    num[1] = int(num[1], 16)  # Using int() instead of long() for Python 3
    
    print("Successfully converted:", num)
    
    # Create a Float with this tuple
    f = Float._new(tuple(num), 53)
    print("Created Float:", f)
    
except Exception as e:
    print("Error:", e)
    import traceback
    traceback.print_exc()
