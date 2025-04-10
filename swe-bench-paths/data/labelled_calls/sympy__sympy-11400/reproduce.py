from sympy import symbols, sinc, ccode, Piecewise, sin, Ne

x = symbols('x')
theta = symbols('theta')

# Test the current behavior
print("Current behavior:")
print(ccode(sinc(x)))

# Test the expected behavior with Piecewise
print("\nExpected behavior with Piecewise:")
print(ccode(Piecewise((sin(theta)/theta, Ne(theta, 0)), (1, True))))
