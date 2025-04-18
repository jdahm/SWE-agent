from sklearn.mixture import GaussianMixture
import numpy as np
from sklearn.utils.testing import assert_array_equal

# Set a random seed for reproducibility
np.random.seed(42)

# Generate random data
X = np.random.randn(1000, 5)

print('no n_init')
gm = GaussianMixture(n_components=5)
c1 = gm.fit_predict(X)
c2 = gm.predict(X)
assert_array_equal(c1, c2)
print('Passed: c1 and c2 are equal')

print('\nn_init=5')
gm = GaussianMixture(n_components=5, n_init=5)
c1 = gm.fit_predict(X)
c2 = gm.predict(X)
try:
    assert_array_equal(c1, c2)
    print('Passed: c1 and c2 are equal')
except AssertionError as e:
    print('Failed: c1 and c2 are different')
    print(f'Mismatch percentage: {np.mean(c1 != c2) * 100:.1f}%')
