import numpy as np
import xarray as xr

# Create a simple DataArray with a single dimension
arr = xr.DataArray(
    np.arange(3),
    coords=[("x", [0, 1, 2])],
)

# Create a Dataset with two variables using the same DataArray
data = xr.Dataset({"a": arr, "b": arr})

print("Original dataset:")
print(data)

# Stack the dataset into a DataArray
stacked = data.to_stacked_array('y', sample_dims=['x'])
print("\nStacked array:")
print(stacked)

try:
    # Try to unstack back to a dataset
    unstacked = stacked.to_unstacked_dataset('y')
    print("\nUnstacked dataset:")
    print(unstacked)
    print("\nRoundtrip successful!")
except Exception as e:
    print(f"\nError during unstacking: {e}")
