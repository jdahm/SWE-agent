import numpy as np
from sklearn import linear_model as lm

# test database
n = 100
x = np.random.randn(n, 30)
y = np.random.normal(size=n)

# Try to use RidgeClassifierCV with store_cv_values=True
try:
    rr = lm.RidgeClassifierCV(alphas=np.arange(0.1, 1000, 0.1), normalize=True, 
                             store_cv_values=True).fit(x, y)
    print("Success! store_cv_values parameter is accepted.")
    print("cv_values_ attribute exists:", hasattr(rr, "cv_values_"))
except TypeError as e:
    print("Error:", e)
