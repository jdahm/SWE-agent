from sympy.physics.units import milli, W, V
from sympy.physics.units.prefixes import kilo

print("Testing milli * W:")
print(f"milli * W = {milli * W}")
print(f"W * milli = {W * milli}")
print(f"milli * W == 1: {milli * W == 1}")

print("\nTesting milli * V:")
print(f"milli * V = {milli * V}")
print(f"V * milli = {V * milli}")
print(f"milli * V == 1: {milli * V == 1}")

print("\nTesting kilo * W:")
print(f"kilo * W = {kilo * W}")
print(f"W * kilo = {W * kilo}")
print(f"kilo * W == 1: {kilo * W == 1}")
