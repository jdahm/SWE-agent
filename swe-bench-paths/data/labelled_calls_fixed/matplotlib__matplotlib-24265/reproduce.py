import matplotlib
import matplotlib.pyplot as plt
print(f"Matplotlib version: {matplotlib.__version__}")
print("Trying to access seaborn-colorblind style...")
try:
    the_rc = plt.style.library["seaborn-colorblind"]
    print("Success! Style found.")
except KeyError as e:
    print(f"Error: {e}")
    print("Available styles:", sorted(plt.style.library.keys()))
