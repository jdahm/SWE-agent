from sympy import Symbol, simplify, S, N

# First case: Symbol with integer=True, positive=True
print("Case 1: Symbol with integer=True, positive=True")
a = Symbol('a', integer=True, positive=True)
e = (-a)**Symbol('x') * a**(-Symbol('x'))
f = simplify(e)
print("e =", e)
print("f =", f)
t = -S(10)/3
n1 = e.subs(Symbol('x'), t)
n2 = f.subs(Symbol('x'), t)
print("n1 =", N(n1))
print("n2 =", N(n2))

# Second case: a = 2
print("\nCase 2: a = 2")
a = S(2)
e = (-a)**Symbol('x') * a**(-Symbol('x'))
f = simplify(e)
print("e =", e)
print("f =", f)
t = -S(10)/3
n1 = e.subs(Symbol('x'), t)
n2 = f.subs(Symbol('x'), t)
print("n1 =", N(n1))
print("n2 =", N(n2))
