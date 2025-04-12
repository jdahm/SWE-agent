import numpy as np
from sklearn.decomposition import KernelPCA
from sklearn.datasets import make_blobs

# Create a simple dataset
X, _ = make_blobs(n_samples=100, n_features=10, random_state=42)

# Run KernelPCA multiple times with different eigen_solver and without fixed random_state
print("Using 'dense' eigen_solver:")
pca1 = KernelPCA(n_components=7, kernel='rbf', copy_X=False, n_jobs=-1, eigen_solver='dense')
transformed1 = pca1.fit_transform(X)
print(transformed1[0:1])
print()

print("Using 'arpack' eigen_solver:")
pca2 = KernelPCA(n_components=7, kernel='rbf', copy_X=False, n_jobs=-1, eigen_solver='arpack')
transformed2 = pca2.fit_transform(X)
print(transformed2[0:1])
print()

print("Using 'arpack' eigen_solver with different random_state:")
pca3 = KernelPCA(n_components=7, kernel='rbf', copy_X=False, n_jobs=-1, eigen_solver='arpack', random_state=42)
transformed3 = pca3.fit_transform(X)
print(transformed3[0:1])
print()

# Compare the absolute values
print("Comparing absolute values of the first and second run:")
print(np.allclose(np.abs(transformed1[0]), np.abs(transformed2[0])))

print("Comparing absolute values of the first and third run:")
print(np.allclose(np.abs(transformed1[0]), np.abs(transformed3[0])))
