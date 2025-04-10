import numpy as np
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture

# Generate some sample data
np.random.seed(42)
X = np.random.randn(100, 2)

# Use KMeans (a clusterer)
kmeans = KMeans(n_clusters=3)
kmeans.fit(X)
print("KMeans attributes:")
print("- Has n_clusters parameter:", hasattr(kmeans, "n_clusters"))
print("- Has labels_ attribute after fit:", hasattr(kmeans, "labels_"))
print("- Has fit_predict method:", hasattr(kmeans, "fit_predict"))
kmeans_labels = kmeans.fit_predict(X)
print("- fit_predict returns labels:", kmeans_labels.shape)
print()

# Use GaussianMixture (a mixture model)
gmm = GaussianMixture(n_components=3)
gmm.fit(X)
print("GaussianMixture attributes:")
print("- Has n_components parameter:", hasattr(gmm, "n_components"))
print("- Has n_clusters parameter:", hasattr(gmm, "n_clusters"))
print("- Has labels_ attribute after fit:", hasattr(gmm, "labels_"))
print("- Has fit_predict method:", hasattr(gmm, "fit_predict"))

# Try to use fit_predict (will fail)
try:
    gmm_labels = gmm.fit_predict(X)
    print("- fit_predict returns labels:", gmm_labels.shape)
except AttributeError as e:
    print("- Error when calling fit_predict:", str(e))
print()

# We can get labels using predict method
gmm_labels = gmm.predict(X)
print("- predict returns labels:", gmm_labels.shape)
