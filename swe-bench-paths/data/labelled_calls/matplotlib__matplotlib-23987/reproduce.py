import matplotlib.pyplot as plt
import numpy as np

# Create some sample data
a = np.linspace(0, 2*np.pi, 100)
b = np.sin(a)
c = np.cos(a)

# Create a figure with constrained_layout=False
fig, ax = plt.subplots(1, 2, figsize=(8, 2), constrained_layout=False)
ax[0].plot(a, b)
ax[1].plot(a, c)

# This should not produce a warning if constrained_layout=False
plt.subplots_adjust(wspace=0)

plt.savefig('test_output.png')
