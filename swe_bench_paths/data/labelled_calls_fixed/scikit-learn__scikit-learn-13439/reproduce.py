from sklearn import svm
from sklearn.datasets import samples_generator
from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import f_regression
from sklearn.pipeline import Pipeline

# generate some data to play with
X, y = samples_generator.make_classification(
    n_informative=5, n_redundant=0, random_state=42)

anova_filter = SelectKBest(f_regression, k=5)
clf = svm.SVC(kernel='linear')
pipe = Pipeline([('anova', anova_filter), ('svc', clf)])

try:
    print("Length of pipeline:", len(pipe))
except Exception as e:
    print(f"Error when trying to get length of pipeline: {e}")

try:
    print("Slicing pipeline with len(pipe):", pipe[:len(pipe)])
except Exception as e:
    print(f"Error when trying to slice pipeline with len(pipe): {e}")
