from sympy import symbols, asin, acsc, asec, acot
from sympy.printing.latex import latex

x = symbols('x')

# Test with asin (should work correctly)
print("asin with abbreviated style:")
print(latex(asin(x), inv_trig_style="abbreviated"))
print("asin with full style:")
print(latex(asin(x), inv_trig_style="full"))
print()

# Test with acsc (should show the issue)
print("acsc with abbreviated style:")
print(latex(acsc(x), inv_trig_style="abbreviated"))
print("acsc with full style:")
print(latex(acsc(x), inv_trig_style="full"))
print()

# Test with asec (should show the issue)
print("asec with abbreviated style:")
print(latex(asec(x), inv_trig_style="abbreviated"))
print("asec with full style:")
print(latex(asec(x), inv_trig_style="full"))
print()

# Test with acot (should work correctly)
print("acot with abbreviated style:")
print(latex(acot(x), inv_trig_style="abbreviated"))
print("acot with full style:")
print(latex(acot(x), inv_trig_style="full"))
