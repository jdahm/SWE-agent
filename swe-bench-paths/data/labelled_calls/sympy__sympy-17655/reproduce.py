from sympy import geometry as ge
import sympy

point1 = ge.Point(0, 0)
point2 = ge.Point(1, 1)

# This line works fine
result1 = point1 + point2 * sympy.sympify(2.0)
print("Result 1:", result1)

try:
    # This line raises an exception
    result2 = point1 + sympy.sympify(2.0) * point2
    print("Result 2:", result2)
except Exception as e:
    print("Error:", e)
