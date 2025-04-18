import numpy as np
import scipy.sparse
from sklearn.svm import SVR

# Create the training data
x_train = np.array([[0, 1, 0, 0],
                    [0, 0, 0, 1],
                    [0, 0, 1, 0],
                    [0, 0, 0, 1]])
y_train = np.array([0.04, 0.04, 0.10, 0.16])

# Create the model with the parameters from the PR description
model = SVR(C=316.227766017, cache_size=200, coef0=0.0, degree=3, epsilon=0.1,
            gamma=1.0, kernel='linear', max_iter=15000,
            shrinking=True, tol=0.001, verbose=False)

# This works fine with dense data
print("Fitting with dense data...")
model.fit(x_train, y_train)
print("Done!")

# Convert to sparse format
print("Converting to sparse format...")
x_train_sparse = scipy.sparse.csr_matrix(x_train)

# This should fail with ZeroDivisionError
print("Fitting with sparse data...")
model.fit(x_train_sparse, y_train)
print("Done!")
