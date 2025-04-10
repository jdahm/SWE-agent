import sys
import numpy as np
import sklearn
from sklearn.linear_model import LogisticRegressionCV

print("Python version:", sys.version)
print("NumPy version:", np.__version__)
print("scikit-learn version:", sklearn.__version__)

# Set random seed for reproducibility
np.random.seed(29)

# Generate synthetic data
X = np.random.normal(size=(1000, 3))
beta = np.random.normal(size=3)
intercept = np.random.normal(size=None)
y = np.sign(intercept + X @ beta)

# Try to fit LogisticRegressionCV with refit=False
print("\nFitting LogisticRegressionCV with refit=False...")
try:
    model = LogisticRegressionCV(
        cv=5,
        solver='saga',  # same error with 'liblinear'
        tol=1e-2,
        refit=False).fit(X, y)
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
