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
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to find the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -E "isolation|ensemble" | sort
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
/testbed/sklearn/ensemble/tests/test_bagging.py
/testbed/sklearn/ensemble/tests/test_base.py
/testbed/sklearn/ensemble/tests/test_forest.py
/testbed/sklearn/ensemble/tests/test_gradient_boosting.py
/testbed/sklearn/ensemble/tests/test_gradient_boosting_loss_functions.py
/testbed/sklearn/ensemble/tests/test_iforest.py
/testbed/sklearn/ensemble/tests/test_partial_dependence.py
/testbed/sklearn/ensemble/tests/test_voting_classifier.py
/testbed/sklearn/ensemble/tests/test_weight_boosting.py
/testbed/sklearn/ensemble/voting_classifier.py
/testbed/sklearn/ensemble/weight_boosting.py
```

---

## STEP 2

### RESPONSE
```
Now, let's look at the IsolationForest implementation in the iforest.py file:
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
Now, let's look at the BaseBagging class to understand how warm_start is implemented:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/bagging.py  --view_range 1 100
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
str_replace_editor view /testbed/sklearn/ensemble/bagging.py  --view_range 100 200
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
Great! I found the `warm_start` parameter in the BaseBagging class. Let's continue looking at the BaseBagging class to understand how it's implemented:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/bagging.py  --view_range 200 300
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
str_replace_editor view /testbed/sklearn/ensemble/bagging.py  --view_range 300 400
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
Now, let's look at the RandomForestClassifier to see how warm_start is documented there:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/forest.py  --view_range 1 100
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
```

---

## STEP 8

### RESPONSE
```
Let's look at the RandomForestClassifier class to see how warm_start is documented:
```

### ACTION
```
grep -A 10 "warm_start" /testbed/sklearn/ensemble/forest.py | head -20
```

### OBSERVATION
```
warm_start=False,
                 class_weight=None):
        super().__init__(
            base_estimator=base_estimator,
            n_estimators=n_estimators,
            estimator_params=estimator_params)

        self.bootstrap = bootstrap
        self.oob_score = oob_score
        self.n_jobs = n_jobs
        self.random_state = random_state
--
        self.warm_start = warm_start
        self.class_weight = class_weight

    def apply(self, X):
        """Apply trees in the forest to X, return leaf indices.

        Parameters
        ----------
```

---

## STEP 9

### RESPONSE
```
Let's search for the warm_start documentation in the RandomForestClassifier class:
```

### ACTION
```
grep -n -A 5 "warm_start :" /testbed/sklearn/ensemble/forest.py
```

### OBSERVATION
```
885:    warm_start : bool, optional (default=False)
886-        When set to ``True``, reuse the solution of the previous call to fit
887-        and add more estimators to the ensemble, otherwise, just fit a whole
888-        new forest. See :term:`the Glossary <warm_start>`.
889-
890-    class_weight : dict, list of dicts, "balanced", "balanced_subsample" or \
--
1176:    warm_start : bool, optional (default=False)
1177-        When set to ``True``, reuse the solution of the previous call to fit
1178-        and add more estimators to the ensemble, otherwise, just fit a whole
1179-        new forest. See :term:`the Glossary <warm_start>`.
1180-
1181-    Attributes
--
1427:    warm_start : bool, optional (default=False)
1428-        When set to ``True``, reuse the solution of the previous call to fit
1429-        and add more estimators to the ensemble, otherwise, just fit a whole
1430-        new forest. See :term:`the Glossary <warm_start>`.
1431-
1432-    class_weight : dict, list of dicts, "balanced", "balanced_subsample" or \
--
1688:    warm_start : bool, optional (default=False)
1689-        When set to ``True``, reuse the solution of the previous call to fit
1690-        and add more estimators to the ensemble, otherwise, just fit a whole
1691-        new forest. See :term:`the Glossary <warm_start>`.
1692-
1693-    Attributes
--
1887:    warm_start : bool, optional (default=False)
1888-        When set to ``True``, reuse the solution of the previous call to fit
1889-        and add more estimators to the ensemble, otherwise, just fit a whole
1890-        new forest. See :term:`the Glossary <warm_start>`.
1891-
1892-    Attributes
```

---

## STEP 10

### RESPONSE
```
Now, let's look at the IsolationForest class in more detail to understand how to add the warm_start parameter:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/ensemble/iforest.py  --view_range 160 180
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/ensemble/iforest.py:
   160	           Data Mining, 2008. ICDM'08. Eighth IEEE International Conference on.
   161	    .. [2] Liu, Fei Tony, Ting, Kai Ming and Zhou, Zhi-Hua. "Isolation-based
   162	           anomaly detection." ACM Transactions on Knowledge Discovery from
   163	           Data (TKDD) 6.1 (2012): 3.
   164	
   165	    """
   166	
   167	    def __init__(self,
   168	                 n_estimators=100,
   169	                 max_samples="auto",
   170	                 contamination="legacy",
   171	                 max_features=1.,
   172	                 bootstrap=False,
   173	                 n_jobs=None,
   174	                 behaviour='old',
   175	                 random_state=None,
   176	                 verbose=0):
   177	        super().__init__(
   178	            base_estimator=ExtraTreeRegressor(
   179	                max_features=1,
   180	                splitter='random',
```

---

## STEP 11

### RESPONSE
```
Exit due to unknown error: HTTPConnectionPool(host='127.0.0.1', port=55485): Max retries exceeded with url: /read_file (Caused by NewConnectionError("<urllib3.connection.HTTPConnection object at 0x11c022450>: Failed to establish a new connection: [Errno 49] Can't assign requested address"))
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

