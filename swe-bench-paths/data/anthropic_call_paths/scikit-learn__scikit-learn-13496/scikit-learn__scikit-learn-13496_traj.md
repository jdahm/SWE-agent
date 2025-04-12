# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-13496

## Problem Statement
```
Expose warm_start in Isolation forest
It seems to me that `sklearn.ensemble.IsolationForest` supports incremental addition of new trees with the `warm_start` parameter of its parent class, `sklearn.ensemble.BaseBagging`.

Even though this parameter is not exposed in `__init__()` , it gets inherited from `BaseBagging` and one can use it by changing it to `True` after initialization. To make it work, you have to also increment `n_estimators` on every iteration. 

It took me a while to notice that it actually works, and I had to inspect the source code of both `IsolationForest` and `BaseBagging`. Also, it looks to me that the behavior is in-line with `sklearn.ensemble.BaseForest` that is behind e.g. `sklearn.ensemble.RandomForestClassifier`.

To make it more easier to use, I'd suggest to:
* expose `warm_start` in `IsolationForest.__init__()`, default `False`;
* document it in the same way as it is documented for `RandomForestClassifier`, i.e. say:
```py
    warm_start : bool, optional (default=False)
        When set to ``True``, reuse the solution of the previous call to fit
        and add more estimators to the ensemble, otherwise, just fit a whole
        new forest. See :term:`the Glossary <warm_start>`.
```
* add a test to make sure it works properly;
* possibly also mention in the "IsolationForest example" documentation entry;


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | grep -E "isolation|ensemble|bagging" | sort
```

### OBSERVATION
```
/testbed/benchmarks/bench_isolation_forest.py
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
/testbed/examples/ensemble/plot_partial_dependence.py
/testbed/examples/ensemble/plot_random_forest_embedding.py
/testbed/examples/ensemble/plot_random_forest_regression_multioutput.py
/testbed/examples/ensemble/plot_voting_decision_regions.py
/testbed/examples/ensemble/plot_voting_probas.py
/testbed/sklearn/ensemble/__init__.py
/testbed/sklearn/ensemble/_gb_losses.py
/testbed/sklearn/ensemble/bagging.py
/testbed/sklearn/ensemble/base.py
/testbed/sklearn/ensemble/forest.py
/testbed/sklearn/ensemble/gradient_boosting.py
/testbed/sklearn/ensemble/iforest.py
/testbed/sklearn/ensemble/partial_dependence.py
/testbed/sklearn/ensemble/setup.py
/testbed/sklearn/ensemble/tests/__init__.py
/testbed/sklearn/ensemble/voting_classifier.py
/testbed/sklearn/ensemble/weight_boosting.py
```

---

## STEP 2

### RESPONSE
```
Let's first look at the IsolationForest implementation:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/iforest.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # Authors: Nicolas Goix <nicolas.goix@telecom-paristech.fr>
     2 #          Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
     3 # License: BSD 3 clause
     4 
     5 
     6 import numbers
     7 import numpy as np
     8 from scipy.sparse import issparse
     9 from warnings import warn
    10 
    11 from ..tree import ExtraTreeRegressor
    12 from ..utils import (
    13     check_random_state,
    14     check_array,
    15     gen_batches,
    16     get_chunk_n_rows,
    17 )
    18 from ..utils.fixes import _joblib_parallel_args
    19 from ..utils.validation import check_is_fitted, _num_samples
    20 from ..base import OutlierMixin
    21 
    22 from .bagging import BaseBagging
    23 
    24 __all__ = ["IsolationForest"]
    25 
    26 INTEGER_TYPES = (numbers.Integral, np.integer)
    27 
    28 
    29 class IsolationForest(BaseBagging, OutlierMixin):
    30     """Isolation Forest Algorithm
    31 
    32     Return the anomaly score of each sample using the IsolationForest algorithm
    33 
    34     The IsolationForest 'isolates' observations by randomly selecting a feature
    35     and then randomly selecting a split value between the maximum and minimum
    36     values of the selected feature.
    37 
    38     Since recursive partitioning can be represented by a tree structure, the
    39     number of splittings required to isolate a sample is equivalent to the path
    40     length from the root node to the terminating node.
    41 
    42     This path length, averaged over a forest of such random trees, is a
    43     measure of normality and our decision function.
    44 
    45     Random partitioning produces noticeably shorter paths for anomalies.
    46     Hence, when a forest of random trees collectively produce shorter path
    47     lengths for particular samples, they are highly likely to be anomalies.
    48 
    49     Read more in the :ref:`User Guide <isolation_forest>`.
    50 
    51     .. versionadded:: 0.18
    52 
    53     Parameters
    54     ----------
    55     n_estimators : int, optional (default=100)
    56         The number of base estimators in the ensemble.
    57 
    58     max_samples : int or float, optional (default="auto")
    59         The number of samples to draw from X to train each base estimator.
    60             - If int, then draw `max_samples` samples.
    61             - If float, then draw `max_samples * X.shape[0]` samples.
    62             - If "auto", then `max_samples=min(256, n_samples)`.
    63 
    64         If max_samples is larger than the number of samples provided,
    65         all samples will be used for all trees (no sampling).
    66 
    67     contamination : float in (0., 0.5), optional (default=0.1)
    68         The amount of contamination of the data set, i.e. the proportion
    69         of outliers in the data set. Used when fitting to define the threshold
    70         on the decision function. If 'auto', the decision function threshold is
    71         determined as in the original paper.
    72 
    73         .. versionchanged:: 0.20
    74            The default value of ``contamination`` will change from 0.1 in 0.20
    75            to ``'auto'`` in 0.22.
    76 
    77     max_features : int or float, optional (default=1.0)
    78         The number of features to draw from X to train each base estimator.
    79 
    80             - If int, then draw `max_features` features.
    81             - If float, then draw `max_features * X.shape[1]` features.
    82 
    83     bootstrap : boolean, optional (default=False)
    84         If True, individual trees are fit on random subsets of the training
    85         data sampled with replacement. If False, sampling without replacement
    86         is performed.
    87 
    88     n_jobs : int or None, optional (default=None)
    89         The number of jobs to run in parallel for both `fit` and `predict`.
    90         ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
    91         ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
    92         for more details.
    93 
    94     behaviour : str, default='old'
    95         Behaviour of the ``decision_function`` which can be either 'old' or
    96         'new'. Passing ``behaviour='new'`` makes the ``decision_function``
    97         change to match other anomaly detection algorithm API which will be
    98         the default behaviour in the future. As explained in details in the
    99         ``offset_`` attribute documentation, the ``decision_function`` becomes
   100         dependent on the contamination parameter, in such a way that 0 becomes
   101         its natural threshold to detect outliers.
   102 
   103         .. versionadded:: 0.20
   104            ``behaviour`` is added in 0.20 for back-compatibility purpose.
   105 
   106         .. deprecated:: 0.20
   107            ``behaviour='old'`` is deprecated in 0.20 and will not be possible
   108            in 0.22.
   109 
   110         .. deprecated:: 0.22
   111            ``behaviour`` parameter will be deprecated in 0.22 and removed in
   112            0.24.
   113 
   114     random_state : int, RandomState instance or None, optional (default=None)
   115         If int, random_state is the seed used by the random number generator;
   116         If RandomState instance, random_state is the random number generator;
   117         If None, the random number generator is the RandomState instance used
   118         by `np.random`.
   119 
   120     verbose : int, optional (default=0)
   121         Controls the verbosity of the tree building process.
   122 
   123 
   124     Attributes
   125     ----------
   126     estimators_ : list of DecisionTreeClassifier
   127         The collection of fitted sub-estimators.
   128 
   129     estimators_samples_ : list of arrays
   130         The subset of drawn samples (i.e., the in-bag samples) for each base
   131         estimator.
   132 
   133     max_samples_ : integer
   134         The actual number of samples
   135 
   136     offset_ : float
   137         Offset used to define the decision function from the raw scores.
   138         We have the relation: ``decision_function = score_samples - offset_``.
   139         Assuming behaviour == 'new', ``offset_`` is defined as follows.
   140         When the contamination parameter is set to "auto", the offset is equal
   141         to -0.5 as the scores of inliers are close to 0 and the scores of
   142         outliers are close to -1. When a contamination parameter different
   143         than "auto" is provided, the offset is defined in such a way we obtain
   144         the expected number of outliers (samples with decision function < 0)
   145         in training.
   146         Assuming the behaviour parameter is set to 'old', we always have
   147         ``offset_ = -0.5``, making the decision function independent from the
   148         contamination parameter.
   149 
   150     Notes
   151     -----
   152     The implementation is based on an ensemble of ExtraTreeRegressor. The
   153     maximum depth of each tree is set to ``ceil(log_2(n))`` where
   154     :math:`n` is the number of samples used to build the tree
   155     (see (Liu et al., 2008) for more details).
   156 
   157     References
   158     ----------
   159     .. [1] Liu, Fei Tony, Ting, Kai Ming and Zhou, Zhi-Hua. "Isolation forest."
   160            Data Mining, 2008. ICDM'08. Eighth IEEE International Conference on.
   161     .. [2] Liu, Fei Tony, Ting, Kai Ming and Zhou, Zhi-Hua. "Isolation-based
   162            anomaly detection." ACM Transactions on Knowledge Discovery from
   163            Data (TKDD) 6.1 (2012): 3.
   164 
   165     """
   166 
   167     def __init__(self,
   168                  n_estimators=100,
   169                  max_samples="auto",
   170                  contamination="legacy",
   171                  max_features=1.,
   172                  bootstrap=False,
   173                  n_jobs=None,
   174                  behaviour='old',
   175                  random_state=None,
   176                  verbose=0):
   177 ... eliding lines 177-193 ...
   194 
   195     def _set_oob_score(self, X, y):
   196         raise NotImplementedError("OOB score not supported by iforest")
   197 
   198     def _parallel_args(self):
   199         # ExtraTreeRegressor releases the GIL, so it's more efficient to use
   200         # a thread-based backend rather than a process-based backend so as
   201         # to avoid suffering from communication overhead and extra memory
   202         # copies.
   203         return _joblib_parallel_args(prefer='threads')
   204 
   205     def fit(self, X, y=None, sample_weight=None):
   206 ... eliding lines 206-306 ...
   307 
   308     def predict(self, X):
   309 ... eliding lines 309-329 ...
   330 
   331     def decision_function(self, X):
   332 ... eliding lines 332-361 ...
   362 
   363     def score_samples(self, X):
   364 ... eliding lines 364-399 ...
   400 
   401     @property
   402     def threshold_(self):
   403 ... eliding lines 403-408 ...
   409 
   410     def _compute_chunked_score_samples(self, X):
   411 
   412 ... eliding lines 412-440 ...
   441 
   442     def _compute_score_samples(self, X, subsample_features):
   443 ... eliding lines 443-474 ...
   475 
   476 
   477 def _average_path_length(n_samples_leaf):
   478 ... eliding lines 478-510 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Now let's look at the BaseBagging class to understand the warm_start parameter:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/bagging.py --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/bagging.py:
     1	"""Bagging meta-estimator."""
     2	
     3	# Author: Gilles Louppe <g.louppe@gmail.com>
     4	# License: BSD 3 clause
     5	
     6	
     7	import itertools
     8	import numbers
     9	import numpy as np
    10	from abc import ABCMeta, abstractmethod
    11	from warnings import warn
    12	
    13	from .base import BaseEnsemble, _partition_estimators
    14	from ..base import ClassifierMixin, RegressorMixin
    15	from ..utils._joblib import Parallel, delayed
    16	from ..metrics import r2_score, accuracy_score
    17	from ..tree import DecisionTreeClassifier, DecisionTreeRegressor
    18	from ..utils import check_random_state, check_X_y, check_array, column_or_1d
    19	from ..utils import indices_to_mask, check_consistent_length
    20	from ..utils.metaestimators import if_delegate_has_method
    21	from ..utils.multiclass import check_classification_targets
    22	from ..utils.random import sample_without_replacement
    23	from ..utils.validation import has_fit_parameter, check_is_fitted
    24	
    25	
    26	__all__ = ["BaggingClassifier",
    27	           "BaggingRegressor"]
    28	
    29	MAX_INT = np.iinfo(np.int32).max
    30	
    31	
    32	def _generate_indices(random_state, bootstrap, n_population, n_samples):
    33	    """Draw randomly sampled indices."""
    34	    # Draw sample indices
    35	    if bootstrap:
    36	        indices = random_state.randint(0, n_population, n_samples)
    37	    else:
    38	        indices = sample_without_replacement(n_population, n_samples,
    39	                                             random_state=random_state)
    40	
    41	    return indices
    42	
    43	
    44	def _generate_bagging_indices(random_state, bootstrap_features,
    45	                              bootstrap_samples, n_features, n_samples,
    46	                              max_features, max_samples):
    47	    """Randomly draw feature and sample indices."""
    48	    # Get valid random state
    49	    random_state = check_random_state(random_state)
    50	
    51	    # Draw indices
    52	    feature_indices = _generate_indices(random_state, bootstrap_features,
    53	                                        n_features, max_features)
    54	    sample_indices = _generate_indices(random_state, bootstrap_samples,
    55	                                       n_samples, max_samples)
    56	
    57	    return feature_indices, sample_indices
    58	
    59	
    60	def _parallel_build_estimators(n_estimators, ensemble, X, y, sample_weight,
    61	                               seeds, total_n_estimators, verbose):
    62	    """Private function used to build a batch of estimators within a job."""
    63	    # Retrieve settings
    64	    n_samples, n_features = X.shape
    65	    max_features = ensemble._max_features
    66	    max_samples = ensemble._max_samples
    67	    bootstrap = ensemble.bootstrap
    68	    bootstrap_features = ensemble.bootstrap_features
    69	    support_sample_weight = has_fit_parameter(ensemble.base_estimator_,
    70	                                              "sample_weight")
    71	    if not support_sample_weight and sample_weight is not None:
    72	        raise ValueError("The base estimator doesn't support sample weight")
    73	
    74	    # Build estimators
    75	    estimators = []
    76	    estimators_features = []
    77	
    78	    for i in range(n_estimators):
    79	        if verbose > 1:
    80	            print("Building estimator %d of %d for this parallel run "
    81	                  "(total %d)..." % (i + 1, n_estimators, total_n_estimators))
    82	
    83	        random_state = np.random.RandomState(seeds[i])
    84	        estimator = ensemble._make_estimator(append=False,
    85	                                             random_state=random_state)
    86	
    87	        # Draw random feature, sample indices
    88	        features, indices = _generate_bagging_indices(random_state,
    89	                                                      bootstrap_features,
    90	                                                      bootstrap, n_features,
    91	                                                      n_samples, max_features,
    92	                                                      max_samples)
    93	
    94	        # Draw samples, using sample weights, and then fit
    95	        if support_sample_weight:
    96	            if sample_weight is None:
    97	                curr_sample_weight = np.ones((n_samples,))
    98	            else:
    99	                curr_sample_weight = sample_weight.copy()
   100
```

---

## STEP 4

### RESPONSE
```
Let's continue looking at the BaseBagging class to find the warm_start parameter:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/bagging.py --view_range 100 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/bagging.py:
   100	
   101	            if bootstrap:
   102	                sample_counts = np.bincount(indices, minlength=n_samples)
   103	                curr_sample_weight *= sample_counts
   104	            else:
   105	                not_indices_mask = ~indices_to_mask(indices, n_samples)
   106	                curr_sample_weight[not_indices_mask] = 0
   107	
   108	            estimator.fit(X[:, features], y, sample_weight=curr_sample_weight)
   109	
   110	        else:
   111	            estimator.fit((X[indices])[:, features], y[indices])
   112	
   113	        estimators.append(estimator)
   114	        estimators_features.append(features)
   115	
   116	    return estimators, estimators_features
   117	
   118	
   119	def _parallel_predict_proba(estimators, estimators_features, X, n_classes):
   120	    """Private function used to compute (proba-)predictions within a job."""
   121	    n_samples = X.shape[0]
   122	    proba = np.zeros((n_samples, n_classes))
   123	
   124	    for estimator, features in zip(estimators, estimators_features):
   125	        if hasattr(estimator, "predict_proba"):
   126	            proba_estimator = estimator.predict_proba(X[:, features])
   127	
   128	            if n_classes == len(estimator.classes_):
   129	                proba += proba_estimator
   130	
   131	            else:
   132	                proba[:, estimator.classes_] += \
   133	                    proba_estimator[:, range(len(estimator.classes_))]
   134	
   135	        else:
   136	            # Resort to voting
   137	            predictions = estimator.predict(X[:, features])
   138	
   139	            for i in range(n_samples):
   140	                proba[i, predictions[i]] += 1
   141	
   142	    return proba
   143	
   144	
   145	def _parallel_predict_log_proba(estimators, estimators_features, X, n_classes):
   146	    """Private function used to compute log probabilities within a job."""
   147	    n_samples = X.shape[0]
   148	    log_proba = np.empty((n_samples, n_classes))
   149	    log_proba.fill(-np.inf)
   150	    all_classes = np.arange(n_classes, dtype=np.int)
   151	
   152	    for estimator, features in zip(estimators, estimators_features):
   153	        log_proba_estimator = estimator.predict_log_proba(X[:, features])
   154	
   155	        if n_classes == len(estimator.classes_):
   156	            log_proba = np.logaddexp(log_proba, log_proba_estimator)
   157	
   158	        else:
   159	            log_proba[:, estimator.classes_] = np.logaddexp(
   160	                log_proba[:, estimator.classes_],
   161	                log_proba_estimator[:, range(len(estimator.classes_))])
   162	
   163	            missing = np.setdiff1d(all_classes, estimator.classes_)
   164	            log_proba[:, missing] = np.logaddexp(log_proba[:, missing],
   165	                                                 -np.inf)
   166	
   167	    return log_proba
   168	
   169	
   170	def _parallel_decision_function(estimators, estimators_features, X):
   171	    """Private function used to compute decisions within a job."""
   172	    return sum(estimator.decision_function(X[:, features])
   173	               for estimator, features in zip(estimators,
   174	                                              estimators_features))
   175	
   176	
   177	def _parallel_predict_regression(estimators, estimators_features, X):
   178	    """Private function used to compute predictions within a job."""
   179	    return sum(estimator.predict(X[:, features])
   180	               for estimator, features in zip(estimators,
   181	                                              estimators_features))
   182	
   183	
   184	class BaseBagging(BaseEnsemble, metaclass=ABCMeta):
   185	    """Base class for Bagging meta-estimator.
   186	
   187	    Warning: This class should not be used directly. Use derived classes
   188	    instead.
   189	    """
   190	
   191	    @abstractmethod
   192	    def __init__(self,
   193	                 base_estimator=None,
   194	                 n_estimators=10,
   195	                 max_samples=1.0,
   196	                 max_features=1.0,
   197	                 bootstrap=True,
   198	                 bootstrap_features=False,
   199	                 oob_score=False,
   200	                 warm_start=False,
```

---

## STEP 5

### RESPONSE
```
Great! I found the warm_start parameter in the BaseBagging class. Let's continue looking at the BaseBagging class to understand how it's implemented:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/bagging.py --view_range 200 300
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/bagging.py:
   200	                 warm_start=False,
   201	                 n_jobs=None,
   202	                 random_state=None,
   203	                 verbose=0):
   204	        super().__init__(
   205	            base_estimator=base_estimator,
   206	            n_estimators=n_estimators)
   207	
   208	        self.max_samples = max_samples
   209	        self.max_features = max_features
   210	        self.bootstrap = bootstrap
   211	        self.bootstrap_features = bootstrap_features
   212	        self.oob_score = oob_score
   213	        self.warm_start = warm_start
   214	        self.n_jobs = n_jobs
   215	        self.random_state = random_state
   216	        self.verbose = verbose
   217	
   218	    def fit(self, X, y, sample_weight=None):
   219	        """Build a Bagging ensemble of estimators from the training
   220	           set (X, y).
   221	
   222	        Parameters
   223	        ----------
   224	        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
   225	            The training input samples. Sparse matrices are accepted only if
   226	            they are supported by the base estimator.
   227	
   228	        y : array-like, shape = [n_samples]
   229	            The target values (class labels in classification, real numbers in
   230	            regression).
   231	
   232	        sample_weight : array-like, shape = [n_samples] or None
   233	            Sample weights. If None, then samples are equally weighted.
   234	            Note that this is supported only if the base estimator supports
   235	            sample weighting.
   236	
   237	        Returns
   238	        -------
   239	        self : object
   240	        """
   241	        return self._fit(X, y, self.max_samples, sample_weight=sample_weight)
   242	
   243	    def _parallel_args(self):
   244	        return {}
   245	
   246	    def _fit(self, X, y, max_samples=None, max_depth=None, sample_weight=None):
   247	        """Build a Bagging ensemble of estimators from the training
   248	           set (X, y).
   249	
   250	        Parameters
   251	        ----------
   252	        X : {array-like, sparse matrix} of shape = [n_samples, n_features]
   253	            The training input samples. Sparse matrices are accepted only if
   254	            they are supported by the base estimator.
   255	
   256	        y : array-like, shape = [n_samples]
   257	            The target values (class labels in classification, real numbers in
   258	            regression).
   259	
   260	        max_samples : int or float, optional (default=None)
   261	            Argument to use instead of self.max_samples.
   262	
   263	        max_depth : int, optional (default=None)
   264	            Override value used when constructing base estimator. Only
   265	            supported if the base estimator has a max_depth parameter.
   266	
   267	        sample_weight : array-like, shape = [n_samples] or None
   268	            Sample weights. If None, then samples are equally weighted.
   269	            Note that this is supported only if the base estimator supports
   270	            sample weighting.
   271	
   272	        Returns
   273	        -------
   274	        self : object
   275	        """
   276	        random_state = check_random_state(self.random_state)
   277	
   278	        # Convert data (X is required to be 2d and indexable)
   279	        X, y = check_X_y(
   280	            X, y, ['csr', 'csc'], dtype=None, force_all_finite=False,
   281	            multi_output=True
   282	        )
   283	        if sample_weight is not None:
   284	            sample_weight = check_array(sample_weight, ensure_2d=False)
   285	            check_consistent_length(y, sample_weight)
   286	
   287	        # Remap output
   288	        n_samples, self.n_features_ = X.shape
   289	        self._n_samples = n_samples
   290	        y = self._validate_y(y)
   291	
   292	        # Check parameters
   293	        self._validate_estimator()
   294	
   295	        if max_depth is not None:
   296	            self.base_estimator_.max_depth = max_depth
   297	
   298	        # Validate max_samples
   299	        if max_samples is None:
   300	            max_samples = self.max_samples
```

---

## STEP 6

### RESPONSE
```
Let's continue looking at the BaseBagging class to understand how warm_start is used:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/bagging.py --view_range 300 400
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/bagging.py:
   300	            max_samples = self.max_samples
   301	        elif not isinstance(max_samples, (numbers.Integral, np.integer)):
   302	            max_samples = int(max_samples * X.shape[0])
   303	
   304	        if not (0 < max_samples <= X.shape[0]):
   305	            raise ValueError("max_samples must be in (0, n_samples]")
   306	
   307	        # Store validated integer row sampling value
   308	        self._max_samples = max_samples
   309	
   310	        # Validate max_features
   311	        if isinstance(self.max_features, (numbers.Integral, np.integer)):
   312	            max_features = self.max_features
   313	        elif isinstance(self.max_features, np.float):
   314	            max_features = self.max_features * self.n_features_
   315	        else:
   316	            raise ValueError("max_features must be int or float")
   317	
   318	        if not (0 < max_features <= self.n_features_):
   319	            raise ValueError("max_features must be in (0, n_features]")
   320	
   321	        max_features = max(1, int(max_features))
   322	
   323	        # Store validated integer feature sampling value
   324	        self._max_features = max_features
   325	
   326	        # Other checks
   327	        if not self.bootstrap and self.oob_score:
   328	            raise ValueError("Out of bag estimation only available"
   329	                             " if bootstrap=True")
   330	
   331	        if self.warm_start and self.oob_score:
   332	            raise ValueError("Out of bag estimate only available"
   333	                             " if warm_start=False")
   334	
   335	        if hasattr(self, "oob_score_") and self.warm_start:
   336	            del self.oob_score_
   337	
   338	        if not self.warm_start or not hasattr(self, 'estimators_'):
   339	            # Free allocated memory, if any
   340	            self.estimators_ = []
   341	            self.estimators_features_ = []
   342	
   343	        n_more_estimators = self.n_estimators - len(self.estimators_)
   344	
   345	        if n_more_estimators < 0:
   346	            raise ValueError('n_estimators=%d must be larger or equal to '
   347	                             'len(estimators_)=%d when warm_start==True'
   348	                             % (self.n_estimators, len(self.estimators_)))
   349	
   350	        elif n_more_estimators == 0:
   351	            warn("Warm-start fitting without increasing n_estimators does not "
   352	                 "fit new trees.")
   353	            return self
   354	
   355	        # Parallel loop
   356	        n_jobs, n_estimators, starts = _partition_estimators(n_more_estimators,
   357	                                                             self.n_jobs)
   358	        total_n_estimators = sum(n_estimators)
   359	
   360	        # Advance random state to state after training
   361	        # the first n_estimators
   362	        if self.warm_start and len(self.estimators_) > 0:
   363	            random_state.randint(MAX_INT, size=len(self.estimators_))
   364	
   365	        seeds = random_state.randint(MAX_INT, size=n_more_estimators)
   366	        self._seeds = seeds
   367	
   368	        all_results = Parallel(n_jobs=n_jobs, verbose=self.verbose,
   369	                               **self._parallel_args())(
   370	            delayed(_parallel_build_estimators)(
   371	                n_estimators[i],
   372	                self,
   373	                X,
   374	                y,
   375	                sample_weight,
   376	                seeds[starts[i]:starts[i + 1]],
   377	                total_n_estimators,
   378	                verbose=self.verbose)
   379	            for i in range(n_jobs))
   380	
   381	        # Reduce
   382	        self.estimators_ += list(itertools.chain.from_iterable(
   383	            t[0] for t in all_results))
   384	        self.estimators_features_ += list(itertools.chain.from_iterable(
   385	            t[1] for t in all_results))
   386	
   387	        if self.oob_score:
   388	            self._set_oob_score(X, y)
   389	
   390	        return self
   391	
   392	    @abstractmethod
   393	    def _set_oob_score(self, X, y):
   394	        """Calculate out of bag predictions and score."""
   395	
   396	    def _validate_y(self, y):
   397	        if len(y.shape) == 1 or y.shape[1] == 1:
   398	            return column_or_1d(y, warn=True)
   399	        else:
   400	            return y
```

---

## STEP 7

### RESPONSE
```
Let's look at the example file for IsolationForest to understand how it's currently used:
```

### ACTION
```
str_replace_editor view /testbed/examples/ensemble/plot_isolation_forest.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/examples/ensemble/plot_isolation_forest.py:
     1	"""
     2	==========================================
     3	IsolationForest example
     4	==========================================
     5	
     6	An example using :class:`sklearn.ensemble.IsolationForest` for anomaly
     7	detection.
     8	
     9	The IsolationForest 'isolates' observations by randomly selecting a feature
    10	and then randomly selecting a split value between the maximum and minimum
    11	values of the selected feature.
    12	
    13	Since recursive partitioning can be represented by a tree structure, the
    14	number of splittings required to isolate a sample is equivalent to the path
    15	length from the root node to the terminating node.
    16	
    17	This path length, averaged over a forest of such random trees, is a measure
    18	of normality and our decision function.
    19	
    20	Random partitioning produces noticeable shorter paths for anomalies.
    21	Hence, when a forest of random trees collectively produce shorter path lengths
    22	for particular samples, they are highly likely to be anomalies.
    23	
    24	"""
    25	print(__doc__)
    26	
    27	import numpy as np
    28	import matplotlib.pyplot as plt
    29	from sklearn.ensemble import IsolationForest
    30	
    31	rng = np.random.RandomState(42)
    32	
    33	# Generate train data
    34	X = 0.3 * rng.randn(100, 2)
    35	X_train = np.r_[X + 2, X - 2]
    36	# Generate some regular novel observations
    37	X = 0.3 * rng.randn(20, 2)
    38	X_test = np.r_[X + 2, X - 2]
    39	# Generate some abnormal novel observations
    40	X_outliers = rng.uniform(low=-4, high=4, size=(20, 2))
    41	
    42	# fit the model
    43	clf = IsolationForest(behaviour='new', max_samples=100,
    44	                      random_state=rng, contamination='auto')
    45	clf.fit(X_train)
    46	y_pred_train = clf.predict(X_train)
    47	y_pred_test = clf.predict(X_test)
    48	y_pred_outliers = clf.predict(X_outliers)
    49	
    50	# plot the line, the samples, and the nearest vectors to the plane
    51	xx, yy = np.meshgrid(np.linspace(-5, 5, 50), np.linspace(-5, 5, 50))
    52	Z = clf.decision_function(np.c_[xx.ravel(), yy.ravel()])
    53	Z = Z.reshape(xx.shape)
    54	
    55	plt.title("IsolationForest")
    56	plt.contourf(xx, yy, Z, cmap=plt.cm.Blues_r)
    57	
    58	b1 = plt.scatter(X_train[:, 0], X_train[:, 1], c='white',
    59	                 s=20, edgecolor='k')
    60	b2 = plt.scatter(X_test[:, 0], X_test[:, 1], c='green',
    61	                 s=20, edgecolor='k')
    62	c = plt.scatter(X_outliers[:, 0], X_outliers[:, 1], c='red',
    63	                s=20, edgecolor='k')
    64	plt.axis('tight')
    65	plt.xlim((-5, 5))
    66	plt.ylim((-5, 5))
    67	plt.legend([b1, b2, c],
    68	           ["training observations",
    69	            "new regular observations", "new abnormal observations"],
    70	           loc="upper left")
    71	plt.show()
    72
```

---

## STEP 8

### RESPONSE
```
Let's also look at the RandomForestClassifier to see how warm_start is documented there:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/forest.py --view_range 1 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/forest.py:
     1	"""Forest of trees-based ensemble methods
     2	
     3	Those methods include random forests and extremely randomized trees.
     4	
     5	The module structure is the following:
     6	
     7	- The ``BaseForest`` base class implements a common ``fit`` method for all
     8	  the estimators in the module. The ``fit`` method of the base ``Forest``
     9	  class calls the ``fit`` method of each sub-estimator on random samples
    10	  (with replacement, a.k.a. bootstrap) of the training set.
    11	
    12	  The init of the sub-estimator is further delegated to the
    13	  ``BaseEnsemble`` constructor.
    14	
    15	- The ``ForestClassifier`` and ``ForestRegressor`` base classes further
    16	  implement the prediction logic by computing an average of the predicted
    17	  outcomes of the sub-estimators.
    18	
    19	- The ``RandomForestClassifier`` and ``RandomForestRegressor`` derived
    20	  classes provide the user with concrete implementations of
    21	  the forest ensemble method using classical, deterministic
    22	  ``DecisionTreeClassifier`` and ``DecisionTreeRegressor`` as
    23	  sub-estimator implementations.
    24	
    25	- The ``ExtraTreesClassifier`` and ``ExtraTreesRegressor`` derived
    26	  classes provide the user with concrete implementations of the
    27	  forest ensemble method using the extremely randomized trees
    28	  ``ExtraTreeClassifier`` and ``ExtraTreeRegressor`` as
    29	  sub-estimator implementations.
    30	
    31	Single and multi-output problems are both handled.
    32	
    33	"""
    34	
    35	# Authors: Gilles Louppe <g.louppe@gmail.com>
    36	#          Brian Holt <bdholt1@gmail.com>
    37	#          Joly Arnaud <arnaud.v.joly@gmail.com>
    38	#          Fares Hedayati <fares.hedayati@gmail.com>
    39	#
    40	# License: BSD 3 clause
    41	
    42	
    43	from warnings import catch_warnings, simplefilter, warn
    44	import threading
    45	
    46	from abc import ABCMeta, abstractmethod
    47	import numpy as np
    48	from scipy.sparse import issparse
    49	from scipy.sparse import hstack as sparse_hstack
    50	
    51	from ..base import ClassifierMixin, RegressorMixin, MultiOutputMixin
    52	from ..utils._joblib import Parallel, delayed
    53	from ..metrics import r2_score
    54	from ..preprocessing import OneHotEncoder
    55	from ..tree import (DecisionTreeClassifier, DecisionTreeRegressor,
    56	                    ExtraTreeClassifier, ExtraTreeRegressor)
    57	from ..tree._tree import DTYPE, DOUBLE
    58	from ..utils import check_random_state, check_array, compute_sample_weight
    59	from ..exceptions import DataConversionWarning, NotFittedError
    60	from .base import BaseEnsemble, _partition_estimators
    61	from ..utils.fixes import parallel_helper, _joblib_parallel_args
    62	from ..utils.multiclass import check_classification_targets
    63	from ..utils.validation import check_is_fitted
    64	
    65	
    66	__all__ = ["RandomForestClassifier",
    67	           "RandomForestRegressor",
    68	           "ExtraTreesClassifier",
    69	           "ExtraTreesRegressor",
    70	           "RandomTreesEmbedding"]
    71	
    72	MAX_INT = np.iinfo(np.int32).max
    73	
    74	
    75	def _generate_sample_indices(random_state, n_samples):
    76	    """Private function used to _parallel_build_trees function."""
    77	    random_instance = check_random_state(random_state)
    78	    sample_indices = random_instance.randint(0, n_samples, n_samples)
    79	
    80	    return sample_indices
    81	
    82	
    83	def _generate_unsampled_indices(random_state, n_samples):
    84	    """Private function used to forest._set_oob_score function."""
    85	    sample_indices = _generate_sample_indices(random_state, n_samples)
    86	    sample_counts = np.bincount(sample_indices, minlength=n_samples)
    87	    unsampled_mask = sample_counts == 0
    88	    indices_range = np.arange(n_samples)
    89	    unsampled_indices = indices_range[unsampled_mask]
    90	
    91	    return unsampled_indices
    92	
    93	
    94	def _parallel_build_trees(tree, forest, X, y, sample_weight, tree_idx, n_trees,
    95	                          verbose=0, class_weight=None):
    96	    """Private function used to fit a single tree in parallel."""
    97	    if verbose > 1:
    98	        print("building tree %d of %d" % (tree_idx + 1, n_trees))
    99	
   100	    if forest.bootstrap:
   101	        n_samples = X.shape[0]
   102	        if sample_weight is None:
   103	            curr_sample_weight = np.ones((n_samples,), dtype=np.float64)
   104	        else:
   105	            curr_sample_weight = sample_weight.copy()
   106	
   107	        indices = _generate_sample_indices(tree.random_state, n_samples)
   108	        sample_counts = np.bincount(indices, minlength=n_samples)
   109	        curr_sample_weight *= sample_counts
   110	
   111	        if class_weight == 'subsample':
   112	            with catch_warnings():
   113	                simplefilter('ignore', DeprecationWarning)
   114	                curr_sample_weight *= compute_sample_weight('auto', y, indices)
   115	        elif class_weight == 'balanced_subsample':
   116	            curr_sample_weight *= compute_sample_weight('balanced', y, indices)
   117	
   118	        tree.fit(X, y, sample_weight=curr_sample_weight, check_input=False)
   119	    else:
   120	        tree.fit(X, y, sample_weight=sample_weight, check_input=False)
   121	
   122	    return tree
   123	
   124	
   125	class BaseForest(BaseEnsemble, MultiOutputMixin, metaclass=ABCMeta):
   126	    """Base class for forests of trees.
   127	
   128	    Warning: This class should not be used directly. Use derived classes
   129	    instead.
   130	    """
   131	
   132	    @abstractmethod
   133	    def __init__(self,
   134	                 base_estimator,
   135	                 n_estimators=100,
   136	                 estimator_params=tuple(),
   137	                 bootstrap=False,
   138	                 oob_score=False,
   139	                 n_jobs=None,
   140	                 random_state=None,
   141	                 verbose=0,
   142	                 warm_start=False,
   143	                 class_weight=None):
   144	        super().__init__(
   145	            base_estimator=base_estimator,
   146	            n_estimators=n_estimators,
   147	            estimator_params=estimator_params)
   148	
   149	        self.bootstrap = bootstrap
   150	        self.oob_score = oob_score
   151	        self.n_jobs = n_jobs
   152	        self.random_state = random_state
   153	        self.verbose = verbose
   154	        self.warm_start = warm_start
   155	        self.class_weight = class_weight
   156	
   157	    def apply(self, X):
   158	        """Apply trees in the forest to X, return leaf indices.
   159	
   160	        Parameters
   161	        ----------
   162	        X : array-like or sparse matrix, shape = [n_samples, n_features]
   163	            The input samples. Internally, its dtype will be converted to
   164	            ``dtype=np.float32``. If a sparse matrix is provided, it will be
   165	            converted into a sparse ``csr_matrix``.
   166	
   167	        Returns
   168	        -------
   169	        X_leaves : array_like, shape = [n_samples, n_estimators]
   170	            For each datapoint x in X and for each tree in the forest,
   171	            return the index of the leaf x ends up in.
   172	        """
   173	        X = self._validate_X_predict(X)
   174	        results = Parallel(n_jobs=self.n_jobs, verbose=self.verbose,
   175	                           **_joblib_parallel_args(prefer="threads"))(
   176	            delayed(parallel_helper)(tree, 'apply', X, check_input=False)
   177	            for tree in self.estimators_)
   178	
   179	        return np.array(results).T
   180	
   181	    def decision_path(self, X):
   182	        """Return the decision path in the forest
   183	
   184	        .. versionadded:: 0.18
   185	
   186	        Parameters
   187	        ----------
   188	        X : array-like or sparse matrix, shape = [n_samples, n_features]
   189	            The input samples. Internally, its dtype will be converted to
   190	            ``dtype=np.float32``. If a sparse matrix is provided, it will be
   191	            converted into a sparse ``csr_matrix``.
   192	
   193	        Returns
   194	        -------
   195	        indicator : sparse csr array, shape = [n_samples, n_nodes]
   196	            Return a node indicator matrix where non zero elements
   197	            indicates that the samples goes through the nodes.
   198	
   199	        n_nodes_ptr : array of size (n_estimators + 1, )
   200	            The columns from indicator[n_nodes_ptr[i]:n_nodes_ptr[i+1]]
```

---

## STEP 9

### RESPONSE
```
Let's continue looking at the RandomForestClassifier to find the warm_start documentation:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/forest.py --view_range 600 700
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/forest.py:
   600	        else:
   601	            return all_proba
   602	
   603	    def predict_log_proba(self, X):
   604	        """Predict class log-probabilities for X.
   605	
   606	        The predicted class log-probabilities of an input sample is computed as
   607	        the log of the mean predicted class probabilities of the trees in the
   608	        forest.
   609	
   610	        Parameters
   611	        ----------
   612	        X : array-like or sparse matrix of shape = [n_samples, n_features]
   613	            The input samples. Internally, its dtype will be converted to
   614	            ``dtype=np.float32``. If a sparse matrix is provided, it will be
   615	            converted into a sparse ``csr_matrix``.
   616	
   617	        Returns
   618	        -------
   619	        p : array of shape = [n_samples, n_classes], or a list of n_outputs
   620	            such arrays if n_outputs > 1.
   621	            The class probabilities of the input samples. The order of the
   622	            classes corresponds to that in the attribute `classes_`.
   623	        """
   624	        proba = self.predict_proba(X)
   625	
   626	        if self.n_outputs_ == 1:
   627	            return np.log(proba)
   628	
   629	        else:
   630	            for k in range(self.n_outputs_):
   631	                proba[k] = np.log(proba[k])
   632	
   633	            return proba
   634	
   635	
   636	class ForestRegressor(BaseForest, RegressorMixin, metaclass=ABCMeta):
   637	    """Base class for forest of trees-based regressors.
   638	
   639	    Warning: This class should not be used directly. Use derived classes
   640	    instead.
   641	    """
   642	
   643	    @abstractmethod
   644	    def __init__(self,
   645	                 base_estimator,
   646	                 n_estimators=100,
   647	                 estimator_params=tuple(),
   648	                 bootstrap=False,
   649	                 oob_score=False,
   650	                 n_jobs=None,
   651	                 random_state=None,
   652	                 verbose=0,
   653	                 warm_start=False):
   654	        super().__init__(
   655	            base_estimator,
   656	            n_estimators=n_estimators,
   657	            estimator_params=estimator_params,
   658	            bootstrap=bootstrap,
   659	            oob_score=oob_score,
   660	            n_jobs=n_jobs,
   661	            random_state=random_state,
   662	            verbose=verbose,
   663	            warm_start=warm_start)
   664	
   665	    def predict(self, X):
   666	        """Predict regression target for X.
   667	
   668	        The predicted regression target of an input sample is computed as the
   669	        mean predicted regression targets of the trees in the forest.
   670	
   671	        Parameters
   672	        ----------
   673	        X : array-like or sparse matrix of shape = [n_samples, n_features]
   674	            The input samples. Internally, its dtype will be converted to
   675	            ``dtype=np.float32``. If a sparse matrix is provided, it will be
   676	            converted into a sparse ``csr_matrix``.
   677	
   678	        Returns
   679	        -------
   680	        y : array of shape = [n_samples] or [n_samples, n_outputs]
   681	            The predicted values.
   682	        """
   683	        check_is_fitted(self, 'estimators_')
   684	        # Check data
   685	        X = self._validate_X_predict(X)
   686	
   687	        # Assign chunk of trees to jobs
   688	        n_jobs, _, _ = _partition_estimators(self.n_estimators, self.n_jobs)
   689	
   690	        # avoid storing the output of every estimator by summing them here
   691	        if self.n_outputs_ > 1:
   692	            y_hat = np.zeros((X.shape[0], self.n_outputs_), dtype=np.float64)
   693	        else:
   694	            y_hat = np.zeros((X.shape[0]), dtype=np.float64)
   695	
   696	        # Parallel loop
   697	        lock = threading.Lock()
   698	        Parallel(n_jobs=n_jobs, verbose=self.verbose,
   699	                 **_joblib_parallel_args(require="sharedmem"))(
   700	            delayed(_accumulate_prediction)(e.predict, X, [y_hat], lock)
```

---

## STEP 10

### RESPONSE
```
Let's look at the RandomForestClassifier class to find the warm_start documentation:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/forest.py --view_range 800 900
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/forest.py:
   800	        - If float, then `min_samples_leaf` is a fraction and
   801	          `ceil(min_samples_leaf * n_samples)` are the minimum
   802	          number of samples for each node.
   803	
   804	        .. versionchanged:: 0.18
   805	           Added float values for fractions.
   806	
   807	    min_weight_fraction_leaf : float, optional (default=0.)
   808	        The minimum weighted fraction of the sum total of weights (of all
   809	        the input samples) required to be at a leaf node. Samples have
   810	        equal weight when sample_weight is not provided.
   811	
   812	    max_features : int, float, string or None, optional (default="auto")
   813	        The number of features to consider when looking for the best split:
   814	
   815	        - If int, then consider `max_features` features at each split.
   816	        - If float, then `max_features` is a fraction and
   817	          `int(max_features * n_features)` features are considered at each
   818	          split.
   819	        - If "auto", then `max_features=sqrt(n_features)`.
   820	        - If "sqrt", then `max_features=sqrt(n_features)` (same as "auto").
   821	        - If "log2", then `max_features=log2(n_features)`.
   822	        - If None, then `max_features=n_features`.
   823	
   824	        Note: the search for a split does not stop until at least one
   825	        valid partition of the node samples is found, even if it requires to
   826	        effectively inspect more than ``max_features`` features.
   827	
   828	    max_leaf_nodes : int or None, optional (default=None)
   829	        Grow trees with ``max_leaf_nodes`` in best-first fashion.
   830	        Best nodes are defined as relative reduction in impurity.
   831	        If None then unlimited number of leaf nodes.
   832	
   833	    min_impurity_decrease : float, optional (default=0.)
   834	        A node will be split if this split induces a decrease of the impurity
   835	        greater than or equal to this value.
   836	
   837	        The weighted impurity decrease equation is the following::
   838	
   839	            N_t / N * (impurity - N_t_R / N_t * right_impurity
   840	                                - N_t_L / N_t * left_impurity)
   841	
   842	        where ``N`` is the total number of samples, ``N_t`` is the number of
   843	        samples at the current node, ``N_t_L`` is the number of samples in the
   844	        left child, and ``N_t_R`` is the number of samples in the right child.
   845	
   846	        ``N``, ``N_t``, ``N_t_R`` and ``N_t_L`` all refer to the weighted sum,
   847	        if ``sample_weight`` is passed.
   848	
   849	        .. versionadded:: 0.19
   850	
   851	    min_impurity_split : float, (default=1e-7)
   852	        Threshold for early stopping in tree growth. A node will split
   853	        if its impurity is above the threshold, otherwise it is a leaf.
   854	
   855	        .. deprecated:: 0.19
   856	           ``min_impurity_split`` has been deprecated in favor of
   857	           ``min_impurity_decrease`` in 0.19. The default value of
   858	           ``min_impurity_split`` will change from 1e-7 to 0 in 0.23 and it
   859	           will be removed in 0.25. Use ``min_impurity_decrease`` instead.
   860	
   861	
   862	    bootstrap : boolean, optional (default=True)
   863	        Whether bootstrap samples are used when building trees. If False, the
   864	        whole datset is used to build each tree.
   865	
   866	    oob_score : bool (default=False)
   867	        Whether to use out-of-bag samples to estimate
   868	        the generalization accuracy.
   869	
   870	    n_jobs : int or None, optional (default=None)
   871	        The number of jobs to run in parallel for both `fit` and `predict`.
   872	        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
   873	        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
   874	        for more details.
   875	
   876	    random_state : int, RandomState instance or None, optional (default=None)
   877	        If int, random_state is the seed used by the random number generator;
   878	        If RandomState instance, random_state is the random number generator;
   879	        If None, the random number generator is the RandomState instance used
   880	        by `np.random`.
   881	
   882	    verbose : int, optional (default=0)
   883	        Controls the verbosity when fitting and predicting.
   884	
   885	    warm_start : bool, optional (default=False)
   886	        When set to ``True``, reuse the solution of the previous call to fit
   887	        and add more estimators to the ensemble, otherwise, just fit a whole
   888	        new forest. See :term:`the Glossary <warm_start>`.
   889	
   890	    class_weight : dict, list of dicts, "balanced", "balanced_subsample" or \
   891	    None, optional (default=None)
   892	        Weights associated with classes in the form ``{class_label: weight}``.
   893	        If not given, all classes are supposed to have weight one. For
   894	        multi-output problems, a list of dicts can be provided in the same
   895	        order as the columns of y.
   896	
   897	        Note that for multioutput (including multilabel) weights should be
   898	        defined for each class of every column in its own dict. For example,
   899	        for four-class multilabel classification weights should be
   900	        [{0: 1, 1: 1}, {0: 1, 1: 5}, {0: 1, 1: 1}, {0: 1, 1: 1}] instead of
```

---

## STEP 11

### RESPONSE
```
Based on my exploration, I've identified the necessary changes to meet the requirements in the PR description. Here's what needs to be modified:

1. The `IsolationForest` class in `/testbed/sklearn/ensemble/iforest.py` needs to be updated to:
   - Add the `warm_start` parameter to the `__init__` method with a default value of `False`
   - Add documentation for the `warm_start` parameter in the class docstring, similar to how it's documented in `RandomForestClassifier`

The PR description mentions that the `warm_start` parameter is already inherited from `BaseBagging` but is not exposed in the `__init__` method of `IsolationForest`. The changes would make this parameter explicitly available to users and properly documented.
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

## STEP 12

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/ensemble/iforest.py b/sklearn/ensemble/iforest.py
--- a/sklearn/ensemble/iforest.py
+++ b/sklearn/ensemble/iforest.py
@@ -120,6 +120,12 @@ class IsolationForest(BaseBagging, OutlierMixin):
     verbose : int, optional (default=0)
         Controls the verbosity of the tree building process.
 
+    warm_start : bool, optional (default=False)
+        When set to ``True``, reuse the solution of the previous call to fit
+        and add more estimators to the ensemble, otherwise, just fit a whole
+        new forest. See :term:`the Glossary <warm_start>`.
+
+        .. versionadded:: 0.21
 
     Attributes
     ----------
@@ -173,7 +179,8 @@ def __init__(self,
                  n_jobs=None,
                  behaviour='old',
                  random_state=None,
-                 verbose=0):
+                 verbose=0,
+                 warm_start=False):
         super().__init__(
             base_estimator=ExtraTreeRegressor(
                 max_features=1,
@@ -185,6 +192,7 @@ def __init__(self,
             n_estimators=n_estimators,
             max_samples=max_samples,
             max_features=max_features,
+            warm_start=warm_start,
             n_jobs=n_jobs,
             random_state=random_state,
             verbose=verbose)

```

