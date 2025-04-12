#!/usr/bin/env python
from sympy import symbols, Function, sin, cos, Integer, pi, I, S, Expr
from sympy.core.basic import Atom, Basic, preorder_traversal

x, y = symbols('x y')

# Create a custom class that is a subclass of Atom but has args
class CustomAtom(Atom):
    def __new__(cls, arg):
        obj = Basic.__new__(cls)
        obj._arg = arg
        return obj
    
    @property
    def args(self):
        return (self._arg,)

# Create an instance of our custom atom
custom_atom = CustomAtom(x)

# Since we can't add our CustomAtom to an expression directly,
# let's just test the atoms() method on our custom atom
print(f"CustomAtom instance: {custom_atom}")
print(f"Is Atom: {isinstance(custom_atom, Atom)}")
print(f"Has args: {bool(custom_atom.args)}")
print(f"Args: {custom_atom.args}")

# Let's create a simple expression
expr = x + y

print("\nAtoms in the expression (using atoms() with no arguments):")
atoms = expr.atoms()
for atom in atoms:
    print(f"{atom} - is_Atom: {isinstance(atom, Atom)}, has args: {bool(atom.args)}")

print("\nObjects with no args in the expression:")
no_args_objects = set()
for obj in preorder_traversal(expr):
    if hasattr(obj, 'args') and not obj.args:
        no_args_objects.add(obj)
print(no_args_objects)

# Let's directly test the atoms() method on our custom atom
print("\nTesting atoms() on our custom atom:")
print(f"CustomAtom.atoms() = {custom_atom.atoms()}")
print(f"Is our custom atom included in its own atoms()? {custom_atom in custom_atom.atoms()}")

# This is the issue: atoms() is returning subclasses of Atom (like our CustomAtom)
# even if they have args, but according to the PR description, it should only
# return objects with no args.
print("\nAccording to the PR description, atoms() should return objects with no args instead of subclasses of Atom.")
print("Our CustomAtom is a subclass of Atom but has args, so it should not be included in atoms() results.")
print("But the current implementation includes it because it checks for isinstance(expr, Atom) rather than checking if expr.args is empty.")
