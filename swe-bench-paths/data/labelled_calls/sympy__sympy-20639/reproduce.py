from sympy import pi, E, init_printing, latex, pretty

# Initialize pretty printing
init_printing(use_unicode=True)

# Reproduce the error
expr = pi**(1/E)
print("Pretty printed:")
print(pretty(expr))
print("\nLaTeX:", latex(expr))
print("String representation:", str(expr))
