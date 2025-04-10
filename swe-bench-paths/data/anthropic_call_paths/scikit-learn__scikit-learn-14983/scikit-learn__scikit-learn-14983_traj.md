# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-14983

## Problem Statement
```
RepeatedKFold and RepeatedStratifiedKFold do not show correct __repr__ string
#### Description

`RepeatedKFold` and `RepeatedStratifiedKFold` do not show correct \_\_repr\_\_ string.

#### Steps/Code to Reproduce

```python
>>> from sklearn.model_selection import RepeatedKFold, RepeatedStratifiedKFold
>>> repr(RepeatedKFold())
>>> repr(RepeatedStratifiedKFold())
```

#### Expected Results

```python
>>> repr(RepeatedKFold())
RepeatedKFold(n_splits=5, n_repeats=10, random_state=None)
>>> repr(RepeatedStratifiedKFold())
RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=None)
```

#### Actual Results

```python
>>> repr(RepeatedKFold())
'<sklearn.model_selection._split.RepeatedKFold object at 0x0000016421AA4288>'
>>> repr(RepeatedStratifiedKFold())
'<sklearn.model_selection._split.RepeatedStratifiedKFold object at 0x0000016420E115C8>'
```

#### Versions
```
System:
    python: 3.7.4 (default, Aug  9 2019, 18:34:13) [MSC v.1915 64 bit (AMD64)]
executable: D:\anaconda3\envs\xyz\python.exe
   machine: Windows-10-10.0.16299-SP0

BLAS:
    macros:
  lib_dirs:
cblas_libs: cblas

Python deps:
       pip: 19.2.2
setuptools: 41.0.1
   sklearn: 0.21.2
     numpy: 1.16.4
     scipy: 1.3.1
    Cython: None
    pandas: 0.24.2
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | grep -E "model_selection|split"
```

### OBSERVATION
```
/testbed/examples/model_selection/plot_nested_cross_validation_iris.py
/testbed/examples/model_selection/plot_validation_curve.py
/testbed/examples/model_selection/plot_roc.py
/testbed/examples/model_selection/plot_randomized_search.py
/testbed/examples/model_selection/plot_grid_search_refit_callable.py
/testbed/examples/model_selection/plot_multi_metric_evaluation.py
/testbed/examples/model_selection/plot_learning_curve.py
/testbed/examples/model_selection/plot_precision_recall.py
/testbed/examples/model_selection/plot_cv_indices.py
/testbed/examples/model_selection/plot_roc_crossval.py
/testbed/examples/model_selection/grid_search_text_feature_extraction.py
/testbed/examples/model_selection/plot_cv_predict.py
/testbed/examples/model_selection/plot_confusion_matrix.py
/testbed/examples/model_selection/plot_underfitting_overfitting.py
/testbed/examples/model_selection/plot_grid_search_digits.py
/testbed/examples/linear_model/plot_lasso_model_selection.py
/testbed/examples/decomposition/plot_pca_vs_fa_model_selection.py
/testbed/sklearn/model_selection/tests/__init__.py
/testbed/sklearn/model_selection/tests/common.py
/testbed/sklearn/model_selection/__init__.py
/testbed/sklearn/model_selection/_split.py
/testbed/sklearn/model_selection/_validation.py
/testbed/sklearn/model_selection/_search.py
```

---

## STEP 2

### RESPONSE
```
Let's look at the model_selection module structure to understand where the `RepeatedKFold` and `RepeatedStratifiedKFold` classes are defined:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/__init__.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/__init__.py:
     1	from ._split import BaseCrossValidator
     2	from ._split import KFold
     3	from ._split import GroupKFold
     4	from ._split import StratifiedKFold
     5	from ._split import TimeSeriesSplit
     6	from ._split import LeaveOneGroupOut
     7	from ._split import LeaveOneOut
     8	from ._split import LeavePGroupsOut
     9	from ._split import LeavePOut
    10	from ._split import RepeatedKFold
    11	from ._split import RepeatedStratifiedKFold
    12	from ._split import ShuffleSplit
    13	from ._split import GroupShuffleSplit
    14	from ._split import StratifiedShuffleSplit
    15	from ._split import PredefinedSplit
    16	from ._split import train_test_split
    17	from ._split import check_cv
    18	
    19	from ._validation import cross_val_score
    20	from ._validation import cross_val_predict
    21	from ._validation import cross_validate
    22	from ._validation import learning_curve
    23	from ._validation import permutation_test_score
    24	from ._validation import validation_curve
    25	
    26	from ._search import GridSearchCV
    27	from ._search import RandomizedSearchCV
    28	from ._search import ParameterGrid
    29	from ._search import ParameterSampler
    30	from ._search import fit_grid_point
    31	
    32	__all__ = ('BaseCrossValidator',
    33	           'GridSearchCV',
    34	           'TimeSeriesSplit',
    35	           'KFold',
    36	           'GroupKFold',
    37	           'GroupShuffleSplit',
    38	           'LeaveOneGroupOut',
    39	           'LeaveOneOut',
    40	           'LeavePGroupsOut',
    41	           'LeavePOut',
    42	           'RepeatedKFold',
    43	           'RepeatedStratifiedKFold',
    44	           'ParameterGrid',
    45	           'ParameterSampler',
    46	           'PredefinedSplit',
    47	           'RandomizedSearchCV',
    48	           'ShuffleSplit',
    49	           'StratifiedKFold',
    50	           'StratifiedShuffleSplit',
    51	           'check_cv',
    52	           'cross_val_predict',
    53	           'cross_val_score',
    54	           'cross_validate',
    55	           'fit_grid_point',
    56	           'learning_curve',
    57	           'permutation_test_score',
    58	           'train_test_split',
    59	           'validation_curve')
    60
```

---

## STEP 3

### RESPONSE
```
Now let's look at the `_split.py` file where the `RepeatedKFold` and `RepeatedStratifiedKFold` classes are defined:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 The :mod:`sklearn.model_selection._split` module includes classes and
     3 functions to split the data based on a preset strategy.
     4 """
     5 
     6 # Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>,
     7 #         Gael Varoquaux <gael.varoquaux@normalesup.org>,
     8 #         Olivier Grisel <olivier.grisel@ensta.org>
     9 #         Raghav RV <rvraghav93@gmail.com>
    10 # License: BSD 3 clause
    11 
    12 from collections.abc import Iterable
    13 import warnings
    14 from itertools import chain, combinations
    15 from math import ceil, floor
    16 import numbers
    17 from abc import ABCMeta, abstractmethod
    18 from inspect import signature
    19 
    20 import numpy as np
    21 
    22 from ..utils import indexable, check_random_state, safe_indexing
    23 from ..utils import _approximate_mode
    24 from ..utils.validation import _num_samples, column_or_1d
    25 from ..utils.validation import check_array
    26 from ..utils.multiclass import type_of_target
    27 from ..utils.fixes import comb
    28 from ..base import _pprint
    29 
    30 __all__ = ['BaseCrossValidator',
    31            'KFold',
    32            'GroupKFold',
    33            'LeaveOneGroupOut',
    34            'LeaveOneOut',
    35            'LeavePGroupsOut',
    36            'LeavePOut',
    37            'RepeatedStratifiedKFold',
    38            'RepeatedKFold',
    39            'ShuffleSplit',
    40            'GroupShuffleSplit',
    41            'StratifiedKFold',
    42            'StratifiedShuffleSplit',
    43            'PredefinedSplit',
    44            'train_test_split',
    45            'check_cv']
    46 
    47 
    48 class BaseCrossValidator(metaclass=ABCMeta):
    49     """Base class for all cross-validators
    50 
    51     Implementations must define `_iter_test_masks` or `_iter_test_indices`.
    52     """
    53 
    54     def split(self, X, y=None, groups=None):
    55 ... eliding lines 55-83 ...
    84 
    85     # Since subclasses must implement either _iter_test_masks or
    86     # _iter_test_indices, neither can be abstract.
    87     def _iter_test_masks(self, X=None, y=None, groups=None):
    88 ... eliding lines 88-95 ...
    96 
    97     def _iter_test_indices(self, X=None, y=None, groups=None):
    98         """Generates integer indices corresponding to test sets."""
    99         raise NotImplementedError
   100 
   101     @abstractmethod
   102     def get_n_splits(self, X=None, y=None, groups=None):
   103         """Returns the number of splitting iterations in the cross-validator"""
   104 
   105     def __repr__(self):
   106         return _build_repr(self)
   107 
   108 
   109 class LeaveOneOut(BaseCrossValidator):
   110     """Leave-One-Out cross-validator
   111 
   112     Provides train/test indices to split data in train/test sets. Each
   113     sample is used once as a test set (singleton) while the remaining
   114     samples form the training set.
   115 
   116     Note: ``LeaveOneOut()`` is equivalent to ``KFold(n_splits=n)`` and
   117     ``LeavePOut(p=1)`` where ``n`` is the number of samples.
   118 
   119     Due to the high number of test sets (which is the same as the
   120     number of samples) this cross-validation method can be very costly.
   121     For large datasets one should favor :class:`KFold`, :class:`ShuffleSplit`
   122     or :class:`StratifiedKFold`.
   123 
   124     Read more in the :ref:`User Guide <cross_validation>`.
   125 
   126     Examples
   127     --------
   128     >>> import numpy as np
   129     >>> from sklearn.model_selection import LeaveOneOut
   130     >>> X = np.array([[1, 2], [3, 4]])
   131     >>> y = np.array([1, 2])
   132     >>> loo = LeaveOneOut()
   133     >>> loo.get_n_splits(X)
   134     2
   135     >>> print(loo)
   136     LeaveOneOut()
   137     >>> for train_index, test_index in loo.split(X):
   138     ...    print("TRAIN:", train_index, "TEST:", test_index)
   139     ...    X_train, X_test = X[train_index], X[test_index]
   140     ...    y_train, y_test = y[train_index], y[test_index]
   141     ...    print(X_train, X_test, y_train, y_test)
   142     TRAIN: [1] TEST: [0]
   143     [[3 4]] [[1 2]] [2] [1]
   144     TRAIN: [0] TEST: [1]
   145     [[1 2]] [[3 4]] [1] [2]
   146 
   147     See also
   148     --------
   149     LeaveOneGroupOut
   150         For splitting the data according to explicit, domain-specific
   151         stratification of the dataset.
   152 
   153     GroupKFold: K-fold iterator variant with non-overlapping groups.
   154     """
   155 
   156     def _iter_test_indices(self, X, y=None, groups=None):
   157 ... eliding lines 157-163 ...
   164 
   165     def get_n_splits(self, X, y=None, groups=None):
   166 ... eliding lines 166-187 ...
   188 
   189 
   190 class LeavePOut(BaseCrossValidator):
   191     """Leave-P-Out cross-validator
   192 
   193     Provides train/test indices to split data in train/test sets. This results
   194     in testing on all distinct samples of size p, while the remaining n - p
   195     samples form the training set in each iteration.
   196 
   197     Note: ``LeavePOut(p)`` is NOT equivalent to
   198     ``KFold(n_splits=n_samples // p)`` which creates non-overlapping test sets.
   199 
   200     Due to the high number of iterations which grows combinatorically with the
   201     number of samples this cross-validation method can be very costly. For
   202     large datasets one should favor :class:`KFold`, :class:`StratifiedKFold`
   203     or :class:`ShuffleSplit`.
   204 
   205     Read more in the :ref:`User Guide <cross_validation>`.
   206 
   207     Parameters
   208     ----------
   209     p : int
   210         Size of the test sets. Must be strictly less than the number of
   211         samples.
   212 
   213     Examples
   214     --------
   215     >>> import numpy as np
   216     >>> from sklearn.model_selection import LeavePOut
   217     >>> X = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
   218     >>> y = np.array([1, 2, 3, 4])
   219     >>> lpo = LeavePOut(2)
   220     >>> lpo.get_n_splits(X)
   221     6
   222     >>> print(lpo)
   223     LeavePOut(p=2)
   224     >>> for train_index, test_index in lpo.split(X):
   225     ...    print("TRAIN:", train_index, "TEST:", test_index)
   226     ...    X_train, X_test = X[train_index], X[test_index]
   227     ...    y_train, y_test = y[train_index], y[test_index]
   228     TRAIN: [2 3] TEST: [0 1]
   229     TRAIN: [1 3] TEST: [0 2]
   230     TRAIN: [1 2] TEST: [0 3]
   231     TRAIN: [0 3] TEST: [1 2]
   232     TRAIN: [0 2] TEST: [1 3]
   233     TRAIN: [0 1] TEST: [2 3]
   234     """
   235 
   236     def __init__(self, p):
   237         self.p = p
   238 
   239     def _iter_test_indices(self, X, y=None, groups=None):
   240 ... eliding lines 240-247 ...
   248 
   249     def get_n_splits(self, X, y=None, groups=None):
   250 ... eliding lines 250-266 ...
   267 
   268 
   269 class _BaseKFold(BaseCrossValidator, metaclass=ABCMeta):
   270     """Base class for KFold, GroupKFold, and StratifiedKFold"""
   271 
   272     @abstractmethod
   273     def __init__(self, n_splits, shuffle, random_state):
   274 ... eliding lines 274-292 ...
   293 
   294     def split(self, X, y=None, groups=None):
   295 ... eliding lines 295-327 ...
   328 
   329     def get_n_splits(self, X=None, y=None, groups=None):
   330 ... eliding lines 330-348 ...
   349 
   350 
   351 class KFold(_BaseKFold):
   352     """K-Folds cross-validator
   353 
   354     Provides train/test indices to split data in train/test sets. Split
   355     dataset into k consecutive folds (without shuffling by default).
   356 
   357     Each fold is then used once as a validation while the k - 1 remaining
   358     folds form the training set.
   359 
   360     Read more in the :ref:`User Guide <cross_validation>`.
   361 
   362     Parameters
   363     ----------
   364     n_splits : int, default=5
   365         Number of folds. Must be at least 2.
   366 
   367         .. versionchanged:: 0.22
   368             ``n_splits`` default value changed from 3 to 5.
   369 
   370     shuffle : boolean, optional
   371         Whether to shuffle the data before splitting into batches.
   372 
   373     random_state : int, RandomState instance or None, optional, default=None
   374         If int, random_state is the seed used by the random number generator;
   375         If RandomState instance, random_state is the random number generator;
   376         If None, the random number generator is the RandomState instance used
   377         by `np.random`. Used when ``shuffle`` == True.
   378 
   379     Examples
   380     --------
   381     >>> import numpy as np
   382     >>> from sklearn.model_selection import KFold
   383     >>> X = np.array([[1, 2], [3, 4], [1, 2], [3, 4]])
   384     >>> y = np.array([1, 2, 3, 4])
   385     >>> kf = KFold(n_splits=2)
   386     >>> kf.get_n_splits(X)
   387     2
   388     >>> print(kf)
   389     KFold(n_splits=2, random_state=None, shuffle=False)
   390     >>> for train_index, test_index in kf.split(X):
   391     ...    print("TRAIN:", train_index, "TEST:", test_index)
   392     ...    X_train, X_test = X[train_index], X[test_index]
   393     ...    y_train, y_test = y[train_index], y[test_index]
   394     TRAIN: [2 3] TEST: [0 1]
   395     TRAIN: [0 1] TEST: [2 3]
   396 
   397     Notes
   398     -----
   399     The first ``n_samples % n_splits`` folds have size
   400     ``n_samples // n_splits + 1``, other folds have size
   401     ``n_samples // n_splits``, where ``n_samples`` is the number of samples.
   402 
   403     Randomized CV splitters may return different results for each call of
   404     split. You can make the results identical by setting ``random_state``
   405     to an integer.
   406 
   407     See also
   408     --------
   409     StratifiedKFold
   410         Takes group information into account to avoid building folds with
   411         imbalanced class distributions (for binary or multiclass
   412         classification tasks).
   413 
   414     GroupKFold: K-fold iterator variant with non-overlapping groups.
   415 
   416     RepeatedKFold: Repeats K-Fold n times.
   417     """
   418 
   419     def __init__(self, n_splits=5, shuffle=False,
   420                  random_state=None):
   421         super().__init__(n_splits, shuffle, random_state)
   422 
   423     def _iter_test_indices(self, X, y=None, groups=None):
   424 ... eliding lines 424-436 ...
   437 
   438 
   439 class GroupKFold(_BaseKFold):
   440     """K-fold iterator variant with non-overlapping groups.
   441 
   442     The same group will not appear in two different folds (the number of
   443     distinct groups has to be at least equal to the number of folds).
   444 
   445     The folds are approximately balanced in the sense that the number of
   446     distinct groups is approximately the same in each fold.
   447 
   448     Parameters
   449     ----------
   450     n_splits : int, default=5
   451         Number of folds. Must be at least 2.
   452 
   453         .. versionchanged:: 0.22
   454             ``n_splits`` default value changed from 3 to 5.
   455 
   456     Examples
   457     --------
   458     >>> import numpy as np
   459     >>> from sklearn.model_selection import GroupKFold
   460     >>> X = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
   461     >>> y = np.array([1, 2, 3, 4])
   462     >>> groups = np.array([0, 0, 2, 2])
   463     >>> group_kfold = GroupKFold(n_splits=2)
   464     >>> group_kfold.get_n_splits(X, y, groups)
   465     2
   466     >>> print(group_kfold)
   467     GroupKFold(n_splits=2)
   468     >>> for train_index, test_index in group_kfold.split(X, y, groups):
   469     ...     print("TRAIN:", train_index, "TEST:", test_index)
   470     ...     X_train, X_test = X[train_index], X[test_index]
   471     ...     y_train, y_test = y[train_index], y[test_index]
   472     ...     print(X_train, X_test, y_train, y_test)
   473     ...
   474     TRAIN: [0 1] TEST: [2 3]
   475     [[1 2]
   476      [3 4]] [[5 6]
   477      [7 8]] [1 2] [3 4]
   478     TRAIN: [2 3] TEST: [0 1]
   479     [[5 6]
   480      [7 8]] [[1 2]
   481      [3 4]] [3 4] [1 2]
   482 
   483     See also
   484     --------
   485     LeaveOneGroupOut
   486         For splitting the data according to explicit domain-specific
   487         stratification of the dataset.
   488     """
   489     def __init__(self, n_splits=5):
   490         super().__init__(n_splits, shuffle=False, random_state=None)
   491 
   492     def _iter_test_indices(self, X, y, groups):
   493 ... eliding lines 493-527 ...
   528 
   529     def split(self, X, y=None, groups=None):
   530 ... eliding lines 530-553 ...
   554 
   555 
   556 class StratifiedKFold(_BaseKFold):
   557     """Stratified K-Folds cross-validator
   558 
   559     Provides train/test indices to split data in train/test sets.
   560 
   561     This cross-validation object is a variation of KFold that returns
   562     stratified folds. The folds are made by preserving the percentage of
   563     samples for each class.
   564 
   565     Read more in the :ref:`User Guide <cross_validation>`.
   566 
   567     Parameters
   568     ----------
   569     n_splits : int, default=5
   570         Number of folds. Must be at least 2.
   571 
   572         .. versionchanged:: 0.22
   573             ``n_splits`` default value changed from 3 to 5.
   574 
   575     shuffle : boolean, optional
   576         Whether to shuffle each class's samples before splitting into batches.
   577 
   578     random_state : int, RandomState instance or None, optional, default=None
   579         If int, random_state is the seed used by the random number generator;
   580         If RandomState instance, random_state is the random number generator;
   581         If None, the random number generator is the RandomState instance used
   582         by `np.random`. Used when ``shuffle`` == True.
   583 
   584     Examples
   585     --------
   586     >>> import numpy as np
   587     >>> from sklearn.model_selection import StratifiedKFold
   588     >>> X = np.array([[1, 2], [3, 4], [1, 2], [3, 4]])
   589     >>> y = np.array([0, 0, 1, 1])
   590     >>> skf = StratifiedKFold(n_splits=2)
   591     >>> skf.get_n_splits(X, y)
   592     2
   593     >>> print(skf)
   594     StratifiedKFold(n_splits=2, random_state=None, shuffle=False)
   595     >>> for train_index, test_index in skf.split(X, y):
   596     ...    print("TRAIN:", train_index, "TEST:", test_index)
   597     ...    X_train, X_test = X[train_index], X[test_index]
   598     ...    y_train, y_test = y[train_index], y[test_index]
   599     TRAIN: [1 3] TEST: [0 2]
   600     TRAIN: [0 2] TEST: [1 3]
   601 
   602     Notes
   603     -----
   604     The implementation is designed to:
   605 
   606     * Generate test sets such that all contain the same distribution of
   607       classes, or as close as possible.
   608     * Be invariant to class label: relabelling ``y = ["Happy", "Sad"]`` to
   609       ``y = [1, 0]`` should not change the indices generated.
   610     * Preserve order dependencies in the dataset ordering, when
   611       ``shuffle=False``: all samples from class k in some test set were
   612       contiguous in y, or separated in y by samples from classes other than k.
   613     * Generate test sets where the smallest and largest differ by at most one
   614       sample.
   615 
   616     .. versionchanged:: 0.22
   617         The previous implementation did not follow the last constraint.
   618 
   619     See also
   620     --------
   621     RepeatedStratifiedKFold: Repeats Stratified K-Fold n times.
   622     """
   623 
   624 <response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's search for the `RepeatedKFold` and `RepeatedStratifiedKFold` classes in the file:
```

### ACTION
```
grep -n "class RepeatedKFold\|class RepeatedStratifiedKFold" /testbed/sklearn/model_selection/_split.py
```

### OBSERVATION
```
1167:class RepeatedKFold(_RepeatedSplits):
1220:class RepeatedStratifiedKFold(_RepeatedSplits):
```

---

## STEP 5

### RESPONSE
```
Now let's look at these classes and their parent class `_RepeatedSplits`:
```

### ACTION
```
grep -n "class _RepeatedSplits" /testbed/sklearn/model_selection/_split.py
```

### OBSERVATION
```
1066:class _RepeatedSplits(metaclass=ABCMeta):
```

---

## STEP 6

### RESPONSE
```
Let's examine the `_RepeatedSplits` class first:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 1066 1166
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/_split.py:
  1066	class _RepeatedSplits(metaclass=ABCMeta):
  1067	    """Repeated splits for an arbitrary randomized CV splitter.
  1068	
  1069	    Repeats splits for cross-validators n times with different randomization
  1070	    in each repetition.
  1071	
  1072	    Parameters
  1073	    ----------
  1074	    cv : callable
  1075	        Cross-validator class.
  1076	
  1077	    n_repeats : int, default=10
  1078	        Number of times cross-validator needs to be repeated.
  1079	
  1080	    random_state : int, RandomState instance or None, optional, default=None
  1081	        If int, random_state is the seed used by the random number generator;
  1082	        If RandomState instance, random_state is the random number generator;
  1083	        If None, the random number generator is the RandomState instance used
  1084	        by `np.random`.
  1085	
  1086	    **cvargs : additional params
  1087	        Constructor parameters for cv. Must not contain random_state
  1088	        and shuffle.
  1089	    """
  1090	    def __init__(self, cv, n_repeats=10, random_state=None, **cvargs):
  1091	        if not isinstance(n_repeats, numbers.Integral):
  1092	            raise ValueError("Number of repetitions must be of Integral type.")
  1093	
  1094	        if n_repeats <= 0:
  1095	            raise ValueError("Number of repetitions must be greater than 0.")
  1096	
  1097	        if any(key in cvargs for key in ('random_state', 'shuffle')):
  1098	            raise ValueError(
  1099	                "cvargs must not contain random_state or shuffle.")
  1100	
  1101	        self.cv = cv
  1102	        self.n_repeats = n_repeats
  1103	        self.random_state = random_state
  1104	        self.cvargs = cvargs
  1105	
  1106	    def split(self, X, y=None, groups=None):
  1107	        """Generates indices to split data into training and test set.
  1108	
  1109	        Parameters
  1110	        ----------
  1111	        X : array-like, shape (n_samples, n_features)
  1112	            Training data, where n_samples is the number of samples
  1113	            and n_features is the number of features.
  1114	
  1115	        y : array-like, of length n_samples
  1116	            The target variable for supervised learning problems.
  1117	
  1118	        groups : array-like, with shape (n_samples,), optional
  1119	            Group labels for the samples used while splitting the dataset into
  1120	            train/test set.
  1121	
  1122	        Yields
  1123	        ------
  1124	        train : ndarray
  1125	            The training set indices for that split.
  1126	
  1127	        test : ndarray
  1128	            The testing set indices for that split.
  1129	        """
  1130	        n_repeats = self.n_repeats
  1131	        rng = check_random_state(self.random_state)
  1132	
  1133	        for idx in range(n_repeats):
  1134	            cv = self.cv(random_state=rng, shuffle=True,
  1135	                         **self.cvargs)
  1136	            for train_index, test_index in cv.split(X, y, groups):
  1137	                yield train_index, test_index
  1138	
  1139	    def get_n_splits(self, X=None, y=None, groups=None):
  1140	        """Returns the number of splitting iterations in the cross-validator
  1141	
  1142	        Parameters
  1143	        ----------
  1144	        X : object
  1145	            Always ignored, exists for compatibility.
  1146	            ``np.zeros(n_samples)`` may be used as a placeholder.
  1147	
  1148	        y : object
  1149	            Always ignored, exists for compatibility.
  1150	            ``np.zeros(n_samples)`` may be used as a placeholder.
  1151	
  1152	        groups : array-like, with shape (n_samples,), optional
  1153	            Group labels for the samples used while splitting the dataset into
  1154	            train/test set.
  1155	
  1156	        Returns
  1157	        -------
  1158	        n_splits : int
  1159	            Returns the number of splitting iterations in the cross-validator.
  1160	        """
  1161	        rng = check_random_state(self.random_state)
  1162	        cv = self.cv(random_state=rng, shuffle=True,
  1163	                     **self.cvargs)
  1164	        return cv.get_n_splits(X, y, groups) * self.n_repeats
  1165	
  1166
```

---

## STEP 7

### RESPONSE
```
Now let's look at the `RepeatedKFold` class:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 1167 1219
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/_split.py:
  1167	class RepeatedKFold(_RepeatedSplits):
  1168	    """Repeated K-Fold cross validator.
  1169	
  1170	    Repeats K-Fold n times with different randomization in each repetition.
  1171	
  1172	    Read more in the :ref:`User Guide <cross_validation>`.
  1173	
  1174	    Parameters
  1175	    ----------
  1176	    n_splits : int, default=5
  1177	        Number of folds. Must be at least 2.
  1178	
  1179	    n_repeats : int, default=10
  1180	        Number of times cross-validator needs to be repeated.
  1181	
  1182	    random_state : int, RandomState instance or None, optional, default=None
  1183	        If int, random_state is the seed used by the random number generator;
  1184	        If RandomState instance, random_state is the random number generator;
  1185	        If None, the random number generator is the RandomState instance used
  1186	        by `np.random`.
  1187	
  1188	    Examples
  1189	    --------
  1190	    >>> import numpy as np
  1191	    >>> from sklearn.model_selection import RepeatedKFold
  1192	    >>> X = np.array([[1, 2], [3, 4], [1, 2], [3, 4]])
  1193	    >>> y = np.array([0, 0, 1, 1])
  1194	    >>> rkf = RepeatedKFold(n_splits=2, n_repeats=2, random_state=2652124)
  1195	    >>> for train_index, test_index in rkf.split(X):
  1196	    ...     print("TRAIN:", train_index, "TEST:", test_index)
  1197	    ...     X_train, X_test = X[train_index], X[test_index]
  1198	    ...     y_train, y_test = y[train_index], y[test_index]
  1199	    ...
  1200	    TRAIN: [0 1] TEST: [2 3]
  1201	    TRAIN: [2 3] TEST: [0 1]
  1202	    TRAIN: [1 2] TEST: [0 3]
  1203	    TRAIN: [0 3] TEST: [1 2]
  1204	
  1205	    Notes
  1206	    -----
  1207	    Randomized CV splitters may return different results for each call of
  1208	    split. You can make the results identical by setting ``random_state``
  1209	    to an integer.
  1210	
  1211	    See also
  1212	    --------
  1213	    RepeatedStratifiedKFold: Repeats Stratified K-Fold n times.
  1214	    """
  1215	    def __init__(self, n_splits=5, n_repeats=10, random_state=None):
  1216	        super().__init__(
  1217	            KFold, n_repeats, random_state, n_splits=n_splits)
  1218	
  1219
```

---

## STEP 8

### RESPONSE
```
And now let's look at the `RepeatedStratifiedKFold` class:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 1220 1272
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/_split.py:
  1220	class RepeatedStratifiedKFold(_RepeatedSplits):
  1221	    """Repeated Stratified K-Fold cross validator.
  1222	
  1223	    Repeats Stratified K-Fold n times with different randomization in each
  1224	    repetition.
  1225	
  1226	    Read more in the :ref:`User Guide <cross_validation>`.
  1227	
  1228	    Parameters
  1229	    ----------
  1230	    n_splits : int, default=5
  1231	        Number of folds. Must be at least 2.
  1232	
  1233	    n_repeats : int, default=10
  1234	        Number of times cross-validator needs to be repeated.
  1235	
  1236	    random_state : None, int or RandomState, default=None
  1237	        Random state to be used to generate random state for each
  1238	        repetition.
  1239	
  1240	    Examples
  1241	    --------
  1242	    >>> import numpy as np
  1243	    >>> from sklearn.model_selection import RepeatedStratifiedKFold
  1244	    >>> X = np.array([[1, 2], [3, 4], [1, 2], [3, 4]])
  1245	    >>> y = np.array([0, 0, 1, 1])
  1246	    >>> rskf = RepeatedStratifiedKFold(n_splits=2, n_repeats=2,
  1247	    ...     random_state=36851234)
  1248	    >>> for train_index, test_index in rskf.split(X, y):
  1249	    ...     print("TRAIN:", train_index, "TEST:", test_index)
  1250	    ...     X_train, X_test = X[train_index], X[test_index]
  1251	    ...     y_train, y_test = y[train_index], y[test_index]
  1252	    ...
  1253	    TRAIN: [1 2] TEST: [0 3]
  1254	    TRAIN: [0 3] TEST: [1 2]
  1255	    TRAIN: [1 3] TEST: [0 2]
  1256	    TRAIN: [0 2] TEST: [1 3]
  1257	
  1258	    Notes
  1259	    -----
  1260	    Randomized CV splitters may return different results for each call of
  1261	    split. You can make the results identical by setting ``random_state``
  1262	    to an integer.
  1263	
  1264	    See also
  1265	    --------
  1266	    RepeatedKFold: Repeats K-Fold n times.
  1267	    """
  1268	    def __init__(self, n_splits=5, n_repeats=10, random_state=None):
  1269	        super().__init__(
  1270	            StratifiedKFold, n_repeats, random_state, n_splits=n_splits)
  1271	
  1272
```

---

## STEP 9

### RESPONSE
```
Let's also look at the `_build_repr` function that's used in the `__repr__` method of the `BaseCrossValidator` class:
```

### ACTION
```
grep -n "_build_repr" /testbed/sklearn/model_selection/_split.py
```

### OBSERVATION
```
106:        return _build_repr(self)
1344:        return _build_repr(self)
2138:def _build_repr(self):
```

---

## STEP 10

### RESPONSE
```
Let's look at the `_build_repr` function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 2138 2150
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/_split.py:
  2138	def _build_repr(self):
  2139	    # XXX This is copied from BaseEstimator's get_params
  2140	    cls = self.__class__
  2141	    init = getattr(cls.__init__, 'deprecated_original', cls.__init__)
  2142	    # Ignore varargs, kw and default values and pop self
  2143	    init_signature = signature(init)
  2144	    # Consider the constructor parameters excluding 'self'
  2145	    if init is object.__init__:
  2146	        args = []
  2147	    else:
  2148	        args = sorted([p.name for p in init_signature.parameters.values()
  2149	                       if p.name != 'self' and p.kind != p.VAR_KEYWORD])
  2150	    class_name = self.__class__.__name__
```

---

## STEP 11

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 2150 2160
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/_split.py:
  2150	    class_name = self.__class__.__name__
  2151	    params = dict()
  2152	    for key in args:
  2153	        # We need deprecation warnings to always be on in order to
  2154	        # catch deprecated param values.
  2155	        # This is set in utils/__init__.py but it gets overwritten
  2156	        # when running under python3 somehow.
  2157	        warnings.simplefilter("always", DeprecationWarning)
  2158	        try:
  2159	            with warnings.catch_warnings(record=True) as w:
  2160	                value = getattr(self, key, None)
```

---

## STEP 12

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 2160 2170
```

### OBSERVATION
```
Invalid `view_range`: [2160, 2170]. Its second element `2170` should be smaller than the number of lines in the file: `2169`
```

---

## STEP 13

### ACTION
```
str_replace_editor view /testbed/sklearn/model_selection/_split.py --view_range 2160 2169
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/model_selection/_split.py:
  2160	                value = getattr(self, key, None)
  2161	            if len(w) and w[0].category == DeprecationWarning:
  2162	                # if the parameter is deprecated, don't show it
  2163	                continue
  2164	        finally:
  2165	            warnings.filters.pop(0)
  2166	        params[key] = value
  2167	
  2168	    return '%s(%s)' % (class_name, _pprint(params, offset=len(class_name)))
  2169
```

---

## STEP 14

### RESPONSE
```
Based on my analysis, I've identified the issue. The problem is that the `RepeatedKFold` and `RepeatedStratifiedKFold` classes inherit from `_RepeatedSplits`, but they don't have a `__repr__` method defined. The `BaseCrossValidator` class has a `__repr__` method that calls `_build_repr(self)`, but `_RepeatedSplits` doesn't inherit from `BaseCrossValidator` and doesn't have its own `__repr__` method.

To fix this issue, we need to add a `__repr__` method to the `_RepeatedSplits` class or to both the `RepeatedKFold` and `RepeatedStratifiedKFold` classes that calls `_build_repr(self)`.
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

## STEP 15

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/model_selection/_split.py b/sklearn/model_selection/_split.py
--- a/sklearn/model_selection/_split.py
+++ b/sklearn/model_selection/_split.py
@@ -1163,6 +1163,9 @@ def get_n_splits(self, X=None, y=None, groups=None):
                      **self.cvargs)
         return cv.get_n_splits(X, y, groups) * self.n_repeats
 
+    def __repr__(self):
+        return _build_repr(self)
+
 
 class RepeatedKFold(_RepeatedSplits):
     """Repeated K-Fold cross validator.
@@ -2158,6 +2161,8 @@ def _build_repr(self):
         try:
             with warnings.catch_warnings(record=True) as w:
                 value = getattr(self, key, None)
+                if value is None and hasattr(self, 'cvargs'):
+                    value = self.cvargs.get(key, None)
             if len(w) and w[0].category == DeprecationWarning:
                 # if the parameter is deprecated, don't show it
                 continue

```

