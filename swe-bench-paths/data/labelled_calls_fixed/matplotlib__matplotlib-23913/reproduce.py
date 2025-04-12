import matplotlib.pyplot as plt
import numpy as np

# Create some sample data
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# Create a figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# First subplot: old way (set_draggable after creation)
ax1.plot(x, y1, label='sin(x)')
ax1.plot(x, y2, label='cos(x)')
legend1 = ax1.legend(loc='upper right')
legend1.set_draggable(True)
ax1.set_title('Old way: legend.set_draggable(True)')

# Second subplot: new way (draggable parameter at creation)
ax2.plot(x, y1, label='sin(x)')
ax2.plot(x, y2, label='cos(x)')
legend2 = ax2.legend(loc='upper right', draggable=True)
ax2.set_title('New way: legend(..., draggable=True)')

plt.tight_layout()
plt.show()
