import numpy as np
from sklearn.feature_selection.mutual_info_ import _estimate_mi

# Create sample data
X = np.random.rand(100, 5)
y = np.random.rand(100)

# Test with discrete_features as an array of indices
discrete_features = np.array([0, 2])  # Indices of discrete features
print("Testing with discrete_features as array of indices:")
try:
    result = _estimate_mi(X, y, discrete_features=discrete_features)
    print("Success!")
except Exception as e:
    print(f"Error: {e}")

# Test with discrete_features as a boolean mask
discrete_mask = np.array([True, False, True, False, False])  # Boolean mask
print("\nTesting with discrete_features as boolean mask:")
try:
    result = _estimate_mi(X, y, discrete_features=discrete_mask)
    print("Success!")
except Exception as e:
    print(f"Error: {e}")

# Test with discrete_features as 'auto' (default)
print("\nTesting with discrete_features='auto':")
try:
    result = _estimate_mi(X, y, discrete_features='auto')
    print("Success!")
except Exception as e:
    print(f"Error: {e}")
