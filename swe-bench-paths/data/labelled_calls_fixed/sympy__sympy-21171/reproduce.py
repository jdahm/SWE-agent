from sympy import *
from sympy.physics.continuum_mechanics import Beam
from sympy.printing.latex import latex

# Young'"'"'s modulus
E = symbols("E")
# length of the beam
L = symbols("L")
# concentrated load at the end tip of the beam
F = symbols("F")
# square cross section
B, H = symbols("B, H")
I = B * H**3 / 12
# numerical values (material: steel)
d = {B: 1e-02, H: 1e-02, E: 210e09, L: 0.2, F: 100}

b2 = Beam(L, E, I)
b2.apply_load(-F, L / 2, -1)
b2.apply_support(0, "fixed")
R0, M0 = symbols("R_0, M_0")
b2.solve_for_reaction_loads(R0, M0)

# Get the shear force
shear_force = b2.shear_force()
print("Shear force:")
print(shear_force)

# Try to convert to LaTeX
try:
    latex_expr = latex(shear_force)
    print("\nLaTeX representation:")
    print(latex_expr)
except Exception as e:
    print("\nError when converting to LaTeX:")
    print(type(e).__name__, ":", e)
