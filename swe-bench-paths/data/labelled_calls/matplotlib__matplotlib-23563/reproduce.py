import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib
import sys
from mpl_toolkits.mplot3d.art3d import Line3D
from matplotlib import lines


print(f"Matplotlib version: {matplotlib.__version__}")

# Let's directly test the Line3D class and its draw method
# Create a simple test case that reproduces the issue

# Create a figure with a 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Create a Line3D object
xs = np.array([0, 1])
ys = np.array([0, 1])
zs = np.array([0, 1])
line = Line3D(xs, ys, zs, color='red')
ax.add_line(line)

# Save the figure
plt.savefig('normal_line3d.png')
plt.close(fig)

# Now let's create a corrupted Line3D object (missing _verts3d)
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Create a Line3D object but don't initialize _verts3d
line = lines.Line2D([], [], color='blue')
line.__class__ = Line3D  # Convert to Line3D without proper initialization

# Add it to the axes
ax.add_line(line)

try:
    # Try to save the figure, which will trigger the draw method
    plt.savefig('corrupted_line3d.png')
except Exception as e:
    print(f"Error with corrupted Line3D: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc(file=sys.stdout)
finally:
    plt.close(fig)

# Let's create a more realistic test case that simulates what happens in the user's code
# First, create a normal 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot a line with normal data
line, = ax.plot([0, 1], [0, 1], [0, 1], 'r-')
plt.savefig('normal_plot.png')
plt.close(fig)

# Now try with a 2D array that would cause an error
try:
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    
    # This will cause an error in the plot function
    x_array_2d = np.array([[1, 2], [3, 4]])
    ax.plot([x_array_2d[0], 1], [0, 1], [0, 1], 'r-')
    
except Exception as e:
    print(f"Error with 2D array in plot: {type(e).__name__}: {e}")

# Now let's manually corrupt a Line3D object and try to draw it
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Create a Line3D object
line = Line3D([0, 1], [0, 1], [0, 1], color='red')
ax.add_line(line)

# Corrupt the line by removing its _verts3d attribute
if hasattr(line, '_verts3d'):
    delattr(line, '_verts3d')

try:
    # Try to save the figure, which will trigger the draw method
    plt.savefig('manually_corrupted.png')
except Exception as e:
    print(f"Error with manually corrupted Line3D: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc(file=sys.stdout)
finally:
    plt.close(fig)
