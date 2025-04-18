import xarray as xr
import numpy as np

# Create two datasets with different variables
ds1 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
        "pressure": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
    },
    coords={
        "time": np.array([1, 2, 3]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

ds2 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
        "humidity": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Different variable
    },
    coords={
        "time": np.array([4, 5]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

print("Dataset 1:")
print(ds1)
print("\nDataset 2:")
print(ds2)

try:
    # Try to concatenate the datasets along the time dimension
    print("\nAttempting to concatenate datasets...")
    combined = xr.concat([ds1, ds2], dim="time")
    print("\nCombined dataset:")
    print(combined)
except Exception as e:
    print(f"\nError: {e}")

# Show how it currently needs to be done manually
print("\nWorkaround 1: Adding missing variables with NaN values")
ds1_with_humidity = ds1.copy()
ds1_with_humidity["humidity"] = xr.full_like(ds1["temperature"], np.nan)

ds2_with_pressure = ds2.copy()
ds2_with_pressure["pressure"] = xr.full_like(ds2["temperature"], np.nan)

combined_manual = xr.concat([ds1_with_humidity, ds2_with_pressure], dim="time")
print(combined_manual)

# Another workaround is to drop the mismatched variables
print("\nWorkaround 2: Dropping mismatched variables")
combined_drop = xr.concat([ds1[["temperature"]], ds2[["temperature"]]], dim="time")
print(combined_drop)

print("\nDesired behavior: Automatically handle missing variables (like pandas)")
# This is what we want to implement
