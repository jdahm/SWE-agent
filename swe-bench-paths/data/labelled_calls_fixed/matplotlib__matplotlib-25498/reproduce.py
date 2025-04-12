import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import numpy as np

img = 10**np.random.normal(1, 1, size=(50, 50))

fig, ax = plt.subplots(1, 1)
plot = ax.imshow(img, cmap='gray')
cb = fig.colorbar(plot, ax=ax)
plot.norm = LogNorm()
print("Before update_normal")
cb.update_normal(plot)  # no effect
print("After update_normal")
print("Before update_bruteforce")
cb.update_bruteforce(plot)  # throws ZeroDivisionError
print("After update_bruteforce")
plt.show()
