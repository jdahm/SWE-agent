from sympy import MatrixSymbol, pprint, Symbol, init_printing

# Initialize pretty printing
init_printing()

# Define the matrix symbols
n = Symbol('n')
x = MatrixSymbol('x', n, n)
y_star = MatrixSymbol('y*', n, n)

# Try to pretty print the sum
print("Attempting to pretty print x + y*:")
pprint(x + y_star)
