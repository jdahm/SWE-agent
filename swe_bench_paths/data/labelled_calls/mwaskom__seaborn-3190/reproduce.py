import sys
import os

# Add the repository to the Python path
sys.path.insert(0, os.path.abspath('/testbed'))

import seaborn as sns
import seaborn.objects as so

# Reproduce the error
print("Attempting to create a plot with boolean color values...")
plot = so.Plot(["a", "b"], [1, 2], color=[True, False]).add(so.Bar())
print("Plot created successfully!")

# Try to render the plot to see if it works
print("Attempting to render the plot...")
fig = plot._plot()
print("Plot rendered successfully!")
