from sklearn.utils.validation import check_array
import pandas as pd
import warnings

# Enable all warnings to be displayed
warnings.filterwarnings('"'"'always'"'"')

# Create a DataFrame with object dtype as mentioned in the PR description
df = pd.DataFrame([[1, 2, 3], [2, 3, 4]], dtype=object)

# Call check_array with warn_on_dtype=True
print("Calling check_array with warn_on_dtype=True on a DataFrame with dtype=object")
checked = check_array(df, warn_on_dtype=True)

print("\nDataFrame dtype:", df.dtypes[0])
print("Converted array dtype:", checked.dtype)
