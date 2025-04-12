import pandas as pd
import pytest
from sklearn.utils.multiclass import unique_labels

print("Testing with nullable pandas dtypes...")
for dtype in ["Int64", "Float64", "boolean"]:
    print(f"\nTesting with dtype: {dtype}")
    y_true = pd.Series([1, 0, 0, 1, 0, 1, 1, 0, 1], dtype=dtype)
    y_predicted = pd.Series([0, 0, 1, 1, 0, 1, 1, 1, 1], dtype="int64")
    
    print(f"y_true dtype: {y_true.dtype}")
    print(f"y_predicted dtype: {y_predicted.dtype}")
    
    try:
        result = unique_labels(y_true, y_predicted)
        print(f"Success! Result: {result}")
    except Exception as e:
        print(f"Error: {e}")

print("\nTesting with standard pandas dtypes...")
for dtype in ["int64", "float64", "bool"]:
    print(f"\nTesting with dtype: {dtype}")
    y_true = pd.Series([1, 0, 0, 1, 0, 1, 1, 0, 1], dtype=dtype)
    y_predicted = pd.Series([0, 0, 1, 1, 0, 1, 1, 1, 1], dtype="int64")
    
    print(f"y_true dtype: {y_true.dtype}")
    print(f"y_predicted dtype: {y_predicted.dtype}")
    
    try:
        result = unique_labels(y_true, y_predicted)
        print(f"Success! Result: {result}")
    except Exception as e:
        print(f"Error: {e}")
