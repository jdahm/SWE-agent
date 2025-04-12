from sympy import symbols, Poly

x, y, z = symbols('x y z')

# This works
print("Testing Poly(1.2*x*y*z, x):")
try:
    p1 = Poly(1.2*x*y*z, x)
    print(f"Success: {p1}")
except Exception as e:
    print(f"Error: {e}")

# This fails
print("\nTesting Poly(1.2*x*y*z, x, domain='RR[y,z]'):")
try:
    p2 = Poly(1.2*x*y*z, x, domain='RR[y,z]')
    print(f"Success: {p2}")
except Exception as e:
    print(f"Error: {e}")
