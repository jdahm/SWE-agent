from sympy.utilities.iterables import partitions

# Demonstrate the issue with reusing dictionaries
print("List of partitions of 4:")
partitions_list = list(partitions(4))
print(partitions_list)
print("\nAll elements are the same object:", partitions_list[0] is partitions_list[1])

# Show the recommended workaround
print("\nUsing the recommended workaround with .copy():")
partitions_list_copy = [p.copy() for p in partitions(4)]
print(partitions_list_copy)
print("\nAll elements are the same object:", partitions_list_copy[0] is partitions_list_copy[1])
