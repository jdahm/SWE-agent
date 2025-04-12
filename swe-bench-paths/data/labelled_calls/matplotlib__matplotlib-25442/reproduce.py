import os
os.system("pip install mplcursors")

import numpy as np
import matplotlib.pyplot as plt
import mplcursors as mpl
import matplotlib.offsetbox

# Simulate the issue by setting ref_artist to None after a few clicks
original_check_still_parented = matplotlib.offsetbox.DraggableBase._check_still_parented

def simulate_error(self):
    # After a few calls, make ref_artist None to simulate the issue
    simulate_error.counter += 1
    print(f"Check still parented called {simulate_error.counter} times")
    if simulate_error.counter > 3:
        print("Setting ref_artist to None to simulate the issue")
        self.ref_artist = None
        return original_check_still_parented(self)
    return original_check_still_parented(self)

simulate_error.counter = 0
matplotlib.offsetbox.DraggableBase._check_still_parented = simulate_error

x = np.arange(1, 11)    
y1 = x

plt.scatter(x, y1)

mpl.cursor()
plt.show()

print("Script completed without errors!")
