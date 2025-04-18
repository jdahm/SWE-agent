import inspect
from sympy import lambdify

# Test case with a single element tuple
print("Single element tuple:")
print(inspect.getsource(lambdify([], tuple([1]))))

# Test case with multiple elements tuple
print("\nMultiple elements tuple:")
print(inspect.getsource(lambdify([], tuple([1, 2]))))
