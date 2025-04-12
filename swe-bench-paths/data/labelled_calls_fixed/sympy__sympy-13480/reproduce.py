from sympy import Symbol, coth, log, tan

x = Symbol('x')
e = coth(log(tan(x)))
print("Trying to evaluate e.subs(x, 2):")
try:
    result = e.subs(x, 2)
    print(f"Result: {result}")
except Exception as exc:
    print(f"Error: {type(exc).__name__}: {exc}")

# Try other values mentioned in the PR description
problematic_values = [2, 3, 5, 6, 8, 9, 11, 12, 13, 15, 18]
for val in problematic_values[:3]:  # Just try a few to avoid too much output
    print(f"\nTrying to evaluate e.subs(x, {val}):")
    try:
        result = e.subs(x, val)
        print(f"Result: {result}")
    except Exception as exc:
        print(f"Error: {type(exc).__name__}: {exc}")
