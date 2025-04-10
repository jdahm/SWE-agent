from sklearn.neighbors import NearestNeighbors
from sklearn.datasets import make_blobs

# Create sample data
X, y = make_blobs()

# Create NearestNeighbors with float n_neighbors
neighbors = NearestNeighbors(n_neighbors=3.)
neighbors.fit(X)

# This will cause the error
neighbors.kneighbors(X)

# Also test the case mentioned in the PR description
neighbors.kneighbors(X, n_neighbors=3.)
