import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler

# Create sample data
X = pd.DataFrame(data=[[1.0, 2.0, 3.0, 4.0], [4, 2, 2, 5]],
                 columns=["a", "b", "c", "d"])
y = np.array([0, 1])

# Define features
categorical_features = []  # Empty list - this is the issue
numerical_features = ["a", "b", "c"]

# Create preprocessing pipeline
model_preprocessing = ("preprocessing",
                       ColumnTransformer([
                           ('categorical', 'passthrough', categorical_features),
                           ('numerical', Pipeline([("scaler", RobustScaler()),
                                                   ("imputer", SimpleImputer(strategy="median"))
                                                   ]), numerical_features),
                       ], remainder='drop'))

# Create full pipeline with pandas output
pipeline = Pipeline([model_preprocessing, ("classifier", None)]).set_output(transform="pandas")

# Try to fit the pipeline
try:
    # We don't need an actual classifier for this test
    # Just testing the preprocessing part
    pipeline.fit_transform(X)
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
