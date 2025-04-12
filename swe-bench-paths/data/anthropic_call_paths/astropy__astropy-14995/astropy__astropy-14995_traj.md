# TRAJECTORY ANALYSIS

## Instance ID: astropy__astropy-14995

## Problem Statement
```
In v5.3, NDDataRef mask propagation fails when one of the operand does not have a mask
### Description

This applies to v5.3. 

It looks like when one of the operand does not have a mask, the mask propagation when doing arithmetic, in particular with `handle_mask=np.bitwise_or` fails.  This is not a problem in v5.2.

I don't know enough about how all that works, but it seems from the error that the operand without a mask is set as a mask of None's and then the bitwise_or tries to operate on an integer and a None and fails.

### Expected behavior

When one of the operand does not have mask, the mask that exists should just be copied over to the output.  Or whatever was done in that situation in v5.2 where there's no problem.

### How to Reproduce

This is with v5.3.   With v5.2, there are no errors.

```
>>> import numpy as np
>>> from astropy.nddata import NDDataRef

>>> array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
>>> mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])

>>> nref_nomask = NDDataRef(array)
>>> nref_mask = NDDataRef(array, mask=mask)

# multiply no mask by constant (no mask * no mask)
>>> nref_nomask.multiply(1., handle_mask=np.bitwise_or).mask   # returns nothing, no mask,  OK

# multiply no mask by itself (no mask * no mask)
>>> nref_nomask.multiply(nref_nomask, handle_mask=np.bitwise_or).mask # return nothing, no mask, OK

# multiply mask by constant (mask * no mask)
>>> nref_mask.multiply(1., handle_mask=np.bitwise_or).mask
...
TypeError: unsupported operand type(s) for |: 'int' and 'NoneType'

# multiply mask by itself (mask * mask)
>>> nref_mask.multiply(nref_mask, handle_mask=np.bitwise_or).mask
array([[ 0,  1, 64],
       [ 8,  0,  1],
       [ 2,  1,  0]])

# multiply mask by no mask (mask * no mask)
>>> nref_mask.multiply(nref_nomask, handle_mask=np.bitwise_or).mask
...
TypeError: unsupported operand type(s) for |: 'int' and 'NoneType'
```


### Versions

>>> import sys; print("Python", sys.version)
Python 3.10.11 | packaged by conda-forge | (main, May 10 2023, 19:07:22) [Clang 14.0.6 ]
>>> import astropy; print("astropy", astropy.__version__)
astropy 5.3
>>> import numpy; print("Numpy", numpy.__version__)
Numpy 1.24.3
>>> import erfa; print("pyerfa", erfa.__version__)
pyerfa 2.0.0.3
>>> import scipy; print("Scipy", scipy.__version__)
Scipy 1.10.1
>>> import matplotlib; print("Matplotlib", matplotlib.__version__)
Matplotlib 3.7.1


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files related to NDDataRef and mask propagation.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | grep -E "nddata|mask" | sort
```

### OBSERVATION
```
/testbed/astropy/nddata/__init__.py
/testbed/astropy/nddata/_testing.py
/testbed/astropy/nddata/bitmask.py
/testbed/astropy/nddata/blocks.py
/testbed/astropy/nddata/ccddata.py
/testbed/astropy/nddata/compat.py
/testbed/astropy/nddata/decorators.py
/testbed/astropy/nddata/flag_collection.py
/testbed/astropy/nddata/mixins/__init__.py
/testbed/astropy/nddata/mixins/ndarithmetic.py
/testbed/astropy/nddata/mixins/ndio.py
/testbed/astropy/nddata/mixins/ndslicing.py
/testbed/astropy/nddata/mixins/tests/__init__.py
/testbed/astropy/nddata/nddata.py
/testbed/astropy/nddata/nddata_base.py
/testbed/astropy/nddata/nddata_withmixins.py
/testbed/astropy/nddata/nduncertainty.py
/testbed/astropy/nddata/tests/__init__.py
/testbed/astropy/nddata/utils.py
/testbed/astropy/utils/masked/__init__.py
/testbed/astropy/utils/masked/core.py
/testbed/astropy/utils/masked/function_helpers.py
/testbed/astropy/utils/masked/tests/__init__.py
/testbed/docs/nddata/examples/cutout2d_tofits.py
```

---

## STEP 2

### RESPONSE
```
Let's first look at the NDDataRef class to understand its structure:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/__init__.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/nddata/__init__.py:
     1	# Licensed under a 3-clause BSD style license - see LICENSE.rst
     2	
     3	"""
     4	The `astropy.nddata` subpackage provides the `~astropy.nddata.NDData`
     5	class and related tools to manage n-dimensional array-based data (e.g.
     6	CCD images, IFU Data, grid-based simulation data, ...). This is more than
     7	just `numpy.ndarray` objects, because it provides metadata that cannot
     8	be easily provided by a single array.
     9	"""
    10	
    11	from astropy import config as _config
    12	
    13	from .bitmask import *
    14	from .blocks import *
    15	from .ccddata import *
    16	from .compat import *
    17	from .decorators import *
    18	from .flag_collection import *
    19	from .mixins.ndarithmetic import *
    20	from .mixins.ndio import *
    21	from .mixins.ndslicing import *
    22	from .nddata import *
    23	from .nddata_base import *
    24	from .nddata_withmixins import *
    25	from .nduncertainty import *
    26	from .utils import *
    27	
    28	
    29	class Conf(_config.ConfigNamespace):
    30	    """
    31	    Configuration parameters for `astropy.nddata`.
    32	    """
    33	
    34	    warn_unsupported_correlated = _config.ConfigItem(
    35	        True,
    36	        "Whether to issue a warning if `~astropy.nddata.NDData` arithmetic "
    37	        "is performed with uncertainties and the uncertainties do not "
    38	        "support the propagation of correlated uncertainties.",
    39	    )
    40	
    41	    warn_setting_unit_directly = _config.ConfigItem(
    42	        True,
    43	        "Whether to issue a warning when the `~astropy.nddata.NDData` unit "
    44	        "attribute is changed from a non-``None`` value to another value "
    45	        "that data values/uncertainties are not scaled with the unit change.",
    46	    )
    47	
    48	
    49	conf = Conf()
    50
```

---

## STEP 3

### RESPONSE
```
Now let's look at the NDDataRef class definition:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/nddata_withmixins.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/nddata/nddata_withmixins.py:
     1	# Licensed under a 3-clause BSD style license - see LICENSE.rst
     2	
     3	"""
     4	This module implements a class based on NDData with all Mixins.
     5	"""
     6	
     7	
     8	from .mixins.ndarithmetic import NDArithmeticMixin
     9	from .mixins.ndio import NDIOMixin
    10	from .mixins.ndslicing import NDSlicingMixin
    11	from .nddata import NDData
    12	
    13	__all__ = ["NDDataRef"]
    14	
    15	
    16	class NDDataRef(NDArithmeticMixin, NDIOMixin, NDSlicingMixin, NDData):
    17	    """Implements `NDData` with all Mixins.
    18	
    19	    This class implements a `NDData`-like container that supports reading and
    20	    writing as implemented in the ``astropy.io.registry`` and also slicing
    21	    (indexing) and simple arithmetic (add, subtract, divide and multiply).
    22	
    23	    Notes
    24	    -----
    25	    A key distinction from `NDDataArray` is that this class does not attempt
    26	    to provide anything that was not defined in any of the parent classes.
    27	
    28	    See Also
    29	    --------
    30	    NDData
    31	    NDArithmeticMixin
    32	    NDSlicingMixin
    33	    NDIOMixin
    34	
    35	    Examples
    36	    --------
    37	    The mixins allow operation that are not possible with `NDData` or
    38	    `NDDataBase`, i.e. simple arithmetic::
    39	
    40	        >>> from astropy.nddata import NDDataRef, StdDevUncertainty
    41	        >>> import numpy as np
    42	
    43	        >>> data = np.ones((3,3), dtype=float)
    44	        >>> ndd1 = NDDataRef(data, uncertainty=StdDevUncertainty(data))
    45	        >>> ndd2 = NDDataRef(data, uncertainty=StdDevUncertainty(data))
    46	
    47	        >>> ndd3 = ndd1.add(ndd2)
    48	        >>> ndd3.data  # doctest: +FLOAT_CMP
    49	        array([[2., 2., 2.],
    50	               [2., 2., 2.],
    51	               [2., 2., 2.]])
    52	        >>> ndd3.uncertainty.array  # doctest: +FLOAT_CMP
    53	        array([[1.41421356, 1.41421356, 1.41421356],
    54	               [1.41421356, 1.41421356, 1.41421356],
    55	               [1.41421356, 1.41421356, 1.41421356]])
    56	
    57	    see `NDArithmeticMixin` for a complete list of all supported arithmetic
    58	    operations.
    59	
    60	    But also slicing (indexing) is possible::
    61	
    62	        >>> ndd4 = ndd3[1,:]
    63	        >>> ndd4.data  # doctest: +FLOAT_CMP
    64	        array([2., 2., 2.])
    65	        >>> ndd4.uncertainty.array  # doctest: +FLOAT_CMP
    66	        array([1.41421356, 1.41421356, 1.41421356])
    67	
    68	    See `NDSlicingMixin` for a description how slicing works (which attributes)
    69	    are sliced.
    70	    """
    71	
    72	    pass
    73
```

---

## STEP 4

### RESPONSE
```
Now let's look at the NDArithmeticMixin class which handles the arithmetic operations:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/mixins/ndarithmetic.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # Licensed under a 3-clause BSD style license - see LICENSE.rst
     2 # This module implements the Arithmetic mixin to the NDData class.
     3 
     4 import warnings
     5 from copy import deepcopy
     6 
     7 import numpy as np
     8 
     9 from astropy.nddata.nduncertainty import NDUncertainty
    10 from astropy.units import dimensionless_unscaled
    11 from astropy.utils import format_doc, sharedmethod
    12 from astropy.utils.exceptions import AstropyUserWarning
    13 from astropy.utils.masked import Masked
    14 
    15 __all__ = ["NDArithmeticMixin"]
    16 
    17 # Global so it doesn't pollute the class dict unnecessarily:
    18 
    19 # Docstring templates for add, subtract, multiply, divide methods.
    20 _arit_doc = """
    21     Performs {name} by evaluating ``self`` {op} ``operand``.
    22 
    23     Parameters
    24     ----------
    25     operand, operand2 : `NDData`-like instance
    26         If ``operand2`` is ``None`` or not given it will perform the operation
    27         ``self`` {op} ``operand``.
    28         If ``operand2`` is given it will perform ``operand`` {op} ``operand2``.
    29         If the method was called on a class rather than on the instance
    30         ``operand2`` must be given.
    31 
    32     propagate_uncertainties : `bool` or ``None``, optional
    33         If ``None`` the result will have no uncertainty. If ``False`` the
    34         result will have a copied version of the first operand that has an
    35         uncertainty. If ``True`` the result will have a correctly propagated
    36         uncertainty from the uncertainties of the operands but this assumes
    37         that the uncertainties are `NDUncertainty`-like. Default is ``True``.
    38 
    39         .. versionchanged:: 1.2
    40             This parameter must be given as keyword-parameter. Using it as
    41             positional parameter is deprecated.
    42             ``None`` was added as valid parameter value.
    43 
    44     handle_mask : callable, ``'first_found'`` or ``None``, optional
    45         If ``None`` the result will have no mask. If ``'first_found'`` the
    46         result will have a copied version of the first operand that has a
    47         mask). If it is a callable then the specified callable must
    48         create the results ``mask`` and if necessary provide a copy.
    49         Default is `numpy.logical_or`.
    50 
    51         .. versionadded:: 1.2
    52 
    53     handle_meta : callable, ``'first_found'`` or ``None``, optional
    54         If ``None`` the result will have no meta. If ``'first_found'`` the
    55         result will have a copied version of the first operand that has a
    56         (not empty) meta. If it is a callable then the specified callable must
    57         create the results ``meta`` and if necessary provide a copy.
    58         Default is ``None``.
    59 
    60         .. versionadded:: 1.2
    61 
    62     compare_wcs : callable, ``'first_found'`` or ``None``, optional
    63         If ``None`` the result will have no wcs and no comparison between
    64         the wcs of the operands is made. If ``'first_found'`` the
    65         result will have a copied version of the first operand that has a
    66         wcs. If it is a callable then the specified callable must
    67         compare the ``wcs``. The resulting ``wcs`` will be like if ``False``
    68         was given otherwise it raises a ``ValueError`` if the comparison was
    69         not successful. Default is ``'first_found'``.
    70 
    71         .. versionadded:: 1.2
    72 
    73     uncertainty_correlation : number or `~numpy.ndarray`, optional
    74         The correlation between the two operands is used for correct error
    75         propagation for correlated data as given in:
    76         https://en.wikipedia.org/wiki/Propagation_of_uncertainty#Example_formulas
    77         Default is 0.
    78 
    79         .. versionadded:: 1.2
    80 
    81 
    82     kwargs :
    83         Any other parameter that should be passed to the callables used.
    84 
    85     Returns
    86     -------
    87     result : `~astropy.nddata.NDData`-like
    88         The resulting dataset
    89 
    90     Notes
    91     -----
    92     If a ``callable`` is used for ``mask``, ``wcs`` or ``meta`` the
    93     callable must accept the corresponding attributes as first two
    94     parameters. If the callable also needs additional parameters these can be
    95     defined as ``kwargs`` and must start with ``"wcs_"`` (for wcs callable) or
    96     ``"meta_"`` (for meta callable). This startstring is removed before the
    97     callable is called.
    98 
    99     ``"first_found"`` can also be abbreviated with ``"ff"``.
   100     """
   101 
   102 
   103 class NDArithmeticMixin:
   104     """
   105     Mixin class to add arithmetic to an NDData object.
   106 
   107     When subclassing, be sure to list the superclasses in the correct order
   108     so that the subclass sees NDData as the main superclass. See
   109     `~astropy.nddata.NDDataArray` for an example.
   110 
   111     Notes
   112     -----
   113     This class only aims at covering the most common cases so there are certain
   114     restrictions on the saved attributes::
   115 
   116         - ``uncertainty`` : has to be something that has a `NDUncertainty`-like
   117           interface for uncertainty propagation
   118         - ``mask`` : has to be something that can be used by a bitwise ``or``
   119           operation.
   120         - ``wcs`` : has to implement a way of comparing with ``=`` to allow
   121           the operation.
   122 
   123     But there is a workaround that allows to disable handling a specific
   124     attribute and to simply set the results attribute to ``None`` or to
   125     copy the existing attribute (and neglecting the other).
   126     For example for uncertainties not representing an `NDUncertainty`-like
   127     interface you can alter the ``propagate_uncertainties`` parameter in
   128     :meth:`NDArithmeticMixin.add`. ``None`` means that the result will have no
   129     uncertainty, ``False`` means it takes the uncertainty of the first operand
   130     (if this does not exist from the second operand) as the result's
   131     uncertainty. This behavior is also explained in the docstring for the
   132     different arithmetic operations.
   133 
   134     Decomposing the units is not attempted, mainly due to the internal mechanics
   135     of `~astropy.units.Quantity`, so the resulting data might have units like
   136     ``km/m`` if you divided for example 100km by 5m. So this Mixin has adopted
   137     this behavior.
   138 
   139     Examples
   140     --------
   141     Using this Mixin with `~astropy.nddata.NDData`:
   142 
   143         >>> from astropy.nddata import NDData, NDArithmeticMixin
   144         >>> class NDDataWithMath(NDArithmeticMixin, NDData):
   145         ...     pass
   146 
   147     Using it with one operand on an instance::
   148 
   149         >>> ndd = NDDataWithMath(100)
   150         >>> ndd.add(20)
   151         NDDataWithMath(120)
   152 
   153     Using it with two operand on an instance::
   154 
   155         >>> ndd = NDDataWithMath(-4)
   156         >>> ndd.divide(1, ndd)
   157         NDDataWithMath(-0.25)
   158 
   159     Using it as classmethod requires two operands::
   160 
   161         >>> NDDataWithMath.subtract(5, 4)
   162         NDDataWithMath(1)
   163 
   164     """
   165 
   166     def _arithmetic(
   167         self,
   168         operation,
   169         operand,
   170         propagate_uncertainties=True,
   171         handle_mask=np.logical_or,
   172         handle_meta=None,
   173         uncertainty_correlation=0,
   174         compare_wcs="first_found",
   175         operation_ignores_mask=False,
   176         axis=None,
   177         **kwds,
   178     ):
   179 ... eliding lines 179-352 ...
   353 
   354     def _arithmetic_data(self, operation, operand, **kwds):
   355 ... eliding lines 355-397 ...
   398 
   399     def _arithmetic_uncertainty(self, operation, operand, result, correlation, **kwds):
   400 ... eliding lines 400-483 ...
   484 
   485     def _arithmetic_mask(self, operation, operand, handle_mask, axis=None, **kwds):
   486 ... eliding lines 486-527 ...
   528 
   529     def _arithmetic_wcs(self, operation, operand, compare_wcs, **kwds):
   530 ... eliding lines 530-573 ...
   574 
   575     def _arithmetic_meta(self, operation, operand, handle_meta, **kwds):
   576 ... eliding lines 576-601 ...
   602 
   603     @sharedmethod
   604     @format_doc(_arit_doc, name="addition", op="+")
   605     def add(self, operand, operand2=None, **kwargs):
   606         return self._prepare_then_do_arithmetic(np.add, operand, operand2, **kwargs)
   607 
   608     @sharedmethod
   609     @format_doc(_arit_doc, name="subtraction", op="-")
   610     def subtract(self, operand, operand2=None, **kwargs):
   611         return self._prepare_then_do_arithmetic(
   612             np.subtract, operand, operand2, **kwargs
   613         )
   614 
   615     @sharedmethod
   616     @format_doc(_arit_doc, name="multiplication", op="*")
   617     def multiply(self, operand, operand2=None, **kwargs):
   618         return self._prepare_then_do_arithmetic(
   619             np.multiply, operand, operand2, **kwargs
   620         )
   621 
   622     @sharedmethod
   623     @format_doc(_arit_doc, name="division", op="/")
   624     def divide(self, operand, operand2=None, **kwargs):
   625         return self._prepare_then_do_arithmetic(
   626             np.true_divide, operand, operand2, **kwargs
   627         )
   628 
   629     @sharedmethod
   630     def sum(self, **kwargs):
   631         return self._prepare_then_do_arithmetic(np.sum, **kwargs)
   632 
   633     @sharedmethod
   634     def mean(self, **kwargs):
   635         return self._prepare_then_do_arithmetic(np.mean, **kwargs)
   636 
   637     @sharedmethod
   638     def min(self, **kwargs):
   639         # use the provided propagate_uncertainties if available, otherwise default is False:
   640         propagate_uncertainties = kwargs.pop("propagate_uncertainties", None)
   641         return self._prepare_then_do_arithmetic(
   642             np.min, propagate_uncertainties=propagate_uncertainties, **kwargs
   643         )
   644 
   645     @sharedmethod
   646     def max(self, **kwargs):
   647         # use the provided propagate_uncertainties if available, otherwise default is False:
   648         propagate_uncertainties = kwargs.pop("propagate_uncertainties", None)
   649         return self._prepare_then_do_arithmetic(
   650             np.max, propagate_uncertainties=propagate_uncertainties, **kwargs
   651         )
   652 
   653     @sharedmethod
   654     def _prepare_then_do_arithmetic(
   655         self_or_cls, operation, operand=None, operand2=None, **kwargs
   656     ):
   657 ... eliding lines 657-750 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 5

### RESPONSE
```
Let's look at the specific method that handles mask arithmetic:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/mixins/ndarithmetic.py --view_range 485 527
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/nddata/mixins/ndarithmetic.py:
   485	    def _arithmetic_mask(self, operation, operand, handle_mask, axis=None, **kwds):
   486	        """
   487	        Calculate the resulting mask.
   488	
   489	        This is implemented as the piecewise ``or`` operation if both have a
   490	        mask.
   491	
   492	        Parameters
   493	        ----------
   494	        operation : callable
   495	            see :meth:`NDArithmeticMixin._arithmetic` parameter description.
   496	            By default, the ``operation`` will be ignored.
   497	
   498	        operand : `NDData`-like instance
   499	            The second operand wrapped in an instance of the same class as
   500	            self.
   501	
   502	        handle_mask : callable
   503	            see :meth:`NDArithmeticMixin.add`
   504	
   505	        kwds :
   506	            Additional parameters given to ``handle_mask``.
   507	
   508	        Returns
   509	        -------
   510	        result_mask : any type
   511	            If only one mask was present this mask is returned.
   512	            If neither had a mask ``None`` is returned. Otherwise
   513	            ``handle_mask`` must create (and copy) the returned mask.
   514	        """
   515	        # If only one mask is present we need not bother about any type checks
   516	        if (
   517	            self.mask is None and operand is not None and operand.mask is None
   518	        ) or handle_mask is None:
   519	            return None
   520	        elif self.mask is None and operand is not None:
   521	            # Make a copy so there is no reference in the result.
   522	            return deepcopy(operand.mask)
   523	        elif operand is None:
   524	            return deepcopy(self.mask)
   525	        else:
   526	            # Now lets calculate the resulting mask (operation enforces copy)
   527	            return handle_mask(self.mask, operand.mask, **kwds)
```

---

## STEP 6

### RESPONSE
```
Now I understand the issue. Let's look at the problem more closely. The issue is in the `_arithmetic_mask` method. When one operand has a mask and the other doesn't, the current implementation correctly returns a copy of the existing mask (lines 520-522 and 523-524). However, when `handle_mask` is set to `np.bitwise_or` and one operand has a mask while the other doesn't, the code still tries to apply the `handle_mask` function to both masks, even though one is `None`.

Let's look at the full `_arithmetic` method to understand how it's called:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/mixins/ndarithmetic.py --view_range 166 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/nddata/mixins/ndarithmetic.py:
   166	    def _arithmetic(
   167	        self,
   168	        operation,
   169	        operand,
   170	        propagate_uncertainties=True,
   171	        handle_mask=np.logical_or,
   172	        handle_meta=None,
   173	        uncertainty_correlation=0,
   174	        compare_wcs="first_found",
   175	        operation_ignores_mask=False,
   176	        axis=None,
   177	        **kwds,
   178	    ):
   179	        """
   180	        Base method which calculates the result of the arithmetic operation.
   181	
   182	        This method determines the result of the arithmetic operation on the
   183	        ``data`` including their units and then forwards to other methods
   184	        to calculate the other properties for the result (like uncertainty).
   185	
   186	        Parameters
   187	        ----------
   188	        operation : callable
   189	            The operation that is performed on the `NDData`. Supported are
   190	            `numpy.add`, `numpy.subtract`, `numpy.multiply` and
   191	            `numpy.true_divide`.
   192	
   193	        operand : same type (class) as self
   194	            see :meth:`NDArithmeticMixin.add`
   195	
   196	        propagate_uncertainties : `bool` or ``None``, optional
   197	            see :meth:`NDArithmeticMixin.add`
   198	
   199	        handle_mask : callable, ``'first_found'`` or ``None``, optional
   200	            see :meth:`NDArithmeticMixin.add`
```

---

## STEP 7

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/mixins/ndarithmetic.py --view_range 300 350
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/nddata/mixins/ndarithmetic.py:
   300	            kwargs["uncertainty"] = None
   301	        elif not propagate_uncertainties:
   302	            if self.uncertainty is None:
   303	                kwargs["uncertainty"] = deepcopy(operand.uncertainty)
   304	            else:
   305	                kwargs["uncertainty"] = deepcopy(self.uncertainty)
   306	        else:
   307	            kwargs["uncertainty"] = self._arithmetic_uncertainty(
   308	                operation,
   309	                operand,
   310	                result,
   311	                uncertainty_correlation,
   312	                axis=axis,
   313	                **kwds2["uncertainty"],
   314	            )
   315	
   316	        # If both are None, there is nothing to do.
   317	        if self.psf is not None or (operand is not None and operand.psf is not None):
   318	            warnings.warn(
   319	                f"Not setting psf attribute during {operation.__name__}.",
   320	                AstropyUserWarning,
   321	            )
   322	
   323	        if handle_mask is None:
   324	            pass
   325	        elif hasattr(result, "mask"):
   326	            # if numpy.ma or astropy.utils.masked is being used, the constructor
   327	            # will pick up the mask from the masked object:
   328	            kwargs["mask"] = None
   329	        elif handle_mask in ["ff", "first_found"]:
   330	            if self.mask is None:
   331	                kwargs["mask"] = deepcopy(operand.mask)
   332	            else:
   333	                kwargs["mask"] = deepcopy(self.mask)
   334	        else:
   335	            kwargs["mask"] = self._arithmetic_mask(
   336	                operation, operand, handle_mask, axis=axis, **kwds2["mask"]
   337	            )
   338	
   339	        if handle_meta is None:
   340	            kwargs["meta"] = None
   341	        elif handle_meta in ["ff", "first_found"]:
   342	            if not self.meta:
   343	                kwargs["meta"] = deepcopy(operand.meta)
   344	            else:
   345	                kwargs["meta"] = deepcopy(self.meta)
   346	        else:
   347	            kwargs["meta"] = self._arithmetic_meta(
   348	                operation, operand, handle_meta, **kwds2["meta"]
   349	            )
   350
```

---

## STEP 8

### RESPONSE
```
I've identified the issue. The problem is in the `_arithmetic_mask` method. When one operand has a mask and the other doesn't, and `handle_mask` is set to `np.bitwise_or`, the code in line 527 tries to apply the `handle_mask` function to both masks, even though one is `None`. This causes the error:

```
TypeError: unsupported operand type(s) for |: 'int' and 'NoneType'
```

The fix would be to modify the `_arithmetic_mask` method to handle the case where one operand has a mask and the other doesn't, even when a custom `handle_mask` function is provided.

Here's the specific change needed:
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

## STEP 9

### RESPONSE
```
I've identified the issue in the NDArithmeticMixin._arithmetic_mask method in `/testbed/astropy/nddata/mixins/ndarithmetic.py`. 

The problem occurs when one operand has a mask and the other doesn't, and handle_mask is set to np.bitwise_or. The current implementation correctly identifies when one operand has a mask and the other doesn't (lines 520-524), but it only returns a copy of the existing mask when handle_mask is None or when it's in the specific if/elif blocks. 

When handle_mask is a custom function like np.bitwise_or, the code reaches line 527 and tries to apply the handle_mask function to both masks, even though one is None. This causes the TypeError: "unsupported operand type(s) for |: 'int' and 'NoneType'".

The fix would be to modify the `_arithmetic_mask` method to properly handle the case where one operand has a mask and the other doesn't, even when a custom handle_mask function is provided. The method should return a copy of the existing mask without trying to apply the handle_mask function in this case.
```

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/astropy/nddata/mixins/ndarithmetic.py b/astropy/nddata/mixins/ndarithmetic.py
--- a/astropy/nddata/mixins/ndarithmetic.py
+++ b/astropy/nddata/mixins/ndarithmetic.py
@@ -520,10 +520,10 @@ def _arithmetic_mask(self, operation, operand, handle_mask, axis=None, **kwds):
         elif self.mask is None and operand is not None:
             # Make a copy so there is no reference in the result.
             return deepcopy(operand.mask)
-        elif operand is None:
+        elif operand.mask is None:
             return deepcopy(self.mask)
         else:
-            # Now lets calculate the resulting mask (operation enforces copy)
+            # Now let's calculate the resulting mask (operation enforces copy)
             return handle_mask(self.mask, operand.mask, **kwds)
 
     def _arithmetic_wcs(self, operation, operand, compare_wcs, **kwds):

```

