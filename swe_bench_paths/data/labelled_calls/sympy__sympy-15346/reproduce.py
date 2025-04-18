from sympy import *

# Test 1: Symbols can be simplified
x, y = symbols('x, y', real=True)
r = sin(x)*sin(y) + cos(x)*cos(y)
print("Test 1: Symbols simplification")
print(r)
print(r.simplify())
print()

# Test 2: Rational numbers can be simplified
r = Rational(1, 50) - Rational(1, 25)
print("Test 2: Rational simplification")
print(r)
print(r.simplify())
print()

# Test 3: The issue - sin/cos with Rational arguments don't simplify
t1 = Matrix([sin(Rational(1, 50)), cos(Rational(1, 50)), 0])
t2 = Matrix([sin(Rational(1, 25)), cos(Rational(1, 25)), 0])
r = t1.dot(t2)
print("Test 3a: Matrix dot product with sin/cos of Rational")
print(r)
print(r.simplify())
print()

r = sin(Rational(1, 50))*sin(Rational(1, 25)) + cos(Rational(1, 50))*cos(Rational(1, 25))
print("Test 3b: Direct sin/cos of Rational")
print(r)
print(r.simplify())
print()

print("Test 3c: acos of the expression")
print(acos(r))
print(acos(r).simplify())
print()

# Expected result for Test 3 should be: cos(Rational(1, 50) - Rational(1, 25))
# or cos(Rational(-1, 50))
expected = cos(Rational(1, 50) - Rational(1, 25))
print("Expected result:")
print(expected)
print(expected.simplify())
