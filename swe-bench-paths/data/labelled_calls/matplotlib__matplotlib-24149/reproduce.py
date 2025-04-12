import numpy as np
import matplotlib.pyplot as plt

# Create a figure and axes
f, ax = plt.subplots()

# Try to create a bar plot with NaN values
ax.bar([np.nan], [np.nan])

# Show the plot
plt.show()
