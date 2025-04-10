from sympy import *
from sympy import Q as Query

n = Symbol('n', integer=True, positive=True)
i, j = symbols('i j', integer=True)
M = MatrixSymbol('M', n, n)

e = None
with assuming(Query.orthogonal(M)):
    e = refine((M.T * M).doit())

# Correct: M.T * M is an identity matrix.
print("Identity matrix:", e)
print("Element [0,0]:", e[0, 0])
print("Element [0,1]:", e[0, 1])
print("Element [1,0]:", e[1, 0])
print("Element [1,1]:", e[1, 1])

# Correct: The output is True True
print("Is diagonal:", ask(Query.diagonal(e)))
print("Has integer elements:", ask(Query.integer_elements(e)))

# Correct: The sum of the diagonal elements is n
print("Sum of diagonal elements:", Sum(e[i, i], (i, 0, n-1)).doit())

# So far so good
# Total sum of the elements is expected to be 'n' but the answer is 0!
print("Total sum of elements:", Sum(Sum(e[i, j], (i, 0, n-1)), (j, 0, n-1)).doit())
