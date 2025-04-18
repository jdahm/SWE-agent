import xarray as xr
import numpy as np

# Create a dataset similar to the one in the PR description
ds = xr.Dataset(
    {"foo": (("x", "y"), np.random.rand(4, 3))},
    coords={"x": [10, 20, 30, 40], "letters": ("x", list("abba"))},
)

# Get the groupby object
gb = ds.groupby("letters")

# Print the representation
print("Representation:")
print(repr(gb))

# Print the string conversion to clearly see the trailing whitespace
print("\nString conversion:")
print(repr(str(gb)))
