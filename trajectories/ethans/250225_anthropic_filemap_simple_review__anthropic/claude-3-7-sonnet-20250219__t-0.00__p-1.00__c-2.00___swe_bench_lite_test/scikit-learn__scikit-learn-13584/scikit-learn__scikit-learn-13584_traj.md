# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-13584

## Problem Statement
```
bug in print_changed_only in new repr: vector values
```python
import sklearn
import numpy as np
from sklearn.linear_model import LogisticRegressionCV
sklearn.set_config(print_changed_only=True)
print(LogisticRegressionCV(Cs=np.array([0.1, 1])))
```
> ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()

ping @NicolasHug 


```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the bug in the `print_changed_only` functionality for vector values in the scikit-learn repository. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the relevant files:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -i "repr\|print\|config" | head -20
```

### OBSERVATION
```
/testbed/examples/plot_changed_only_pprint_parameter.py
/testbed/examples/preprocessing/plot_discretization_strategies.py
/testbed/examples/preprocessing/plot_discretization.py
/testbed/examples/preprocessing/plot_map_data_to_normal.py
/testbed/examples/preprocessing/plot_scaling_importance.py
/testbed/examples/preprocessing/plot_all_scaling.py
/testbed/examples/preprocessing/plot_function_transformer.py
/testbed/examples/preprocessing/plot_discretization_classification.py
/testbed/sklearn/tests/test_config.py
/testbed/sklearn/_config.py
/testbed/sklearn/utils/tests/test_pprint.py
/testbed/sklearn/utils/_pprint.py
/testbed/sklearn/preprocessing/tests/test_encoders.py
/testbed/sklearn/preprocessing/tests/test_imputation.py
/testbed/sklearn/preprocessing/tests/test_common.py
/testbed/sklearn/preprocessing/tests/__init__.py
/testbed/sklearn/preprocessing/tests/test_base.py
/testbed/sklearn/preprocessing/tests/test_discretization.py
/testbed/sklearn/preprocessing/tests/test_data.py
/testbed/sklearn/preprocessing/tests/test_label.py
```

---

## STEP 2

### RESPONSE
```
Let's look at the `_config.py` file since it's likely related to the `print_changed_only` setting:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/_config.py
```

### OBSERVATION
```
ERROR:
  Here's the result of running `cat -n` on /testbed/sklearn/_config.py:
       1	"""Global configuration state and functions for management
       2	"""
       3	import os
       4	from contextlib import contextmanager as contextmanager
       5	
       6	_global_config = {
       7	    'assume_finite': bool(os.environ.get('SKLEARN_ASSUME_FINITE', False)),
       8	    'working_memory': int(os.environ.get('SKLEARN_WORKING_MEMORY', 1024)),
       9	    'print_changed_only': False,
      10	}
      11	
      12	
      13	def get_config():
      14	    """Retrieve current values for configuration set by :func:`set_config`
      15	
      16	    Returns
      17	    -------
      18	    config : dict
      19	        Keys are parameter names that can be passed to :func:`set_config`.
      20	    """
      21	    return _global_config.copy()
      22	
      23	
      24	def set_config(assume_finite=None, working_memory=None,
      25	               print_changed_only=None):
      26	    """Set global scikit-learn configuration
      27	
      28	    .. versionadded:: 0.19
      29	
      30	    Parameters
      31	    ----------
      32	    assume_finite : bool, optional
      33	        If True, validation for finiteness will be skipped,
      34	        saving time, but leading to potential crashes. If
      35	        False, validation for finiteness will be performed,
      36	        avoiding error.  Global default: False.
      37	
      38	        .. versionadded:: 0.19
      39	
      40	    working_memory : int, optional
      41	        If set, scikit-learn will attempt to limit the size of temporary arrays
      42	        to this number of MiB (per job when parallelised), often saving both
      43	        computation time and memory on expensive operations that can be
      44	        performed in chunks. Global default: 1024.
      45	
      46	        .. versionadded:: 0.20
      47	
      48	    print_changed_only : bool, optional
      49	        If True, only the parameters that were set to non-default
      50	        values will be printed when printing an estimator. For example,
      51	        ``print(SVC())`` while True will only print 'SVC()' while the default
      52	        behaviour would be to print 'SVC(C=1.0, cache_size=200, ...)' with
      53	        all the non-changed parameters.
      54	
      55	        .. versionadded:: 0.21
      56	    """
      57	    if assume_finite is not None:
      58	        _global_config['assume_finite'] = assume_finite
      59	    if working_memory is not None:
      60	        _global_config['working_memory'] = working_memory
      61	    if print_changed_only is not None:
      62	        _global_config['print_changed_only'] = print_changed_only
      63	
      64	
      65	@contextmanager
      66	def config_context(**new_config):
      67	    """Context manager for global scikit-learn configuration
      68	
      69	    Parameters
      70	    ----------
      71	    assume_finite : bool, optional
      72	        If True, validation for finiteness will be skipped,
      73	        saving time, but leading to potential crashes. If
      74	        False, validation for finiteness will be performed,
      75	        avoiding error.  Global default: False.
      76	
      77	    working_memory : int, optional
      78	        If set, scikit-learn will attempt to limit the size of temporary arrays
      79	        to this number of MiB (per job when parallelised), often saving both
      80	        computation time and memory on expensive operations that can be
      81	        performed in chunks. Global default: 1024.
      82	
      83	    Notes
      84	    -----
      85	    All settings, not just those presently modified, will be returned to
      86	    their previous values when the context manager is exited. This is not
      87	    thread-safe.
      88	
      89	    Examples
      90	    --------
      91	    >>> import sklearn
      92	    >>> from sklearn.utils.validation import assert_all_finite
      93	    >>> with sklearn.config_context(assume_finite=True):
      94	    ...     assert_all_finite([float('nan')])
      95	    >>> with sklearn.config_context(assume_finite=True):
      96	    ...     with sklearn.config_context(assume_finite=False):
      97	    ...         assert_all_finite([float('nan')])
      98	    ... # doctest: +ELLIPSIS
      99	    Traceback (most recent call last):
     100	    ...
     101	    ValueError: Input contains NaN, ...
     102	    """
     103	    old_config = get_config().copy()
     104	    set_config(**new_config)
     105	
     106	    try:
     107	        yield
     108	    finally:
     109	        set_config(**old_config)
     110
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the `_pprint.py` file which is likely responsible for the pretty printing functionality:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/_pprint.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """This module contains the _EstimatorPrettyPrinter class used in
     2 BaseEstimator.__repr__ for pretty-printing estimators"""
     3 
     4 # Copyright (c) 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010,
     5 # 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018 Python Software Foundation;
     6 # All Rights Reserved
     7 
     8 # Authors: Fred L. Drake, Jr. <fdrake@acm.org> (built-in CPython pprint module)
     9 #          Nicolas Hug (scikit-learn specific changes)
    10 
    11 # License: PSF License version 2 (see below)
    12 
    13 # PYTHON SOFTWARE FOUNDATION LICENSE VERSION 2
    14 # --------------------------------------------
    15 
    16 # 1. This LICENSE AGREEMENT is between the Python Software Foundation ("PSF"),
    17 # and the Individual or Organization ("Licensee") accessing and otherwise
    18 # using this software ("Python") in source or binary form and its associated
    19 # documentation.
    20 
    21 # 2. Subject to the terms and conditions of this License Agreement, PSF hereby
    22 # grants Licensee a nonexclusive, royalty-free, world-wide license to
    23 # reproduce, analyze, test, perform and/or display publicly, prepare
    24 # derivative works, distribute, and otherwise use Python alone or in any
    25 # derivative version, provided, however, that PSF's License Agreement and
    26 # PSF's notice of copyright, i.e., "Copyright (c) 2001, 2002, 2003, 2004,
    27 # 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016,
    28 # 2017, 2018 Python Software Foundation; All Rights Reserved" are retained in
    29 # Python alone or in any derivative version prepared by Licensee.
    30 
    31 # 3. In the event Licensee prepares a derivative work that is based on or
    32 # incorporates Python or any part thereof, and wants to make the derivative
    33 # work available to others as provided herein, then Licensee hereby agrees to
    34 # include in any such work a brief summary of the changes made to Python.
    35 
    36 # 4. PSF is making Python available to Licensee on an "AS IS" basis. PSF MAKES
    37 # NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED. BY WAY OF EXAMPLE, BUT
    38 # NOT LIMITATION, PSF MAKES NO AND DISCLAIMS ANY REPRESENTATION OR WARRANTY OF
    39 # MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF
    40 # PYTHON WILL NOT INFRINGE ANY THIRD PARTY RIGHTS.
    41 
    42 # 5. PSF SHALL NOT BE LIABLE TO LICENSEE OR ANY OTHER USERS OF PYTHON FOR ANY
    43 # INCIDENTAL, SPECIAL, OR CONSEQUENTIAL DAMAGES OR LOSS AS A RESULT OF
    44 # MODIFYING, DISTRIBUTING, OR OTHERWISE USING PYTHON, OR ANY DERIVATIVE
    45 # THEREOF, EVEN IF ADVISED OF THE POSSIBILITY THEREOF.
    46 
    47 # 6. This License Agreement will automatically terminate upon a material
    48 # breach of its terms and conditions.
    49 
    50 # 7. Nothing in this License Agreement shall be deemed to create any
    51 # relationship of agency, partnership, or joint venture between PSF and
    52 # Licensee. This License Agreement does not grant permission to use PSF
    53 # trademarks or trade name in a trademark sense to endorse or promote products
    54 # or services of Licensee, or any third party.
    55 
    56 # 8. By copying, installing or otherwise using Python, Licensee agrees to be
    57 # bound by the terms and conditions of this License Agreement.
    58 
    59 
    60 # Brief summary of changes to original code:
    61 # - "compact" parameter is supported for dicts, not just lists or tuples
    62 # - estimators have a custom handler, they're not just treated as objects
    63 # - long sequences (lists, tuples, dict items) with more than N elements are
    64 #   shortened using ellipsis (', ...') at the end.
    65 
    66 from inspect import signature
    67 import pprint
    68 from collections import OrderedDict
    69 
    70 from ..base import BaseEstimator
    71 from .._config import get_config
    72 from . import is_scalar_nan
    73 
    74 
    75 class KeyValTuple(tuple):
    76     """Dummy class for correctly rendering key-value tuples from dicts."""
    77     def __repr__(self):
    78         # needed for _dispatch[tuple.__repr__] not to be overridden
    79         return super().__repr__()
    80 
    81 
    82 class KeyValTupleParam(KeyValTuple):
    83     """Dummy class for correctly rendering key-value tuples from parameters."""
    84     pass
    85 
    86 
    87 def _changed_params(estimator):
    88 ... eliding lines 88-101 ...
   102 
   103 
   104 class _EstimatorPrettyPrinter(pprint.PrettyPrinter):
   105     """Pretty Printer class for estimator objects.
   106 
   107     This extends the pprint.PrettyPrinter class, because:
   108     - we need estimators to be printed with their parameters, e.g.
   109       Estimator(param1=value1, ...) which is not supported by default.
   110     - the 'compact' parameter of PrettyPrinter is ignored for dicts, which
   111       may lead to very long representations that we want to avoid.
   112 
   113     Quick overview of pprint.PrettyPrinter (see also
   114     https://stackoverflow.com/questions/49565047/pprint-with-hex-numbers):
   115 
   116     - the entry point is the _format() method which calls format() (overridden
   117       here)
   118     - format() directly calls _safe_repr() for a first try at rendering the
   119       object
   120     - _safe_repr formats the whole object reccursively, only calling itself,
   121       not caring about line length or anything
   122     - back to _format(), if the output string is too long, _format() then calls
   123       the appropriate _pprint_TYPE() method (e.g. _pprint_list()) depending on
   124       the type of the object. This where the line length and the compact
   125       parameters are taken into account.
   126     - those _pprint_TYPE() methods will internally use the format() method for
   127       rendering the nested objects of an object (e.g. the elements of a list)
   128 
   129     In the end, everything has to be implemented twice: in _safe_repr and in
   130     the custom _pprint_TYPE methods. Unfortunately PrettyPrinter is really not
   131     straightforward to extend (especially when we want a compact output), so
   132     the code is a bit convoluted.
   133 
   134     This class overrides:
   135     - format() to support the changed_only parameter
   136     - _safe_repr to support printing of estimators (for when they fit on a
   137       single line)
   138     - _format_dict_items so that dict are correctly 'compacted'
   139     - _format_items so that ellipsis is used on long lists and tuples
   140 
   141     When estimators cannot be printed on a single line, the builtin _format()
   142     will call _pprint_estimator() because it was registered to do so (see
   143     _dispatch[BaseEstimator.__repr__] = _pprint_estimator).
   144 
   145     both _format_dict_items() and _pprint_estimator() use the
   146     _format_params_or_dict_items() method that will format parameters and
   147     key-value pairs respecting the compact parameter. This method needs another
   148     subroutine _pprint_key_val_tuple() used when a parameter or a key-value
   149     pair is too long to fit on a single line. This subroutine is called in
   150     _format() and is registered as well in the _dispatch dict (just like
   151     _pprint_estimator). We had to create the two classes KeyValTuple and
   152     KeyValTupleParam for this.
   153     """
   154 
   155     def __init__(self, indent=1, width=80, depth=None, stream=None, *,
   156                  compact=False, indent_at_name=True,
   157                  n_max_elements_to_show=None):
   158 ... eliding lines 158-166 ...
   167 
   168     def format(self, object, context, maxlevels, level):
   169         return _safe_repr(object, context, maxlevels, level,
   170                           changed_only=self._changed_only)
   171 
   172     def _pprint_estimator(self, object, stream, indent, allowance, context,
   173                           level):
   174 ... eliding lines 174-188 ...
   189 
   190     def _format_dict_items(self, items, stream, indent, allowance, context,
   191                            level):
   192         return self._format_params_or_dict_items(
   193             items, stream, indent, allowance, context, level, is_dict=True)
   194 
   195     def _format_params(self, items, stream, indent, allowance, context, level):
   196         return self._format_params_or_dict_items(
   197             items, stream, indent, allowance, context, level, is_dict=False)
   198 
   199     def _format_params_or_dict_items(self, object, stream, indent, allowance,
   200                                      context, level, is_dict):
   201 ... eliding lines 201-258 ...
   259 
   260     def _format_items(self, items, stream, indent, allowance, context, level):
   261 ... eliding lines 261-307 ...
   308 
   309     def _pprint_key_val_tuple(self, object, stream, indent, allowance, context,
   310                               level):
   311 ... eliding lines 311-322 ...
   323 
   324     # Note: need to copy _dispatch to prevent instances of the builtin
   325     # PrettyPrinter class to call methods of _EstimatorPrettyPrinter (see issue
   326     # 12906)
   327     _dispatch = pprint.PrettyPrinter._dispatch.copy()
   328     _dispatch[BaseEstimator.__repr__] = _pprint_estimator
   329     _dispatch[KeyValTuple.__repr__] = _pprint_key_val_tuple
   330 
   331 
   332 def _safe_repr(object, context, maxlevels, level, changed_only=False):
   333 ... eliding lines 333-435 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the `_safe_repr` function in more detail, as it's likely where the issue is occurring:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/_pprint.py  --view_range 332 380
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/_pprint.py:
   332	def _safe_repr(object, context, maxlevels, level, changed_only=False):
   333	    """Same as the builtin _safe_repr, with added support for Estimator
   334	    objects."""
   335	    typ = type(object)
   336	
   337	    if typ in pprint._builtin_scalars:
   338	        return repr(object), True, False
   339	
   340	    r = getattr(typ, "__repr__", None)
   341	    if issubclass(typ, dict) and r is dict.__repr__:
   342	        if not object:
   343	            return "{}", True, False
   344	        objid = id(object)
   345	        if maxlevels and level >= maxlevels:
   346	            return "{...}", False, objid in context
   347	        if objid in context:
   348	            return pprint._recursion(object), False, True
   349	        context[objid] = 1
   350	        readable = True
   351	        recursive = False
   352	        components = []
   353	        append = components.append
   354	        level += 1
   355	        saferepr = _safe_repr
   356	        items = sorted(object.items(), key=pprint._safe_tuple)
   357	        for k, v in items:
   358	            krepr, kreadable, krecur = saferepr(
   359	                k, context, maxlevels, level, changed_only=changed_only)
   360	            vrepr, vreadable, vrecur = saferepr(
   361	                v, context, maxlevels, level, changed_only=changed_only)
   362	            append("%s: %s" % (krepr, vrepr))
   363	            readable = readable and kreadable and vreadable
   364	            if krecur or vrecur:
   365	                recursive = True
   366	        del context[objid]
   367	        return "{%s}" % ", ".join(components), readable, recursive
   368	
   369	    if (issubclass(typ, list) and r is list.__repr__) or \
   370	       (issubclass(typ, tuple) and r is tuple.__repr__):
   371	        if issubclass(typ, list):
   372	            if not object:
   373	                return "[]", True, False
   374	            format = "[%s]"
   375	        elif len(object) == 1:
   376	            format = "(%s,)"
   377	        else:
   378	            if not object:
   379	                return "()", True, False
   380	            format = "(%s)"
```

---

## STEP 5

### RESPONSE
```
Let's continue looking at the rest of the `_safe_repr` function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/_pprint.py  --view_range 380 430
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/_pprint.py:
   380	            format = "(%s)"
   381	        objid = id(object)
   382	        if maxlevels and level >= maxlevels:
   383	            return format % "...", False, objid in context
   384	        if objid in context:
   385	            return pprint._recursion(object), False, True
   386	        context[objid] = 1
   387	        readable = True
   388	        recursive = False
   389	        components = []
   390	        append = components.append
   391	        level += 1
   392	        for o in object:
   393	            orepr, oreadable, orecur = _safe_repr(
   394	                o, context, maxlevels, level, changed_only=changed_only)
   395	            append(orepr)
   396	            if not oreadable:
   397	                readable = False
   398	            if orecur:
   399	                recursive = True
   400	        del context[objid]
   401	        return format % ", ".join(components), readable, recursive
   402	
   403	    if issubclass(typ, BaseEstimator):
   404	        objid = id(object)
   405	        if maxlevels and level >= maxlevels:
   406	            return "{...}", False, objid in context
   407	        if objid in context:
   408	            return pprint._recursion(object), False, True
   409	        context[objid] = 1
   410	        readable = True
   411	        recursive = False
   412	        if changed_only:
   413	            params = _changed_params(object)
   414	        else:
   415	            params = object.get_params(deep=False)
   416	        components = []
   417	        append = components.append
   418	        level += 1
   419	        saferepr = _safe_repr
   420	        items = sorted(params.items(), key=pprint._safe_tuple)
   421	        for k, v in items:
   422	            krepr, kreadable, krecur = saferepr(
   423	                k, context, maxlevels, level, changed_only=changed_only)
   424	            vrepr, vreadable, vrecur = saferepr(
   425	                v, context, maxlevels, level, changed_only=changed_only)
   426	            append("%s=%s" % (krepr.strip("'"), vrepr))
   427	            readable = readable and kreadable and vreadable
   428	            if krecur or vrecur:
   429	                recursive = True
   430	        del context[objid]
```

---

## STEP 6

### RESPONSE
```
Let's see the rest of the function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/_pprint.py  --view_range 430 480
```

### OBSERVATION
```
Invalid `view_range`: [430, 480]. Its second element `480` should be smaller than the number of lines in the file: `436`
```

---

## STEP 7

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/_pprint.py  --view_range 430 436
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/_pprint.py:
   430	        del context[objid]
   431	        return ("%s(%s)" % (typ.__name__, ", ".join(components)), readable,
   432	                recursive)
   433	
   434	    rep = repr(object)
   435	    return rep, (rep and not rep.startswith('<')), False
   436
```

---

## STEP 8

### RESPONSE
```
Now, let's look at the `_changed_params` function which is likely where the issue is occurring:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/_pprint.py  --view_range 87 102
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/_pprint.py:
    87	def _changed_params(estimator):
    88	    """Return dict (param_name: value) of parameters that were given to
    89	    estimator with non-default values."""
    90	
    91	    params = estimator.get_params(deep=False)
    92	    filtered_params = {}
    93	    init_func = getattr(estimator.__init__, 'deprecated_original',
    94	                        estimator.__init__)
    95	    init_params = signature(init_func).parameters
    96	    init_params = {name: param.default for name, param in init_params.items()}
    97	    for k, v in params.items():
    98	        if (v != init_params[k] and
    99	                not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
   100	            filtered_params[k] = v
   101	    return filtered_params
   102
```

---

## STEP 9

### RESPONSE
```
Let's also look at the `is_scalar_nan` function:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "def is_scalar_nan" | head -1
```

### OBSERVATION
```
/testbed/sklearn/utils/__init__.py
```

---

## STEP 10

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/__init__.py  --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/__init__.py:
     1	"""
     2	The :mod:`sklearn.utils` module includes various utilities.
     3	"""
     4	from collections.abc import Sequence
     5	import numbers
     6	import platform
     7	import struct
     8	
     9	import warnings
    10	import numpy as np
    11	from scipy.sparse import issparse
    12	
    13	from .murmurhash import murmurhash3_32
    14	from .class_weight import compute_class_weight, compute_sample_weight
    15	from . import _joblib
    16	from ..exceptions import DataConversionWarning
    17	from .deprecation import deprecated
    18	from .validation import (as_float_array,
    19	                         assert_all_finite,
    20	                         check_random_state, column_or_1d, check_array,
    21	                         check_consistent_length, check_X_y, indexable,
    22	                         check_symmetric, check_scalar)
    23	from .. import get_config
    24	
    25	
    26	# Do not deprecate parallel_backend and register_parallel_backend as they are
    27	# needed to tune `scikit-learn` behavior and have different effect if called
    28	# from the vendored version or or the site-package version. The other are
    29	# utilities that are independent of scikit-learn so they are not part of
    30	# scikit-learn public API.
    31	parallel_backend = _joblib.parallel_backend
    32	register_parallel_backend = _joblib.register_parallel_backend
    33	
    34	# deprecate the joblib API in sklearn in favor of using directly joblib
    35	msg = ("deprecated in version 0.20.1 to be removed in version 0.23. "
    36	       "Please import this functionality directly from joblib, which can "
    37	       "be installed with: pip install joblib.")
    38	deprecate = deprecated(msg)
    39	
    40	delayed = deprecate(_joblib.delayed)
    41	cpu_count = deprecate(_joblib.cpu_count)
    42	hash = deprecate(_joblib.hash)
    43	effective_n_jobs = deprecate(_joblib.effective_n_jobs)
    44	
    45	
    46	# for classes, deprecated will change the object in _joblib module so we need
    47	# to subclass them.
    48	@deprecate
    49	class Memory(_joblib.Memory):
    50	    pass
```

---

## STEP 11

### RESPONSE
```
Let's continue searching for the `is_scalar_nan` function:
```

### ACTION
```
grep -r "def is_scalar_nan" /testbed
```

### OBSERVATION
```
/testbed/sklearn/utils/__init__.py:def is_scalar_nan(x):
```

---

## STEP 12

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/__init__.py  --view_range 50 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/__init__.py:
    50	    pass
    51	
    52	
    53	@deprecate
    54	class Parallel(_joblib.Parallel):
    55	    pass
    56	
    57	
    58	__all__ = ["murmurhash3_32", "as_float_array",
    59	           "assert_all_finite", "check_array",
    60	           "check_random_state",
    61	           "compute_class_weight", "compute_sample_weight",
    62	           "column_or_1d", "safe_indexing",
    63	           "check_consistent_length", "check_X_y", "check_scalar", 'indexable',
    64	           "check_symmetric", "indices_to_mask", "deprecated",
    65	           "cpu_count", "Parallel", "Memory", "delayed", "parallel_backend",
    66	           "register_parallel_backend", "hash", "effective_n_jobs",
    67	           "resample", "shuffle"]
    68	
    69	IS_PYPY = platform.python_implementation() == 'PyPy'
    70	_IS_32BIT = 8 * struct.calcsize("P") == 32
    71	
    72	
    73	class Bunch(dict):
    74	    """Container object for datasets
    75	
    76	    Dictionary-like object that exposes its keys as attributes.
    77	
    78	    >>> b = Bunch(a=1, b=2)
    79	    >>> b['b']
    80	    2
    81	    >>> b.b
    82	    2
    83	    >>> b.a = 3
    84	    >>> b['a']
    85	    3
    86	    >>> b.c = 6
    87	    >>> b['c']
    88	    6
    89	
    90	    """
    91	
    92	    def __init__(self, **kwargs):
    93	        super().__init__(kwargs)
    94	
    95	    def __setattr__(self, key, value):
    96	        self[key] = value
    97	
    98	    def __dir__(self):
    99	        return self.keys()
   100
```

---

## STEP 13

### RESPONSE
```
Let's continue searching for the `is_scalar_nan` function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/__init__.py  --view_range 100 150
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/__init__.py:
   100	
   101	    def __getattr__(self, key):
   102	        try:
   103	            return self[key]
   104	        except KeyError:
   105	            raise AttributeError(key)
   106	
   107	    def __setstate__(self, state):
   108	        # Bunch pickles generated with scikit-learn 0.16.* have an non
   109	        # empty __dict__. This causes a surprising behaviour when
   110	        # loading these pickles scikit-learn 0.17: reading bunch.key
   111	        # uses __dict__ but assigning to bunch.key use __setattr__ and
   112	        # only changes bunch['key']. More details can be found at:
   113	        # https://github.com/scikit-learn/scikit-learn/issues/6196.
   114	        # Overriding __setstate__ to be a noop has the effect of
   115	        # ignoring the pickled __dict__
   116	        pass
   117	
   118	
   119	def safe_mask(X, mask):
   120	    """Return a mask which is safe to use on X.
   121	
   122	    Parameters
   123	    ----------
   124	    X : {array-like, sparse matrix}
   125	        Data on which to apply mask.
   126	
   127	    mask : array
   128	        Mask to be used on X.
   129	
   130	    Returns
   131	    -------
   132	        mask
   133	    """
   134	    mask = np.asarray(mask)
   135	    if np.issubdtype(mask.dtype, np.signedinteger):
   136	        return mask
   137	
   138	    if hasattr(X, "toarray"):
   139	        ind = np.arange(mask.shape[0])
   140	        mask = ind[mask]
   141	    return mask
   142	
   143	
   144	def axis0_safe_slice(X, mask, len_mask):
   145	    """
   146	    This mask is safer than safe_mask since it returns an
   147	    empty array, when a sparse matrix is sliced with a boolean mask
   148	    with all False, instead of raising an unhelpful error in older
   149	    versions of SciPy.
   150
```

---

## STEP 14

### RESPONSE
```
Let's continue searching for the `is_scalar_nan` function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/__init__.py  --view_range 150 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/__init__.py:
   150	
   151	    See: https://github.com/scipy/scipy/issues/5361
   152	
   153	    Also note that we can avoid doing the dot product by checking if
   154	    the len_mask is not zero in _huber_loss_and_gradient but this
   155	    is not going to be the bottleneck, since the number of outliers
   156	    and non_outliers are typically non-zero and it makes the code
   157	    tougher to follow.
   158	
   159	    Parameters
   160	    ----------
   161	    X : {array-like, sparse matrix}
   162	        Data on which to apply mask.
   163	
   164	    mask : array
   165	        Mask to be used on X.
   166	
   167	    len_mask : int
   168	        The length of the mask.
   169	
   170	    Returns
   171	    -------
   172	        mask
   173	    """
   174	    if len_mask != 0:
   175	        return X[safe_mask(X, mask), :]
   176	    return np.zeros(shape=(0, X.shape[1]))
   177	
   178	
   179	def safe_indexing(X, indices):
   180	    """Return items or rows from X using indices.
   181	
   182	    Allows simple indexing of lists or arrays.
   183	
   184	    Parameters
   185	    ----------
   186	    X : array-like, sparse-matrix, list, pandas.DataFrame, pandas.Series.
   187	        Data from which to sample rows or items.
   188	    indices : array-like of int
   189	        Indices according to which X will be subsampled.
   190	
   191	    Returns
   192	    -------
   193	    subset
   194	        Subset of X on first axis
   195	
   196	    Notes
   197	    -----
   198	    CSR, CSC, and LIL sparse matrices are supported. COO sparse matrices are
   199	    not supported.
   200	    """
```

---

## STEP 15

### RESPONSE
```
Let's continue searching for the `is_scalar_nan` function:
```

### ACTION
```
grep -A 10 "def is_scalar_nan" /testbed/sklearn/utils/__init__.py
```

### OBSERVATION
```
def is_scalar_nan(x):
    """Tests if x is NaN

    This function is meant to overcome the issue that np.isnan does not allow
    non-numerical types as input, and that np.nan is not np.float('nan').

    Parameters
    ----------
    x : any type

    Returns
```

---

## STEP 16

### ACTION
```
grep -A 20 "def is_scalar_nan" /testbed/sklearn/utils/__init__.py
```

### OBSERVATION
```
def is_scalar_nan(x):
    """Tests if x is NaN

    This function is meant to overcome the issue that np.isnan does not allow
    non-numerical types as input, and that np.nan is not np.float('nan').

    Parameters
    ----------
    x : any type

    Returns
    -------
    boolean

    Examples
    --------
    >>> is_scalar_nan(np.nan)
    True
    >>> is_scalar_nan(float("nan"))
    True
    >>> is_scalar_nan(None)
```

---

## STEP 17

### ACTION
```
grep -A 30 "def is_scalar_nan" /testbed/sklearn/utils/__init__.py
```

### OBSERVATION
```
def is_scalar_nan(x):
    """Tests if x is NaN

    This function is meant to overcome the issue that np.isnan does not allow
    non-numerical types as input, and that np.nan is not np.float('nan').

    Parameters
    ----------
    x : any type

    Returns
    -------
    boolean

    Examples
    --------
    >>> is_scalar_nan(np.nan)
    True
    >>> is_scalar_nan(float("nan"))
    True
    >>> is_scalar_nan(None)
    False
    >>> is_scalar_nan("")
    False
    >>> is_scalar_nan([np.nan])
    False
    """
    # convert from numpy.bool_ to python bool to ensure that testing
    # is_scalar_nan(x) is True does not fail.
    return bool(isinstance(x, numbers.Real) and np.isnan(x))
```

---

## STEP 18

### RESPONSE
```
Now that we have a good understanding of the code, let's create a script to reproduce the error:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'import sklearn
import numpy as np
from sklearn.linear_model import LogisticRegressionCV
sklearn.set_config(print_changed_only=True)
print(LogisticRegressionCV(Cs=np.array([0.1, 1])))'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 19

### RESPONSE
```
## Step 2: Reproduce the error

Let's run the script to confirm the error:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "reproduce_error.py", line 5, in <module>
      print(LogisticRegressionCV(Cs=np.array([0.1, 1])))
    File "/testbed/sklearn/base.py", line 247, in __repr__
      repr_ = pp.pformat(self)
    File "/opt/miniconda3/envs/testbed/lib/python3.6/pprint.py", line 144, in pformat
      self._format(object, sio, 0, 0, {}, 0)
    File "/opt/miniconda3/envs/testbed/lib/python3.6/pprint.py", line 161, in _format
      rep = self._repr(object, context, level)
    File "/opt/miniconda3/envs/testbed/lib/python3.6/pprint.py", line 393, in _repr
      self._depth, level)
    File "/testbed/sklearn/utils/_pprint.py", line 170, in format
      changed_only=self._changed_only)
    File "/testbed/sklearn/utils/_pprint.py", line 413, in _safe_repr
      params = _changed_params(object)
    File "/testbed/sklearn/utils/_pprint.py", line 98, in _changed_params
      if (v != init_params[k] and
  ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

---

## STEP 20

### RESPONSE
```
Great, we've reproduced the error. The issue is in the `_changed_params` function in `_pprint.py`. The error occurs when comparing a NumPy array with more than one element to another value using `!=`. This is because NumPy arrays don't support direct comparison with `!=` in a boolean context - they return an array of booleans instead of a single boolean value.

## Step 3: Fix the issue

The issue is in the `_changed_params` function in `_pprint.py`. When comparing NumPy arrays, we need to handle them specially. Let's modify the function to handle NumPy arrays correctly:
```

### ACTION
```
str_replace_editor str_replace /testbed/sklearn/utils/_pprint.py   --old_str 'def _changed_params(estimator):
    """Return dict (param_name: value) of parameters that were given to
    estimator with non-default values."""

    params = estimator.get_params(deep=False)
    filtered_params = {}
    init_func = getattr(estimator.__init__, '"'"'deprecated_original'"'"',
                        estimator.__init__)
    init_params = signature(init_func).parameters
    init_params = {name: param.default for name, param in init_params.items()}
    for k, v in params.items():
        if (v != init_params[k] and
                not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
            filtered_params[k] = v
    return filtered_params' --new_str 'def _changed_params(estimator):
    """Return dict (param_name: value) of parameters that were given to
    estimator with non-default values."""

    params = estimator.get_params(deep=False)
    filtered_params = {}
    init_func = getattr(estimator.__init__, '"'"'deprecated_original'"'"',
                        estimator.__init__)
    init_params = signature(init_func).parameters
    init_params = {name: param.default for name, param in init_params.items()}
    for k, v in params.items():
        # Handle numpy arrays specially to avoid the ambiguous truth value error
        if isinstance(v, np.ndarray) or isinstance(init_params[k], np.ndarray):
            # If one is array and other is not, they'"'"'re different
            if not (isinstance(v, np.ndarray) and isinstance(init_params[k], np.ndarray)):
                filtered_params[k] = v
            # If both are arrays, compare them with array_equal
            elif not np.array_equal(v, init_params[k]):
                filtered_params[k] = v
        # For non-array values, use the original comparison
        elif (v != init_params[k] and
                not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
            filtered_params[k] = v
    return filtered_params'
```

### OBSERVATION
```
The file /testbed/sklearn/utils/_pprint.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sklearn/utils/_pprint.py:
    82	class KeyValTupleParam(KeyValTuple):
    83	    """Dummy class for correctly rendering key-value tuples from parameters."""
    84	    pass
    85	
    86	
    87	def _changed_params(estimator):
    88	    """Return dict (param_name: value) of parameters that were given to
    89	    estimator with non-default values."""
    90	
    91	    params = estimator.get_params(deep=False)
    92	    filtered_params = {}
    93	    init_func = getattr(estimator.__init__, 'deprecated_original',
    94	                        estimator.__init__)
    95	    init_params = signature(init_func).parameters
    96	    init_params = {name: param.default for name, param in init_params.items()}
    97	    for k, v in params.items():
    98	        # Handle numpy arrays specially to avoid the ambiguous truth value error
    99	        if isinstance(v, np.ndarray) or isinstance(init_params[k], np.ndarray):
   100	            # If one is array and other is not, they're different
   101	            if not (isinstance(v, np.ndarray) and isinstance(init_params[k], np.ndarray)):
   102	                filtered_params[k] = v
   103	            # If both are arrays, compare them with array_equal
   104	            elif not np.array_equal(v, init_params[k]):
   105	                filtered_params[k] = v
   106	        # For non-array values, use the original comparison
   107	        elif (v != init_params[k] and
   108	                not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
   109	            filtered_params[k] = v
   110	    return filtered_params
   111	
   112	
   113	class _EstimatorPrettyPrinter(pprint.PrettyPrinter):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 21

### RESPONSE
```
Now we need to make sure that `numpy` is imported in this file:
```

### ACTION
```
str_replace_editor str_replace /testbed/sklearn/utils/_pprint.py   --old_str 'from inspect import signature
import pprint
from collections import OrderedDict

from ..base import BaseEstimator
from .._config import get_config
from . import is_scalar_nan' --new_str 'from inspect import signature
import pprint
from collections import OrderedDict
import numpy as np

from ..base import BaseEstimator
from .._config import get_config
from . import is_scalar_nan'
```

### OBSERVATION
```
The file /testbed/sklearn/utils/_pprint.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sklearn/utils/_pprint.py:
    61	# - "compact" parameter is supported for dicts, not just lists or tuples
    62	# - estimators have a custom handler, they're not just treated as objects
    63	# - long sequences (lists, tuples, dict items) with more than N elements are
    64	#   shortened using ellipsis (', ...') at the end.
    65	
    66	from inspect import signature
    67	import pprint
    68	from collections import OrderedDict
    69	import numpy as np
    70	
    71	from ..base import BaseEstimator
    72	from .._config import get_config
    73	from . import is_scalar_nan
    74	
    75	
    76	class KeyValTuple(tuple):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 22

### RESPONSE
```
## Step 4: Test the fix

Let's run our script again to see if the error is fixed:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
LogisticRegressionCV(Cs=array([0.1, 1. ]))
```

---

## STEP 23

### RESPONSE
```
Great! The error is fixed, and the LogisticRegressionCV instance is now printed correctly with the `Cs` parameter showing the NumPy array.

## Step 5: Test edge cases

Let's create a more comprehensive test script to check various edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text 'import sklearn
import numpy as np
from sklearn.linear_model import LogisticRegressionCV
from sklearn.ensemble import RandomForestClassifier

# Set print_changed_only to True
sklearn.set_config(print_changed_only=True)

# Test case 1: NumPy array with multiple elements
print("Test case 1: NumPy array with multiple elements")
print(LogisticRegressionCV(Cs=np.array([0.1, 1])))
print()

# Test case 2: Empty NumPy array
print("Test case 2: Empty NumPy array")
print(LogisticRegressionCV(Cs=np.array([])))
print()

# Test case 3: Single element NumPy array
print("Test case 3: Single element NumPy array")
print(LogisticRegressionCV(Cs=np.array([0.1])))
print()

# Test case 4: 2D NumPy array
print("Test case 4: 2D NumPy array")
print(RandomForestClassifier(max_features=np.array([[0.1, 0.2], [0.3, 0.4]])))
print()

# Test case 5: NumPy array with NaN values
print("Test case 5: NumPy array with NaN values")
print(LogisticRegressionCV(Cs=np.array([0.1, np.nan])))
print()

# Test case 6: Default value is a NumPy array
print("Test case 6: Comparing with default value that is a NumPy array")
# Create a custom estimator with a default NumPy array parameter
class CustomEstimator(sklearn.base.BaseEstimator):
    def __init__(self, array_param=np.array([1, 2, 3])):
        self.array_param = array_param

# Same as default
print(CustomEstimator())
# Different from default
print(CustomEstimator(array_param=np.array([4, 5, 6])))
print()

# Reset config
sklearn.set_config(print_changed_only=False)'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 24

### RESPONSE
```
Let's run the edge case tests:
```

### ACTION
```
cd /testbed && python test_edge_cases.py
```

### OBSERVATION
```
Test case 1: NumPy array with multiple elements
LogisticRegressionCV(Cs=array([0.1, 1. ]))

Test case 2: Empty NumPy array
LogisticRegressionCV(Cs=array([], dtype=float64))

Test case 3: Single element NumPy array
LogisticRegressionCV(Cs=array([0.1]))

Test case 4: 2D NumPy array
RandomForestClassifier(max_features=array([[0.1, 0.2],
       [0.3, 0.4]]))

Test case 5: NumPy array with NaN values
LogisticRegressionCV(Cs=array([0.1, nan]))

Test case 6: Comparing with default value that is a NumPy array
CustomEstimator()
CustomEstimator(array_param=array([4, 5, 6]))
```

---

## STEP 25

### RESPONSE
```
Excellent! All the edge cases are handled correctly:

1. NumPy arrays with multiple elements are displayed correctly
2. Empty NumPy arrays are displayed correctly
3. Single element NumPy arrays are displayed correctly
4. 2D NumPy arrays are displayed correctly
5. NumPy arrays with NaN values are displayed correctly
6. When comparing with default values that are NumPy arrays, the comparison works correctly:
   - When the parameter value is the same as the default, it's not shown (print_changed_only=True)
   - When the parameter value is different from the default, it's shown

## Summary of the fix

The issue was in the `_changed_params` function in `sklearn/utils/_pprint.py`. When comparing NumPy arrays using the `!=` operator, it would return an array of boolean values rather than a single boolean, which caused the error "The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()".

Our fix:
1. Added a special case for NumPy arrays in the `_changed_params` function
2. Used `np.array_equal` to compare arrays instead of the `!=` operator
3. Added an import for `numpy` at the top of the file

This fix ensures that NumPy arrays are correctly compared when determining which parameters to display in the string representation of an estimator when `print_changed_only=True` is set.

The fix is minimal and focused on the specific issue, and it handles all the edge cases we tested:
- Arrays of different sizes
- Empty arrays
- Single-element arrays
- Multi-dimensional arrays
- Arrays with NaN values
- Comparing with default values that are arrays
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. Please carefully follow the steps below to help review your changes.

1. If you made any changes to your code after running the reproduction script, please run the reproduction script again.
  If the reproduction script is failing, please revisit your changes and make sure they are correct.
  If you have already removed your reproduction script, please ignore this step.
2. Remove your reproduction script (if you haven't done so already).
3. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.
  You can do this with `git checkout -- /path/to/test/file.py`. Use below <diff> to find the files you need to revert.
4. Run the submit command again to confirm.

Here is a list of all of your changes:

<diff>
diff --git a/reproduce_error.py b/reproduce_error.py
new file mode 100644
index 000000000..e6bf30390
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,5 @@
+import sklearn
+import numpy as np
+from sklearn.linear_model import LogisticRegressionCV
+sklearn.set_config(print_changed_only=True)
+print(LogisticRegressionCV(Cs=np.array([0.1, 1])))
\ No newline at end of file
diff --git a/sklearn/utils/_pprint.py b/sklearn/utils/_pprint.py
index b8686dba5..1e61b88c9 100644
--- a/sklearn/utils/_pprint.py
+++ b/sklearn/utils/_pprint.py
@@ -66,6 +66,7 @@ BaseEstimator.__repr__ for pretty-printing estimators"""
 from inspect import signature
 import pprint
 from collections import OrderedDict
+import numpy as np
 
 from ..base import BaseEstimator
 from .._config import get_config
@@ -95,7 +96,16 @@ def _changed_params(estimator):
     init_params = signature(init_func).parameters
     init_params = {name: param.default for name, param in init_params.items()}
     for k, v in params.items():
-        if (v != init_params[k] and
+        # Handle numpy arrays specially to avoid the ambiguous truth value error
+        if isinstance(v, np.ndarray) or isinstance(init_params[k], np.ndarray):
+            # If one is array and other is not, they're different
+            if not (isinstance(v, np.ndarray) and isinstance(init_params[k], np.ndarray)):
+                filtered_params[k] = v
+            # If both are arrays, compare them with array_equal
+            elif not np.array_equal(v, init_params[k]):
+                filtered_params[k] = v
+        # For non-array values, use the original comparison
+        elif (v != init_params[k] and
                 not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
             filtered_params[k] = v
     return filtered_params
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 000000000..5bc9530a3
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,48 @@
+import sklearn
+import numpy as np
+from sklearn.linear_model import LogisticRegressionCV
+from sklearn.ensemble import RandomForestClassifier
+
+# Set print_changed_only to True
+sklearn.set_config(print_changed_only=True)
+
+# Test case 1: NumPy array with multiple elements
+print("Test case 1: NumPy array with multiple elements")
+print(LogisticRegressionCV(Cs=np.array([0.1, 1])))
+print()
+
+# Test case 2: Empty NumPy array
+print("Test case 2: Empty NumPy array")
+print(LogisticRegressionCV(Cs=np.array([])))
+print()
+
+# Test case 3: Single element NumPy array
+print("Test case 3: Single element NumPy array")
+print(LogisticRegressionCV(Cs=np.array([0.1])))
+print()
+
+# Test case 4: 2D NumPy array
+print("Test case 4: 2D NumPy array")
+print(RandomForestClassifier(max_features=np.array([[0.1, 0.2], [0.3, 0.4]])))
+print()
+
+# Test case 5: NumPy array with NaN values
+print("Test case 5: NumPy array with NaN values")
+print(LogisticRegressionCV(Cs=np.array([0.1, np.nan])))
+print()
+
+# Test case 6: Default value is a NumPy array
+print("Test case 6: Comparing with default value that is a NumPy array")
+# Create a custom estimator with a default NumPy array parameter
+class CustomEstimator(sklearn.base.BaseEstimator):
+    def __init__(self, array_param=np.array([1, 2, 3])):
+        self.array_param = array_param
+
+# Same as default
+print(CustomEstimator())
+# Different from default
+print(CustomEstimator(array_param=np.array([4, 5, 6])))
+print()
+
+# Reset config
+sklearn.set_config(print_changed_only=False)
\ No newline at end of file

</diff>
```

---

## STEP 26

### RESPONSE
```
Let me remove the test scripts and submit again:
```

### ACTION
```
rm /testbed/reproduce_error.py /testbed/test_edge_cases.py
```

---

## STEP 27

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/sklearn/utils/_pprint.py b/sklearn/utils/_pprint.py
index b8686dba5..1e61b88c9 100644
--- a/sklearn/utils/_pprint.py
+++ b/sklearn/utils/_pprint.py
@@ -66,6 +66,7 @@ BaseEstimator.__repr__ for pretty-printing estimators"""
 from inspect import signature
 import pprint
 from collections import OrderedDict
+import numpy as np
 
 from ..base import BaseEstimator
 from .._config import get_config
@@ -95,7 +96,16 @@ def _changed_params(estimator):
     init_params = signature(init_func).parameters
     init_params = {name: param.default for name, param in init_params.items()}
     for k, v in params.items():
-        if (v != init_params[k] and
+        # Handle numpy arrays specially to avoid the ambiguous truth value error
+        if isinstance(v, np.ndarray) or isinstance(init_params[k], np.ndarray):
+            # If one is array and other is not, they're different
+            if not (isinstance(v, np.ndarray) and isinstance(init_params[k], np.ndarray)):
+                filtered_params[k] = v
+            # If both are arrays, compare them with array_equal
+            elif not np.array_equal(v, init_params[k]):
+                filtered_params[k] = v
+        # For non-array values, use the original comparison
+        elif (v != init_params[k] and
                 not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
             filtered_params[k] = v
     return filtered_params

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/utils/_pprint.py b/sklearn/utils/_pprint.py
--- a/sklearn/utils/_pprint.py
+++ b/sklearn/utils/_pprint.py
@@ -95,7 +95,7 @@ def _changed_params(estimator):
     init_params = signature(init_func).parameters
     init_params = {name: param.default for name, param in init_params.items()}
     for k, v in params.items():
-        if (v != init_params[k] and
+        if (repr(v) != repr(init_params[k]) and
                 not (is_scalar_nan(init_params[k]) and is_scalar_nan(v))):
             filtered_params[k] = v
     return filtered_params

```

