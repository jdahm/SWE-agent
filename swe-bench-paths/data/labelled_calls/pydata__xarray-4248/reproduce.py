import xarray as xr
import numpy as np

# Create a sample dataset with units in the attributes
time = np.array(['2020-01-01', '2020-01-02', '2020-01-03'], dtype='datetime64')
x = np.linspace(0, 100, 988)
y = np.linspace(0, 100, 822)

# Create random data
rainfall = np.random.rand(3, 822, 988).astype('float32')
max_temp = np.random.rand(3, 822, 988).astype('float32')

# Create the dataset
ds = xr.Dataset(
    data_vars={
        'rainfall': (['time', 'y', 'x'], rainfall, {'units': 'mm'}),
        'max_temp': (['time', 'y', 'x'], max_temp, {'units': 'deg C'})
    },
    coords={
        'x': ('x', x, {'units': 'metres'}),
        'y': ('y', y, {'units': 'metres'}),
        'time': ('time', time)
    }
)

# Print the dataset
print(ds)
