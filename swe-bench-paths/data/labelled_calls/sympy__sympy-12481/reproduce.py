from sympy.combinatorics.permutations import Permutation

# Try to create a permutation with non-disjoint cycles
try:
    p = Permutation([[0, 1], [0, 1]])
    print("Success! Created permutation:", p)
    print("Array form:", p.array_form)
except ValueError as e:
    print("Error:", e)
