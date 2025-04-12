import numpy as np
import xarray as xr
import dask.array as da

# Create a chunked DataArray
foo = xr.DataArray(np.random.randn(3, 3), dims=("x", "y")).chunk()
print("foo is chunked:", isinstance(foo.data, da.Array))

# Create a Dataset with the chunked DataArray
ds = xr.Dataset({"foo": foo, "bar": ("x", [1, 2, 3])})
print("foo in ds is chunked:", isinstance(ds.foo.data, da.Array))

# Create an update dictionary
update_dict = {"foo": (("x", "y"), ds.foo[1:, :]), "bar": ("x", ds.bar[1:])}
print("foo in update_dict is chunked:", isinstance(update_dict["foo"][1].data, da.Array))

# Update the dataset
ds.update(update_dict)
print("foo in ds after update is chunked:", isinstance(ds.foo.data, da.Array))
