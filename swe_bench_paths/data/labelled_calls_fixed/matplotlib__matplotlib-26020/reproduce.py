import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from mpl_toolkits.axes_grid1 import AxesGrid

# First, let's create a simple example that works with the default Axes class
fig = plt.figure(figsize=(6, 3))
grid = AxesGrid(fig, 111, nrows_ncols=(1, 1))
print("Default Axes class works fine")

# Now, let's create a mock GeoAxes class that mimics the behavior of cartopy's GeoAxes
# where axis is a method, not a property that returns a dict-like object
class MockGeoAxes(Axes):
    @property
    def axis(self):
        # Return a method instead of a dict-like object
        return self._get_axis
    
    def _get_axis(self, *args, **kwargs):
        # This is a method, not a dict-like object
        return super().axis(*args, **kwargs)

# Try to use our MockGeoAxes with AxesGrid
fig2 = plt.figure(figsize=(6, 3))
axes_class = (MockGeoAxes, {})
try:
    grid2 = AxesGrid(fig2, 111, nrows_ncols=(1, 1), axes_class=axes_class)
    print("MockGeoAxes works fine (unexpected)")
except Exception as e:
    print(f"Error with MockGeoAxes: {type(e).__name__}: {e}")

plt.close('all')
