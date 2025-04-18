import numpy as np
from sklearn import set_config
from sklearn.calibration import CalibratedClassifierCV
from sklearn.linear_model import SGDClassifier

# Set pandas output mode
set_config(transform_output="pandas")

# Create a model with isotonic calibration
model = CalibratedClassifierCV(SGDClassifier(), method='isotonic')

# Fit the model
X = np.arange(90).reshape(30, -1)
y = np.arange(30) % 2
model.fit(X, y)

# Try to predict - this should fail with the current implementation
try:
    predictions = model.predict(X)
    print("Success! Predictions:", predictions[:5])
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
