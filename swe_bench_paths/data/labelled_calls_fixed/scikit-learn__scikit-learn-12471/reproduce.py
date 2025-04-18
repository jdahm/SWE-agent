import numpy as np
from sklearn.preprocessing import OneHotEncoder


# It needs to be numpy arrays, the error does not appear 
# is you have lists of lists because it gets treated like an array of objects.
train = np.array(['22', '333', '4444', '11111111']).reshape((-1, 1))
test = np.array(['55555', '22']).reshape((-1, 1))

ohe = OneHotEncoder(dtype=bool, handle_unknown='ignore')

ohe.fit(train)
print("Categories:", ohe.categories_)
enc_test = ohe.transform(test)
print("Transformed test data:", enc_test.toarray())
