# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-13779

## Problem Statement
```
Voting estimator will fail at fit if weights are passed and an estimator is None
Because we don't check for an estimator to be `None` in `sample_weight` support, `fit` is failing`.

```python
    X, y = load_iris(return_X_y=True)
    voter = VotingClassifier(
        estimators=[('lr', LogisticRegression()),
                    ('rf', RandomForestClassifier())]
    )
    voter.fit(X, y, sample_weight=np.ones(y.shape))
    voter.set_params(lr=None)
    voter.fit(X, y, sample_weight=np.ones(y.shape))
```

```
AttributeError: 'NoneType' object has no attribute 'fit'
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | grep -E "voting|ensemble" | sort
```

### OBSERVATION
```
/testbed/examples/ensemble/plot_adaboost_hastie_10_2.py
/testbed/examples/ensemble/plot_adaboost_multiclass.py
/testbed/examples/ensemble/plot_adaboost_regression.py
/testbed/examples/ensemble/plot_adaboost_twoclass.py
/testbed/examples/ensemble/plot_bias_variance.py
/testbed/examples/ensemble/plot_ensemble_oob.py
/testbed/examples/ensemble/plot_feature_transformation.py
/testbed/examples/ensemble/plot_forest_importances.py
/testbed/examples/ensemble/plot_forest_importances_faces.py
/testbed/examples/ensemble/plot_forest_iris.py
/testbed/examples/ensemble/plot_gradient_boosting_early_stopping.py
/testbed/examples/ensemble/plot_gradient_boosting_oob.py
/testbed/examples/ensemble/plot_gradient_boosting_quantile.py
/testbed/examples/ensemble/plot_gradient_boosting_regression.py
/testbed/examples/ensemble/plot_gradient_boosting_regularization.py
/testbed/examples/ensemble/plot_isolation_forest.py
/testbed/examples/ensemble/plot_random_forest_embedding.py
/testbed/examples/ensemble/plot_random_forest_regression_multioutput.py
/testbed/examples/ensemble/plot_voting_decision_regions.py
/testbed/examples/ensemble/plot_voting_probas.py
/testbed/examples/ensemble/plot_voting_regressor.py
/testbed/sklearn/ensemble/__init__.py
/testbed/sklearn/ensemble/_gb_losses.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/__init__.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/binning.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/gradient_boosting.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/grower.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/loss.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/predictor.py
/testbed/sklearn/ensemble/bagging.py
/testbed/sklearn/ensemble/base.py
/testbed/sklearn/ensemble/forest.py
/testbed/sklearn/ensemble/gradient_boosting.py
/testbed/sklearn/ensemble/iforest.py
/testbed/sklearn/ensemble/partial_dependence.py
/testbed/sklearn/ensemble/setup.py
/testbed/sklearn/ensemble/tests/__init__.py
/testbed/sklearn/ensemble/voting.py
/testbed/sklearn/ensemble/weight_boosting.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to focus on the `VotingClassifier` class, which is likely in the `voting.py` file. Let's examine this file first:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/voting.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 Soft Voting/Majority Rule classifier and Voting regressor.
     3 
     4 This module contains:
     5  - A Soft Voting/Majority Rule classifier for classification estimators.
     6  - A Voting regressor for regression estimators.
     7 """
     8 
     9 # Authors: Sebastian Raschka <se.raschka@gmail.com>,
    10 #          Gilles Louppe <g.louppe@gmail.com>,
    11 #          Ramil Nugmanov <stsouko@live.ru>
    12 #          Mohamed Ali Jamaoui <m.ali.jamaoui@gmail.com>
    13 #
    14 # License: BSD 3 clause
    15 
    16 import numpy as np
    17 from abc import abstractmethod
    18 
    19 from ..base import ClassifierMixin
    20 from ..base import RegressorMixin
    21 from ..base import TransformerMixin
    22 from ..base import clone
    23 from ..preprocessing import LabelEncoder
    24 from ..utils._joblib import Parallel, delayed
    25 from ..utils.validation import has_fit_parameter, check_is_fitted
    26 from ..utils.metaestimators import _BaseComposition
    27 from ..utils import Bunch
    28 
    29 
    30 def _parallel_fit_estimator(estimator, X, y, sample_weight=None):
    31 ... eliding lines 31-36 ...
    37 
    38 
    39 class _BaseVoting(_BaseComposition, TransformerMixin):
    40     """Base class for voting.
    41 
    42     Warning: This class should not be used directly. Use derived classes
    43     instead.
    44     """
    45     _required_parameters = ['estimators']
    46 
    47     @property
    48     def named_estimators(self):
    49         return Bunch(**dict(self.estimators))
    50 
    51     @property
    52     def _weights_not_none(self):
    53         """Get the weights of not `None` estimators"""
    54         if self.weights is None:
    55             return None
    56         return [w for est, w in zip(self.estimators,
    57                                     self.weights) if est[1] is not None]
    58 
    59     def _predict(self, X):
    60         """Collect results from clf.predict calls. """
    61         return np.asarray([clf.predict(X) for clf in self.estimators_]).T
    62 
    63     @abstractmethod
    64     def fit(self, X, y, sample_weight=None):
    65 ... eliding lines 65-101 ...
   102 
   103     def set_params(self, **params):
   104 ... eliding lines 104-124 ...
   125 
   126     def get_params(self, deep=True):
   127 ... eliding lines 127-135 ...
   136 
   137 
   138 class VotingClassifier(_BaseVoting, ClassifierMixin):
   139     """Soft Voting/Majority Rule classifier for unfitted estimators.
   140 
   141     .. versionadded:: 0.17
   142 
   143     Read more in the :ref:`User Guide <voting_classifier>`.
   144 
   145     Parameters
   146     ----------
   147     estimators : list of (string, estimator) tuples
   148         Invoking the ``fit`` method on the ``VotingClassifier`` will fit clones
   149         of those original estimators that will be stored in the class attribute
   150         ``self.estimators_``. An estimator can be set to `None` using
   151         ``set_params``.
   152 
   153     voting : str, {'hard', 'soft'} (default='hard')
   154         If 'hard', uses predicted class labels for majority rule voting.
   155         Else if 'soft', predicts the class label based on the argmax of
   156         the sums of the predicted probabilities, which is recommended for
   157         an ensemble of well-calibrated classifiers.
   158 
   159     weights : array-like, shape (n_classifiers,), optional (default=`None`)
   160         Sequence of weights (`float` or `int`) to weight the occurrences of
   161         predicted class labels (`hard` voting) or class probabilities
   162         before averaging (`soft` voting). Uses uniform weights if `None`.
   163 
   164     n_jobs : int or None, optional (default=None)
   165         The number of jobs to run in parallel for ``fit``.
   166         ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
   167         ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
   168         for more details.
   169 
   170     flatten_transform : bool, optional (default=True)
   171         Affects shape of transform output only when voting='soft'
   172         If voting='soft' and flatten_transform=True, transform method returns
   173         matrix with shape (n_samples, n_classifiers * n_classes). If
   174         flatten_transform=False, it returns
   175         (n_classifiers, n_samples, n_classes).
   176 
   177     Attributes
   178     ----------
   179     estimators_ : list of classifiers
   180         The collection of fitted sub-estimators as defined in ``estimators``
   181         that are not `None`.
   182 
   183     named_estimators_ : Bunch object, a dictionary with attribute access
   184         Attribute to access any fitted sub-estimators by name.
   185 
   186         .. versionadded:: 0.20
   187 
   188     classes_ : array-like, shape (n_predictions,)
   189         The classes labels.
   190 
   191     Examples
   192     --------
   193     >>> import numpy as np
   194     >>> from sklearn.linear_model import LogisticRegression
   195     >>> from sklearn.naive_bayes import GaussianNB
   196     >>> from sklearn.ensemble import RandomForestClassifier, VotingClassifier
   197     >>> clf1 = LogisticRegression(solver='lbfgs', multi_class='multinomial',
   198     ...                           random_state=1)
   199     >>> clf2 = RandomForestClassifier(n_estimators=50, random_state=1)
   200     >>> clf3 = GaussianNB()
   201     >>> X = np.array([[-1, -1], [-2, -1], [-3, -2], [1, 1], [2, 1], [3, 2]])
   202     >>> y = np.array([1, 1, 1, 2, 2, 2])
   203     >>> eclf1 = VotingClassifier(estimators=[
   204     ...         ('lr', clf1), ('rf', clf2), ('gnb', clf3)], voting='hard')
   205     >>> eclf1 = eclf1.fit(X, y)
   206     >>> print(eclf1.predict(X))
   207     [1 1 1 2 2 2]
   208     >>> np.array_equal(eclf1.named_estimators_.lr.predict(X),
   209     ...                eclf1.named_estimators_['lr'].predict(X))
   210     True
   211     >>> eclf2 = VotingClassifier(estimators=[
   212     ...         ('lr', clf1), ('rf', clf2), ('gnb', clf3)],
   213     ...         voting='soft')
   214     >>> eclf2 = eclf2.fit(X, y)
   215     >>> print(eclf2.predict(X))
   216     [1 1 1 2 2 2]
   217     >>> eclf3 = VotingClassifier(estimators=[
   218     ...        ('lr', clf1), ('rf', clf2), ('gnb', clf3)],
   219     ...        voting='soft', weights=[2,1,1],
   220     ...        flatten_transform=True)
   221     >>> eclf3 = eclf3.fit(X, y)
   222     >>> print(eclf3.predict(X))
   223     [1 1 1 2 2 2]
   224     >>> print(eclf3.transform(X).shape)
   225     (6, 6)
   226 
   227     See also
   228     --------
   229     VotingRegressor: Prediction voting regressor.
   230     """
   231 
   232     def __init__(self, estimators, voting='hard', weights=None, n_jobs=None,
   233                  flatten_transform=True):
   234         self.estimators = estimators
   235         self.voting = voting
   236         self.weights = weights
   237         self.n_jobs = n_jobs
   238         self.flatten_transform = flatten_transform
   239 
   240     def fit(self, X, y, sample_weight=None):
   241 ... eliding lines 241-273 ...
   274 
   275     def predict(self, X):
   276 ... eliding lines 276-302 ...
   303 
   304     def _collect_probas(self, X):
   305         """Collect results from clf.predict calls. """
   306         return np.asarray([clf.predict_proba(X) for clf in self.estimators_])
   307 
   308     def _predict_proba(self, X):
   309 ... eliding lines 309-316 ...
   317 
   318     @property
   319     def predict_proba(self):
   320 ... eliding lines 320-332 ...
   333 
   334     def transform(self, X):
   335 ... eliding lines 335-365 ...
   366 
   367 
   368 class VotingRegressor(_BaseVoting, RegressorMixin):
   369     """Prediction voting regressor for unfitted estimators.
   370 
   371     .. versionadded:: 0.21
   372 
   373     A voting regressor is an ensemble meta-estimator that fits base
   374     regressors each on the whole dataset. It, then, averages the individual
   375     predictions to form a final prediction.
   376 
   377     Read more in the :ref:`User Guide <voting_regressor>`.
   378 
   379     Parameters
   380     ----------
   381     estimators : list of (string, estimator) tuples
   382         Invoking the ``fit`` method on the ``VotingRegressor`` will fit
   383         clones of those original estimators that will be stored in the class
   384         attribute ``self.estimators_``. An estimator can be set to `None`
   385         using ``set_params``.
   386 
   387     weights : array-like, shape (n_regressors,), optional (default=`None`)
   388         Sequence of weights (`float` or `int`) to weight the occurrences of
   389         predicted values before averaging. Uses uniform weights if `None`.
   390 
   391     n_jobs : int or None, optional (default=None)
   392         The number of jobs to run in parallel for ``fit``.
   393         ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
   394         ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
   395         for more details.
   396 
   397     Attributes
   398     ----------
   399     estimators_ : list of regressors
   400         The collection of fitted sub-estimators as defined in ``estimators``
   401         that are not `None`.
   402 
   403     named_estimators_ : Bunch object, a dictionary with attribute access
   404         Attribute to access any fitted sub-estimators by name.
   405 
   406     Examples
   407     --------
   408     >>> import numpy as np
   409     >>> from sklearn.linear_model import LinearRegression
   410     >>> from sklearn.ensemble import RandomForestRegressor
   411     >>> from sklearn.ensemble import VotingRegressor
   412     >>> r1 = LinearRegression()
   413     >>> r2 = RandomForestRegressor(n_estimators=10, random_state=1)
   414     >>> X = np.array([[1, 1], [2, 4], [3, 9], [4, 16], [5, 25], [6, 36]])
   415     >>> y = np.array([2, 6, 12, 20, 30, 42])
   416     >>> er = VotingRegressor([('lr', r1), ('rf', r2)])
   417     >>> print(er.fit(X, y).predict(X))
   418     [ 3.3  5.7 11.8 19.7 28.  40.3]
   419 
   420     See also
   421     --------
   422     VotingClassifier: Soft Voting/Majority Rule classifier.
   423     """
   424 
   425     def __init__(self, estimators, weights=None, n_jobs=None):
   426         self.estimators = estimators
   427         self.weights = weights
   428         self.n_jobs = n_jobs
   429 
   430     def fit(self, X, y, sample_weight=None):
   431 ... eliding lines 431-451 ...
   452 
   453     def predict(self, X):
   454 ... eliding lines 454-471 ...
   472 
   473     def transform(self, X):
   474 ... eliding lines 474-488 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the `fit` method of the `VotingClassifier` class:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/voting.py --view_range 240 273
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/voting.py:
   240	    def fit(self, X, y, sample_weight=None):
   241	        """ Fit the estimators.
   242	
   243	        Parameters
   244	        ----------
   245	        X : {array-like, sparse matrix}, shape (n_samples, n_features)
   246	            Training vectors, where n_samples is the number of samples and
   247	            n_features is the number of features.
   248	
   249	        y : array-like, shape (n_samples,)
   250	            Target values.
   251	
   252	        sample_weight : array-like, shape (n_samples,) or None
   253	            Sample weights. If None, then samples are equally weighted.
   254	            Note that this is supported only if all underlying estimators
   255	            support sample weights.
   256	
   257	        Returns
   258	        -------
   259	        self : object
   260	        """
   261	        if isinstance(y, np.ndarray) and len(y.shape) > 1 and y.shape[1] > 1:
   262	            raise NotImplementedError('Multilabel and multi-output'
   263	                                      ' classification is not supported.')
   264	
   265	        if self.voting not in ('soft', 'hard'):
   266	            raise ValueError("Voting must be 'soft' or 'hard'; got (voting=%r)"
   267	                             % self.voting)
   268	
   269	        self.le_ = LabelEncoder().fit(y)
   270	        self.classes_ = self.le_.classes_
   271	        transformed_y = self.le_.transform(y)
   272	
   273	        return super().fit(X, transformed_y, sample_weight)
```

---

## STEP 4

### RESPONSE
```
Now let's look at the `fit` method in the parent class `_BaseVoting`:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/voting.py --view_range 64 101
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/voting.py:
    64	    def fit(self, X, y, sample_weight=None):
    65	        """
    66	        common fit operations.
    67	        """
    68	        if self.estimators is None or len(self.estimators) == 0:
    69	            raise AttributeError('Invalid `estimators` attribute, `estimators`'
    70	                                 ' should be a list of (string, estimator)'
    71	                                 ' tuples')
    72	
    73	        if (self.weights is not None and
    74	                len(self.weights) != len(self.estimators)):
    75	            raise ValueError('Number of `estimators` and weights must be equal'
    76	                             '; got %d weights, %d estimators'
    77	                             % (len(self.weights), len(self.estimators)))
    78	
    79	        if sample_weight is not None:
    80	            for name, step in self.estimators:
    81	                if not has_fit_parameter(step, 'sample_weight'):
    82	                    raise ValueError('Underlying estimator \'%s\' does not'
    83	                                     ' support sample weights.' % name)
    84	
    85	        names, clfs = zip(*self.estimators)
    86	        self._validate_names(names)
    87	
    88	        n_isnone = np.sum([clf is None for _, clf in self.estimators])
    89	        if n_isnone == len(self.estimators):
    90	            raise ValueError('All estimators are None. At least one is '
    91	                             'required!')
    92	
    93	        self.estimators_ = Parallel(n_jobs=self.n_jobs)(
    94	                delayed(_parallel_fit_estimator)(clone(clf), X, y,
    95	                                                 sample_weight=sample_weight)
    96	                for clf in clfs if clf is not None)
    97	
    98	        self.named_estimators_ = Bunch()
    99	        for k, e in zip(self.estimators, self.estimators_):
   100	            self.named_estimators_[k[0]] = e
   101	        return self
```

---

## STEP 5

### RESPONSE
```
Let's also look at the `_parallel_fit_estimator` function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/voting.py --view_range 30 36
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/voting.py:
    30	def _parallel_fit_estimator(estimator, X, y, sample_weight=None):
    31	    """Private function used to fit an estimator within a job."""
    32	    if sample_weight is not None:
    33	        estimator.fit(X, y, sample_weight=sample_weight)
    34	    else:
    35	        estimator.fit(X, y)
    36	    return estimator
```

---

## STEP 6

### RESPONSE
```
Now I understand the issue. The problem is in the `fit` method of the `_BaseVoting` class. When `sample_weight` is provided, the code checks if each estimator supports sample weights (lines 79-83), but it doesn't check if any of the estimators are `None` before doing this check.

Then, in the PR description, when `voter.set_params(lr=None)` is called and then `voter.fit(X, y, sample_weight=np.ones(y.shape))` is executed, it tries to check if a `None` estimator supports sample weights, which causes the `AttributeError: 'NoneType' object has no attribute 'fit'`.

The issue is in the `fit` method of the `_BaseVoting` class, specifically in the sample weight check section (lines 79-83). The code needs to be modified to skip `None` estimators when checking for sample weight support.
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. If you are certain that you have read all relevant files and identified the issue, run the submit command again to confirm.
```

---

## STEP 7

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/ensemble/voting.py b/sklearn/ensemble/voting.py
--- a/sklearn/ensemble/voting.py
+++ b/sklearn/ensemble/voting.py
@@ -78,6 +78,8 @@ def fit(self, X, y, sample_weight=None):
 
         if sample_weight is not None:
             for name, step in self.estimators:
+                if step is None:
+                    continue
                 if not has_fit_parameter(step, 'sample_weight'):
                     raise ValueError('Underlying estimator \'%s\' does not'
                                      ' support sample weights.' % name)

```

