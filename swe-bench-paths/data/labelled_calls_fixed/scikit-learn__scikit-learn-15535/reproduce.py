from sklearn.metrics.cluster import mutual_info_score
import numpy as np

print("Test 1: With .astype(object)")
try:
    x = np.random.choice(['a', 'b'], size=20).astype(object)
    result = mutual_info_score(x, x)
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")

print("\nTest 2: Without .astype(object)")
try:
    x = np.random.choice(['a', 'b'], size=20)
    result = mutual_info_score(x, x)
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")
