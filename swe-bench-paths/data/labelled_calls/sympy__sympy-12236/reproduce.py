from sympy import symbols

a = symbols('a', real=True)
t = symbols('t', real=True, negative=False)

bug = a * (-t + (-t + 1) * (2 * t - 1)) / (2 * t - 1)

print("Original expression:")
print(bug)

print("\nWith a=1:")
print(bug.subs(a, 1))

print("\nWith a=1 and apart():")
print(bug.subs(a, 1).apart())

print("\nWith a=1 and apart(t):")
print(bug.subs(a, 1).apart(t))

print("\nWith apart(t) directly:")
print(bug.apart(t))

print("\nExpanding the original expression:")
expanded = bug.expand()
print(expanded)

print("\nExpanding and then applying apart(t):")
print(expanded.apart(t))
