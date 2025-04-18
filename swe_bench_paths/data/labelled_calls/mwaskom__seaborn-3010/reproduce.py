import sys
import os

# Add the testbed directory to the path
sys.path.insert(0, '/testbed')

# Import seaborn objects
import seaborn.objects as so

# Reproduce the error
print("Attempting to create a plot with None values in the data...")
try:
    plot = so.Plot([1, 2, 3, None, 4], [1, 2, 3, 4, 5]).add(so.Line(), so.PolyFit())
    plot.plot()
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
