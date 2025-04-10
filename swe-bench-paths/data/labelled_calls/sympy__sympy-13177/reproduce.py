from sympy import symbols, Mod, S

# Test with symbolic x
x = symbols('x')
print("Symbolic x:")
print(f"Mod(x**2, x) = {Mod(x**2, x)}")

# Test with a non-integer value
x_float = S(1.5)
print("\nWith x = 1.5:")
print(f"x**2 = {x_float**2}")
print(f"x**2 % x = {x_float**2 % x_float}")
print(f"Mod(x**2, x) = {Mod(x_float**2, x_float)}")

# Test with integer value
x_int = S(2)
print("\nWith x = 2:")
print(f"x**2 = {x_int**2}")
print(f"x**2 % x = {x_int**2 % x_int}")
print(f"Mod(x**2, x) = {Mod(x_int**2, x_int)}")

# Test with another non-integer value
x_float2 = S(3.7)
print("\nWith x = 3.7:")
print(f"x**2 = {x_float2**2}")
print(f"x**2 % x = {x_float2**2 % x_float2}")
print(f"Mod(x**2, x) = {Mod(x_float2**2, x_float2)}")

# Test with symbolic expression
print("\nWith symbolic expression:")
y = symbols('y', real=True, positive=True)
print(f"Mod(y**2, y) = {Mod(y**2, y)}")

# Test with assumptions
print("\nWith assumptions:")
z = symbols('z', integer=True, positive=True)
print(f"Mod(z**2, z) = {Mod(z**2, z)}")
