import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, VotingClassifier

# Reproduce the error described in the PR
X, y = load_iris(return_X_y=True)
voter = VotingClassifier(
    estimators=[('lr', LogisticRegression()),
                ('rf', RandomForestClassifier())]
)
print("Fitting with all estimators...")
voter.fit(X, y, sample_weight=np.ones(y.shape))
print("First fit successful!")

print("\nSetting 'lr' estimator to None...")
voter.set_params(lr=None)
print("Trying to fit with one None estimator...")
try:
    voter.fit(X, y, sample_weight=np.ones(y.shape))
    print("Second fit successful! (This should not happen with the current code)")
except Exception as e:
    print(f"Error occurred as expected: {type(e).__name__}: {e}")
