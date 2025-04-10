from sympy.physics.units import joule, second, kg, m, s
from sympy.physics.units.util import convert_to

# Define J for convenience
J = joule

# Test cases from PR description
print("Test case 1 (problematic):")
print("convert_to(joule*second, joule) =", convert_to(joule*second, joule))
print()

print("Test case 2 (working):")
print("convert_to(joule*second, joule*second) =", convert_to(joule*second, joule*second))
print()

print("Test case 3 (working):")
print("convert_to(J*s, kg*m**2/s) =", convert_to(J*s, kg*m**2/s))
print()

# Additional test to show base units
print("Joule in base units:")
print("convert_to(joule, kg*m**2/s**2) =", convert_to(joule, kg*m**2/s**2))
print()

# Additional test with minutes
print("Test case 4 (working):")
from sympy.physics.units import minute as mins
print("convert_to(J*s, mins) =", convert_to(J*s, mins))
