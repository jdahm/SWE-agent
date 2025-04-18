import matplotlib.pyplot as plt
import numpy as np

# Create a figure with two subplots that share the x-axis
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)

# Add some data
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x))
ax2.plot(x, np.cos(x))

# Define callback functions to track when xlim_changed is called
def on_xlim_changed_ax1(ax):
    print(f"xlim_changed callback called for ax1: {ax.get_xlim()}")

def on_xlim_changed_ax2(ax):
    print(f"xlim_changed callback called for ax2: {ax.get_xlim()}")

# Register the callbacks
ax1.callbacks.connect('xlim_changed', on_xlim_changed_ax1)
ax2.callbacks.connect('xlim_changed', on_xlim_changed_ax2)

# Change the x-limits on the first axis
print("Changing xlim on ax1:")
ax1.set_xlim(2, 8)

# Change the x-limits on the second axis
print("\nChanging xlim on ax2:")
ax2.set_xlim(1, 9)

plt.close(fig)  # Close the figure without displaying it
