import numpy as np
import pandas as pd
import seaborn as sns

# Set random seed for reproducibility
np.random.seed(42)

# Create a MultiIndex DataFrame
data = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
}
df = pd.DataFrame(data)

# Try to create a pairplot
print("Attempting to create pairplot with MultiIndex DataFrame...")
try:
    sns.pairplot(df)
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test the workaround mentioned in the PR
print("\nTesting workaround (flattening columns)...")
df_flat = df.copy()
df_flat.columns = ["".join(column) for column in df_flat.columns]
try:
    sns.pairplot(df_flat)
    print("Workaround successful!")
except Exception as e:
    print(f"Error with workaround: {type(e).__name__}: {e}")
