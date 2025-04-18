from sympy import sympify

# The expression from the PR description
expr = sympify("cosh(acos(-i + acosh(-g + i)))")
print("Expression:", expr)

# Try to check if it'"'"'s zero, which should cause a recursion error
try:
    result = expr.is_zero
    print("is_zero result:", result)
except RecursionError as e:
    print("RecursionError occurred:", e)
