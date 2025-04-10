from sympy import exp
from sympy.physics import units
from sympy.physics.units.systems.si import SI

# First part: This should work
expr = units.second / (units.ohm * units.farad)
dim = SI._collect_factor_and_dimension(expr)[1]

print("Dimension of expr:", dim)
print("Is dimensionless:", SI.get_dimension_system().is_dimensionless(dim))
assert SI.get_dimension_system().is_dimensionless(dim)

# Second part: This should fail
buggy_expr = 100 + exp(expr)
print("\nTrying to get dimension of buggy_expr:", buggy_expr)
try:
    SI._collect_factor_and_dimension(buggy_expr)
    print("No error occurred, but we expected one!")
except ValueError as e:
    print("Error occurred as expected:", e)
