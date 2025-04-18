import sympy as sp
from sympy.printing.pretty.pretty import PrettyPrinter
from sympy.printing.latex import LatexPrinter
k, m, n = sp.symbols('k m n', integer=True)
sp.init_printing()

seq = sp.SeqFormula(n**2, (n, 0, sp.oo))
print("Sequence representation:")
print(seq)

# Get the pretty representation
pp = PrettyPrinter()
pretty_str = pp.doprint(seq)
print("\nPretty representation:")
print(pretty_str)

# Show the raw string to see the escaping
print("\nRaw pretty representation:")
print(repr(pretty_str))

# Get the LaTeX representation
lp = LatexPrinter()
latex_str = lp.doprint(seq)
print("\nLaTeX representation:")
print(latex_str)

# Show the raw LaTeX string to see the escaping
print("\nRaw LaTeX representation:")
print(repr(latex_str))
