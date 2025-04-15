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
I'll help you implement the necessary changes to fix the mask propagation issue in NDDataRef when one of the operands doesn't have a mask. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the NDDataRef implementation:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -i nddata
```

### OBSERVATION
```
/testbed/docs/nddata/examples/cutout2d_tofits.py
/testbed/astropy/convolution/tests/test_convolve_nddata.py
/testbed/astropy/nddata/_testing.py
/testbed/astropy/nddata/tests/test_ccddata.py
/testbed/astropy/nddata/tests/test_decorators.py
/testbed/astropy/nddata/tests/__init__.py
/testbed/astropy/nddata/tests/test_flag_collection.py
/testbed/astropy/nddata/tests/test_blocks.py
/testbed/astropy/nddata/tests/test_utils.py
/testbed/astropy/nddata/tests/test_nduncertainty.py
/testbed/astropy/nddata/tests/test_compat.py
/testbed/astropy/nddata/tests/test_bitmask.py
/testbed/astropy/nddata/tests/test_nddata_base.py
/testbed/astropy/nddata/tests/test_nddata.py
/testbed/astropy/nddata/compat.py
/testbed/astropy/nddata/nddata.py
/testbed/astropy/nddata/decorators.py
/testbed/astropy/nddata/__init__.py
/testbed/astropy/nddata/nddata_withmixins.py
/testbed/astropy/nddata/bitmask.py
/testbed/astropy/nddata/mixins/tests/test_ndio.py
/testbed/astropy/nddata/mixins/tests/__init__.py
/testbed/astropy/nddata/mixins/tests/test_ndslicing.py
/testbed/astropy/nddata/mixins/tests/test_ndarithmetic.py
/testbed/astropy/nddata/mixins/__init__.py
/testbed/astropy/nddata/mixins/ndslicing.py
/testbed/astropy/nddata/mixins/ndio.py
/testbed/astropy/nddata/mixins/ndarithmetic.py
/testbed/astropy/nddata/nduncertainty.py
/testbed/astropy/nddata/nddata_base.py
/testbed/astropy/nddata/flag_collection.py
/testbed/astropy/nddata/ccddata.py
/testbed/astropy/nddata/utils.py
/testbed/astropy/nddata/blocks.py
```

---

## STEP 2

### RESPONSE
```
Let's look at the NDDataRef class definition first:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/nddata.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/nddata/nddata.py:
     1	# Licensed under a 3-clause BSD style license - see LICENSE.rst
     2	# This module implements the base NDData class.
     3	
     4	
     5	from copy import deepcopy
     6	
     7	import numpy as np
     8	
     9	from astropy import log
    10	from astropy.units import Quantity, Unit
    11	from astropy.utils.masked import Masked, MaskedNDArray
    12	from astropy.utils.metadata import MetaData
    13	from astropy.wcs.wcsapi import SlicedLowLevelWCS  # noqa: F401
    14	from astropy.wcs.wcsapi import BaseHighLevelWCS, BaseLowLevelWCS, HighLevelWCSWrapper
    15	
    16	from .nddata_base import NDDataBase
    17	from .nduncertainty import NDUncertainty, UnknownUncertainty
    18	
    19	__all__ = ["NDData"]
    20	
    21	_meta_doc = """`dict`-like : Additional meta information about the dataset."""
    22	
    23	
    24	class NDData(NDDataBase):
    25	    """
    26	    A container for `numpy.ndarray`-based datasets, using the
    27	    `~astropy.nddata.NDDataBase` interface.
    28	
    29	    The key distinction from raw `numpy.ndarray` is the presence of
    30	    additional metadata such as uncertainty, mask, unit, a coordinate system
    31	    and/or a dictionary containing further meta information. This class *only*
    32	    provides a container for *storing* such datasets. For further functionality
    33	    take a look at the ``See also`` section.
    34	
    35	    See also: https://docs.astropy.org/en/stable/nddata/
    36	
    37	    Parameters
    38	    ----------
    39	    data : `numpy.ndarray`-like or `NDData`-like
    40	        The dataset.
    41	
    42	    uncertainty : any type, optional
    43	        Uncertainty in the dataset.
    44	        Should have an attribute ``uncertainty_type`` that defines what kind of
    45	        uncertainty is stored, for example ``"std"`` for standard deviation or
    46	        ``"var"`` for variance. A metaclass defining such an interface is
    47	        `NDUncertainty` - but isn't mandatory. If the uncertainty has no such
    48	        attribute the uncertainty is stored as `UnknownUncertainty`.
    49	        Defaults to ``None``.
    50	
    51	    mask : any type, optional
    52	        Mask for the dataset. Masks should follow the ``numpy`` convention that
    53	        **valid** data points are marked by ``False`` and **invalid** ones with
    54	        ``True``.
    55	        Defaults to ``None``.
    56	
    57	    wcs : any type, optional
    58	        World coordinate system (WCS) for the dataset.
    59	        Default is ``None``.
    60	
    61	    meta : `dict`-like object, optional
    62	        Additional meta information about the dataset. If no meta is provided
    63	        an empty `collections.OrderedDict` is created.
    64	        Default is ``None``.
    65	
    66	    unit : unit-like, optional
    67	        Unit for the dataset. Strings that can be converted to a
    68	        `~astropy.units.Unit` are allowed.
    69	        Default is ``None``.
    70	
    71	    copy : `bool`, optional
    72	        Indicates whether to save the arguments as copy. ``True`` copies
    73	        every attribute before saving it while ``False`` tries to save every
    74	        parameter as reference.
    75	        Note however that it is not always possible to save the input as
    76	        reference.
    77	        Default is ``False``.
    78	
    79	        .. versionadded:: 1.2
    80	
    81	    psf : `numpy.ndarray` or None, optional
    82	        Image representation of the PSF. In order for convolution to be flux-
    83	        preserving, this should generally be normalized to sum to unity.
    84	
    85	    Raises
    86	    ------
    87	    TypeError
    88	        In case ``data`` or ``meta`` don't meet the restrictions.
    89	
    90	    Notes
    91	    -----
    92	    Each attribute can be accessed through the homonymous instance attribute:
    93	    ``data`` in a `NDData` object can be accessed through the `data`
    94	    attribute::
    95	
    96	        >>> from astropy.nddata import NDData
    97	        >>> nd = NDData([1,2,3])
    98	        >>> nd.data
    99	        array([1, 2, 3])
   100	
   101	    Given a conflicting implicit and an explicit parameter during
   102	    initialization, for example the ``data`` is a `~astropy.units.Quantity` and
   103	    the unit parameter is not ``None``, then the implicit parameter is replaced
   104	    (without conversion) by the explicit one and a warning is issued::
   105	
   106	        >>> import numpy as np
   107	        >>> import astropy.units as u
   108	        >>> q = np.array([1,2,3,4]) * u.m
   109	        >>> nd2 = NDData(q, unit=u.cm)
   110	        INFO: overwriting Quantity's current unit with specified unit. [astropy.nddata.nddata]
   111	        >>> nd2.data  # doctest: +FLOAT_CMP
   112	        array([100., 200., 300., 400.])
   113	        >>> nd2.unit
   114	        Unit("cm")
   115	
   116	    See Also
   117	    --------
   118	    NDDataRef
   119	    NDDataArray
   120	    """
   121	
   122	    # Instead of a custom property use the MetaData descriptor also used for
   123	    # Tables. It will check if the meta is dict-like or raise an exception.
   124	    meta = MetaData(doc=_meta_doc, copy=False)
   125	
   126	    def __init__(
   127	        self,
   128	        data,
   129	        uncertainty=None,
   130	        mask=None,
   131	        wcs=None,
   132	        meta=None,
   133	        unit=None,
   134	        copy=False,
   135	        psf=None,
   136	    ):
   137	        # Rather pointless since the NDDataBase does not implement any setting
   138	        # but before the NDDataBase did call the uncertainty
   139	        # setter. But if anyone wants to alter this behavior again the call
   140	        # to the superclass NDDataBase should be in here.
   141	        super().__init__()
   142	
   143	        # Check if data is any type from which to collect some implicitly
   144	        # passed parameters.
   145	        if isinstance(data, NDData):  # don't use self.__class__ (issue #4137)
   146	            # Of course we need to check the data because subclasses with other
   147	            # init-logic might be passed in here. We could skip these
   148	            # tests if we compared for self.__class__ but that has other
   149	            # drawbacks.
   150	
   151	            # Comparing if there is an explicit and an implicit unit parameter.
   152	            # If that is the case use the explicit one and issue a warning
   153	            # that there might be a conflict. In case there is no explicit
   154	            # unit just overwrite the unit parameter with the NDData.unit
   155	            # and proceed as if that one was given as parameter. Same for the
   156	            # other parameters.
   157	            if unit is None and data.unit is not None:
   158	                unit = data.unit
   159	            elif unit is not None and data.unit is not None:
   160	                log.info("overwriting NDData's current unit with specified unit.")
   161	
   162	            if uncertainty is not None and data.uncertainty is not None:
   163	                log.info(
   164	                    "overwriting NDData's current "
   165	                    "uncertainty with specified uncertainty."
   166	                )
   167	            elif data.uncertainty is not None:
   168	                uncertainty = data.uncertainty
   169	
   170	            if mask is not None and data.mask is not None:
   171	                log.info("overwriting NDData's current mask with specified mask.")
   172	            elif data.mask is not None:
   173	                mask = data.mask
   174	
   175	            if wcs is not None and data.wcs is not None:
   176	                log.info("overwriting NDData's current wcs with specified wcs.")
   177	            elif data.wcs is not None:
   178	                wcs = data.wcs
   179	
   180	            if psf is not None and data.psf is not None:
   181	                log.info("Overwriting NDData's current psf with specified psf.")
   182	            elif data.psf is not None:
   183	                psf = data.psf
   184	
   185	            if meta is not None and data.meta is not None:
   186	                log.info("overwriting NDData's current meta with specified meta.")
   187	            elif data.meta is not None:
   188	                meta = data.meta
   189	
   190	            # get the data attribute as it is, and continue to process it:
   191	            data = data.data
   192	
   193	        # if the data is wrapped by astropy.utils.masked.Masked:
   194	        if isinstance(data, Masked):
   195	            # first get the mask if one is available:
   196	            if hasattr(data, "mask"):
   197	                if mask is not None:
   198	                    log.info(
   199	                        "overwriting Masked Quantity's current mask with specified mask."
   200	                    )
   201	                else:
   202	                    mask = data.mask
   203	
   204	            if isinstance(data, MaskedNDArray):
   205	                if unit is not None and hasattr(data, "unit") and data.unit != unit:
   206	                    log.info(
   207	                        "overwriting MaskedNDArray's current unit with specified unit."
   208	                    )
   209	                    data = data.to(unit).value
   210	                elif unit is None and hasattr(data, "unit"):
   211	                    unit = data.unit
   212	                    data = data.value
   213	
   214	                # now get the unmasked ndarray:
   215	                data = np.asarray(data)
   216	
   217	            if isinstance(data, Quantity):
   218	                # this is a Quantity:
   219	                if unit is not None and data.unit != unit:
   220	                    log.info("overwriting Quantity's current unit with specified unit.")
   221	                    data = data.to(unit)
   222	                elif unit is None and data.unit is not None:
   223	                    unit = data.unit
   224	                data = data.value
   225	
   226	        if isinstance(data, np.ma.masked_array):
   227	            if mask is not None:
   228	                log.info(
   229	                    "overwriting masked ndarray's current mask with specified mask."
   230	                )
   231	            else:
   232	                mask = data.mask
   233	            data = data.data
   234	
   235	        if isinstance(data, Quantity):
   236	            # this is a Quantity:
   237	            if unit is not None and data.unit != unit:
   238	                log.info("overwriting Quantity's current unit with specified unit.")
   239	                data = data.to(unit)
   240	            elif unit is None and data.unit is not None:
   241	                unit = data.unit
   242	            data = data.value
   243	
   244	        if isinstance(data, np.ndarray):
   245	            # check for mask from np.ma.masked_ndarray
   246	            if hasattr(data, "mask"):
   247	                if mask is not None:
   248	                    log.info(
   249	                        "overwriting masked ndarray's current mask with specified mask."
   250	                    )
   251	                else:
   252	                    mask = data.mask
   253	
   254	        # Quick check on the parameters if they match the requirements.
   255	        if (
   256	            not hasattr(data, "shape")
   257	            or not hasattr(data, "__getitem__")
   258	            or not hasattr(data, "__array__")
   259	        ):
   260	            # Data doesn't look like a numpy array, try converting it to
   261	            # one.
   262	            data = np.array(data, subok=True, copy=False)
   263	        # Another quick check to see if what we got looks like an array
   264	        # rather than an object (since numpy will convert a
   265	        # non-numerical/non-string inputs to an array of objects).
   266	        if data.dtype == "O":
   267	            raise TypeError("could not convert data to numpy array.")
   268	
   269	        if unit is not None:
   270	            unit = Unit(unit)
   271	
   272	        if copy:
   273	            # Data might have been copied before but no way of validating
   274	            # without another variable.
   275	            data = deepcopy(data)
   276	            mask = deepcopy(mask)
   277	            wcs = deepcopy(wcs)
   278	            psf = deepcopy(psf)
   279	            meta = deepcopy(meta)
   280	            uncertainty = deepcopy(uncertainty)
   281	            # Actually - copying the unit is unnecessary but better safe
   282	            # than sorry :-)
   283	            unit = deepcopy(unit)
   284	
   285	        # Store the attributes
   286	        self._data = data
   287	        self.mask = mask
   288	        self._wcs = None
   289	        if wcs is not None:
   290	            # Validate the wcs
   291	            self.wcs = wcs
   292	        self.meta = meta  # TODO: Make this call the setter sometime
   293	        self._unit = unit
   294	        # Call the setter for uncertainty to further check the uncertainty
   295	        self.uncertainty = uncertainty
   296	        self.psf = psf
   297	
   298	    def __str__(self):
   299	        data = str(self.data)
   300	        unit = f" {self.unit}" if self.unit is not None else ""
   301	
   302	        return data + unit
   303	
   304	    def __repr__(self):
   305	        prefix = self.__class__.__name__ + "("
   306	        data = np.array2string(self.data, separator=", ", prefix=prefix)
   307	        unit = f", unit='{self.unit}'" if self.unit is not None else ""
   308	
   309	        return f"{prefix}{data}{unit})"
   310	
   311	    @property
   312	    def data(self):
   313	        """
   314	        `~numpy.ndarray`-like : The stored dataset.
   315	        """
   316	        return self._data
   317	
   318	    @property
   319	    def mask(self):
   320	        """
   321	        any type : Mask for the dataset, if any.
   322	
   323	        Masks should follow the ``numpy`` convention that valid data points are
   324	        marked by ``False`` and invalid ones with ``True``.
   325	        """
   326	        return self._mask
   327	
   328	    @mask.setter
   329	    def mask(self, value):
   330	        self._mask = value
   331	
   332	    @property
   333	    def unit(self):
   334	        """
   335	        `~astropy.units.Unit` : Unit for the dataset, if any.
   336	        """
   337	        return self._unit
   338	
   339	    @property
   340	    def wcs(self):
   341	        """
   342	        any type : A world coordinate system (WCS) for the dataset, if any.
   343	        """
   344	        return self._wcs
   345	
   346	    @wcs.setter
   347	    def wcs(self, wcs):
   348	        if self._wcs is not None and wcs is not None:
   349	            raise ValueError(
   350	                "You can only set the wcs attribute with a WCS if no WCS is present."
   351	            )
   352	
   353	        if wcs is None or isinstance(wcs, BaseHighLevelWCS):
   354	            self._wcs = wcs
   355	        elif isinstance(wcs, BaseLowLevelWCS):
   356	            self._wcs = HighLevelWCSWrapper(wcs)
   357	        else:
   358	            raise TypeError(
   359	                "The wcs argument must implement either the high or low level WCS API."
   360	            )
   361	
   362	    @property
   363	    def psf(self):
   364	        return self._psf
   365	
   366	    @psf.setter
   367	    def psf(self, value):
   368	        self._psf = value
   369	
   370	    @property
   371	    def uncertainty(self):
   372	        """
   373	        any type : Uncertainty in the dataset, if any.
   374	
   375	        Should have an attribute ``uncertainty_type`` that defines what kind of
   376	        uncertainty is stored, such as ``'std'`` for standard deviation or
   377	        ``'var'`` for variance. A metaclass defining such an interface is
   378	        `~astropy.nddata.NDUncertainty` but isn't mandatory.
   379	        """
   380	        return self._uncertainty
   381	
   382	    @uncertainty.setter
   383	    def uncertainty(self, value):
   384	        if value is not None:
   385	            # There is one requirements on the uncertainty: That
   386	            # it has an attribute 'uncertainty_type'.
   387	            # If it does not match this requirement convert it to an unknown
   388	            # uncertainty.
   389	            if not hasattr(value, "uncertainty_type"):
   390	                log.info("uncertainty should have attribute uncertainty_type.")
   391	                value = UnknownUncertainty(value, copy=False)
   392	
   393	            # If it is a subclass of NDUncertainty we must set the
   394	            # parent_nddata attribute. (#4152)
   395	            if isinstance(value, NDUncertainty):
   396	                # In case the uncertainty already has a parent create a new
   397	                # instance because we need to assume that we don't want to
   398	                # steal the uncertainty from another NDData object
   399	                if value._parent_nddata is not None:
   400	                    value = value.__class__(value, copy=False)
   401	                # Then link it to this NDData instance (internally this needs
   402	                # to be saved as weakref but that's done by NDUncertainty
   403	                # setter).
   404	                value.parent_nddata = self
   405	        self._uncertainty = value
   406
```

---

## STEP 3

### RESPONSE
```
Now let's look at the NDDataRef class:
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
Now let's look at the NDArithmeticMixin class:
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
Let's look at the `_arithmetic_mask` method which is likely where the issue is:
```

### ACTION
```
str_replace_editor view /testbed/astropy/nddata/mixins/ndarithmetic.py  --view_range 485 527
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
Now let's look at the issue more closely. The problem is in the mask propagation when one operand has a mask and the other doesn't. Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text 'import numpy as np
from astropy.nddata import NDDataRef

# Create test data
array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])

# Create NDDataRef objects
nref_nomask = NDDataRef(array)
nref_mask = NDDataRef(array, mask=mask)

print("Testing mask propagation in NDDataRef arithmetic operations:")

# Test 1: multiply no mask by constant (no mask * no mask)
print("\nTest 1: multiply no mask by constant (no mask * no mask)")
try:
    result = nref_nomask.multiply(1., handle_mask=np.bitwise_or)
    print(f"Result mask: {result.mask}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test 2: multiply no mask by itself (no mask * no mask)
print("\nTest 2: multiply no mask by itself (no mask * no mask)")
try:
    result = nref_nomask.multiply(nref_nomask, handle_mask=np.bitwise_or)
    print(f"Result mask: {result.mask}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test 3: multiply mask by constant (mask * no mask)
print("\nTest 3: multiply mask by constant (mask * no mask)")
try:
    result = nref_mask.multiply(1., handle_mask=np.bitwise_or)
    print(f"Result mask: {result.mask}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test 4: multiply mask by itself (mask * mask)
print("\nTest 4: multiply mask by itself (mask * mask)")
try:
    result = nref_mask.multiply(nref_mask, handle_mask=np.bitwise_or)
    print(f"Result mask: {result.mask}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test 5: multiply mask by no mask (mask * no mask)
print("\nTest 5: multiply mask by no mask (mask * no mask)")
try:
    result = nref_mask.multiply(nref_nomask, handle_mask=np.bitwise_or)
    print(f"Result mask: {result.mask}")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 7

### RESPONSE
```
Let's run the script to confirm the issue:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Testing mask propagation in NDDataRef arithmetic operations:

Test 1: multiply no mask by constant (no mask * no mask)
Result mask: None

Test 2: multiply no mask by itself (no mask * no mask)
Result mask: None

Test 3: multiply mask by constant (mask * no mask)
Error: TypeError: unsupported operand type(s) for |: 'int' and 'NoneType'

Test 4: multiply mask by itself (mask * mask)
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Test 5: multiply mask by no mask (mask * no mask)
Error: TypeError: unsupported operand type(s) for |: 'int' and 'NoneType'
```

---

## STEP 8

### RESPONSE
```
Now I understand the issue. When one operand has a mask and the other doesn't, the `handle_mask` function (in this case `np.bitwise_or`) is trying to operate on the mask and `None`, which causes the error.

Let's look at the `_arithmetic_mask` method more closely. The issue is in the implementation of this method. When one operand has a mask and the other doesn't, it should just return a copy of the existing mask, but it's trying to apply the `handle_mask` function to the mask and `None`.

Let's fix the issue by modifying the `_arithmetic_mask` method:
```

### ACTION
```
str_replace_editor str_replace /testbed/astropy/nddata/mixins/ndarithmetic.py   --old_str '    def _arithmetic_mask(self, operation, operand, handle_mask, axis=None, **kwds):
        """
        Calculate the resulting mask.

        This is implemented as the piecewise ``or`` operation if both have a
        mask.

        Parameters
        ----------
        operation : callable
            see :meth:`NDArithmeticMixin._arithmetic` parameter description.
            By default, the ``operation`` will be ignored.

        operand : `NDData`-like instance
            The second operand wrapped in an instance of the same class as
            self.

        handle_mask : callable
            see :meth:`NDArithmeticMixin.add`

        kwds :
            Additional parameters given to ``handle_mask``.

        Returns
        -------
        result_mask : any type
            If only one mask was present this mask is returned.
            If neither had a mask ``None`` is returned. Otherwise
            ``handle_mask`` must create (and copy) the returned mask.
        """
        # If only one mask is present we need not bother about any type checks
        if (
            self.mask is None and operand is not None and operand.mask is None
        ) or handle_mask is None:
            return None
        elif self.mask is None and operand is not None:
            # Make a copy so there is no reference in the result.
            return deepcopy(operand.mask)
        elif operand is None:
            return deepcopy(self.mask)
        else:
            # Now lets calculate the resulting mask (operation enforces copy)
            return handle_mask(self.mask, operand.mask, **kwds)' --new_str '    def _arithmetic_mask(self, operation, operand, handle_mask, axis=None, **kwds):
        """
        Calculate the resulting mask.

        This is implemented as the piecewise ``or`` operation if both have a
        mask.

        Parameters
        ----------
        operation : callable
            see :meth:`NDArithmeticMixin._arithmetic` parameter description.
            By default, the ``operation`` will be ignored.

        operand : `NDData`-like instance
            The second operand wrapped in an instance of the same class as
            self.

        handle_mask : callable
            see :meth:`NDArithmeticMixin.add`

        kwds :
            Additional parameters given to ``handle_mask``.

        Returns
        -------
        result_mask : any type
            If only one mask was present this mask is returned.
            If neither had a mask ``None`` is returned. Otherwise
            ``handle_mask`` must create (and copy) the returned mask.
        """
        # If only one mask is present we need not bother about any type checks
        if (
            self.mask is None and operand is not None and operand.mask is None
        ) or handle_mask is None:
            return None
        elif self.mask is None and operand is not None:
            # Make a copy so there is no reference in the result.
            return deepcopy(operand.mask)
        elif operand is None or operand.mask is None:
            # If operand is None or operand has no mask, return a copy of self.mask
            return deepcopy(self.mask)
        else:
            # Now lets calculate the resulting mask (operation enforces copy)
            return handle_mask(self.mask, operand.mask, **kwds)'
```

### OBSERVATION
```
The file /testbed/astropy/nddata/mixins/ndarithmetic.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/astropy/nddata/mixins/ndarithmetic.py:
   480	            axis_kwarg = dict(axis=kwds["axis"]) if "axis" in kwds else dict()
   481	            return self.uncertainty.propagate(
   482	                operation, operand, result, correlation, **axis_kwarg
   483	            )
   484	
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
   523	        elif operand is None or operand.mask is None:
   524	            # If operand is None or operand has no mask, return a copy of self.mask
   525	            return deepcopy(self.mask)
   526	        else:
   527	            # Now lets calculate the resulting mask (operation enforces copy)
   528	            return handle_mask(self.mask, operand.mask, **kwds)
   529	
   530	    def _arithmetic_wcs(self, operation, operand, compare_wcs, **kwds):
   531	        """
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 9

### RESPONSE
```
The changes look good. I've modified the `_arithmetic_mask` method to handle the case where the operand has no mask by simply returning a copy of the self.mask. This should fix the issue where the `handle_mask` function was trying to operate on a mask and `None`.

Now let's run our test script again to see if the issue is fixed:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Testing mask propagation in NDDataRef arithmetic operations:

Test 1: multiply no mask by constant (no mask * no mask)
Result mask: None

Test 2: multiply no mask by itself (no mask * no mask)
Result mask: None

Test 3: multiply mask by constant (mask * no mask)
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Test 4: multiply mask by itself (mask * mask)
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Test 5: multiply mask by no mask (mask * no mask)
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]
```

---

## STEP 10

### RESPONSE
```
Great! The issue is fixed. Now let's create a more comprehensive test to ensure our fix works for all arithmetic operations:
```

### ACTION
```
str_replace_editor create /testbed/comprehensive_test.py --file_text 'import numpy as np
from astropy.nddata import NDDataRef

# Create test data
array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])

# Create NDDataRef objects
nref_nomask = NDDataRef(array)
nref_mask = NDDataRef(array, mask=mask)

def test_operation(operation_name, a, b, handle_mask=np.bitwise_or):
    """Test an arithmetic operation between two NDDataRef objects."""
    print(f"\nTesting {operation_name}:")
    try:
        if operation_name == "add":
            result = a.add(b, handle_mask=handle_mask)
        elif operation_name == "subtract":
            result = a.subtract(b, handle_mask=handle_mask)
        elif operation_name == "multiply":
            result = a.multiply(b, handle_mask=handle_mask)
        elif operation_name == "divide":
            result = a.divide(b, handle_mask=handle_mask)
        
        print(f"Result mask: {result.mask}")
        return True
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")
        return False

print("Testing mask propagation in NDDataRef arithmetic operations:")

# Test all operations with different mask combinations
operations = ["add", "subtract", "multiply", "divide"]

# Case 1: no mask with constant
print("\n=== Case 1: no mask with constant ===")
for op in operations:
    test_operation(op, nref_nomask, 1.0)

# Case 2: no mask with no mask
print("\n=== Case 2: no mask with no mask ===")
for op in operations:
    test_operation(op, nref_nomask, nref_nomask)

# Case 3: mask with constant
print("\n=== Case 3: mask with constant ===")
for op in operations:
    test_operation(op, nref_mask, 1.0)

# Case 4: mask with mask
print("\n=== Case 4: mask with mask ===")
for op in operations:
    test_operation(op, nref_mask, nref_mask)

# Case 5: mask with no mask
print("\n=== Case 5: mask with no mask ===")
for op in operations:
    test_operation(op, nref_mask, nref_nomask)

# Case 6: no mask with mask
print("\n=== Case 6: no mask with mask ===")
for op in operations:
    test_operation(op, nref_nomask, nref_mask)

# Test with different mask handling functions
print("\n=== Testing with different mask handling functions ===")
mask_handlers = [np.logical_or, np.logical_and, np.logical_xor]
for handler in mask_handlers:
    print(f"\nTesting with {handler.__name__}:")
    test_operation("add", nref_mask, nref_nomask, handle_mask=handler)
    test_operation("add", nref_mask, 1.0, handle_mask=handler)'
```

### OBSERVATION
```
File created successfully at: /testbed/comprehensive_test.py
```

---

## STEP 11

### RESPONSE
```
Let's run the comprehensive test:
```

### ACTION
```
cd /testbed && python comprehensive_test.py
```

### OBSERVATION
```
Testing mask propagation in NDDataRef arithmetic operations:

=== Case 1: no mask with constant ===

Testing add:
Result mask: None

Testing subtract:
Result mask: None

Testing multiply:
Result mask: None

Testing divide:
Result mask: None

=== Case 2: no mask with no mask ===

Testing add:
Result mask: None

Testing subtract:
Result mask: None

Testing multiply:
Result mask: None

Testing divide:
/testbed/astropy/nddata/mixins/ndarithmetic.py:380: RuntimeWarning: invalid value encountered in divide
  result = operation(self.data, operand.data)
Result mask: None

=== Case 3: mask with constant ===

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing subtract:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing multiply:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing divide:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

=== Case 4: mask with mask ===

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing subtract:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing multiply:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing divide:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

=== Case 5: mask with no mask ===

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing subtract:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing multiply:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing divide:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

=== Case 6: no mask with mask ===

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing subtract:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing multiply:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing divide:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

=== Testing with different mask handling functions ===

Testing with logical_or:

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing with logical_and:

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing with logical_xor:

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]

Testing add:
Result mask: [[ 0  1 64]
 [ 8  0  1]
 [ 2  1  0]]
```

---

## STEP 12

### RESPONSE
```
Excellent! All the tests pass. Our fix works for all arithmetic operations and different mask handling functions.

Let's summarize what we did:

1. We identified the issue in the `_arithmetic_mask` method of the `NDArithmeticMixin` class. The problem was that when one operand had a mask and the other didn't, the method was trying to apply the `handle_mask` function to the mask and `None`, which caused a TypeError.

2. We fixed the issue by modifying the `_arithmetic_mask` method to handle the case where the operand has no mask by simply returning a copy of the self.mask. This ensures that when one operand has a mask and the other doesn't, the mask is properly propagated to the result.

3. We tested our fix with a comprehensive test that covers all arithmetic operations and different mask handling functions, and confirmed that it works correctly.

The fix is minimal and focused on the specific issue mentioned in the PR description. It ensures that when one operand has a mask and the other doesn't, the mask is properly propagated to the result, which is the expected behavior.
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
diff --git a/astropy/nddata/mixins/ndarithmetic.py b/astropy/nddata/mixins/ndarithmetic.py
index 4153dfccb2..cd839a546b 100644
--- a/astropy/nddata/mixins/ndarithmetic.py
+++ b/astropy/nddata/mixins/ndarithmetic.py
@@ -520,7 +520,8 @@ class NDArithmeticMixin:
         elif self.mask is None and operand is not None:
             # Make a copy so there is no reference in the result.
             return deepcopy(operand.mask)
-        elif operand is None:
+        elif operand is None or operand.mask is None:
+            # If operand is None or operand has no mask, return a copy of self.mask
             return deepcopy(self.mask)
         else:
             # Now lets calculate the resulting mask (operation enforces copy)
diff --git a/comprehensive_test.py b/comprehensive_test.py
new file mode 100644
index 0000000000..28ac547898
--- /dev/null
+++ b/comprehensive_test.py
@@ -0,0 +1,72 @@
+import numpy as np
+from astropy.nddata import NDDataRef
+
+# Create test data
+array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
+mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])
+
+# Create NDDataRef objects
+nref_nomask = NDDataRef(array)
+nref_mask = NDDataRef(array, mask=mask)
+
+def test_operation(operation_name, a, b, handle_mask=np.bitwise_or):
+    """Test an arithmetic operation between two NDDataRef objects."""
+    print(f"\nTesting {operation_name}:")
+    try:
+        if operation_name == "add":
+            result = a.add(b, handle_mask=handle_mask)
+        elif operation_name == "subtract":
+            result = a.subtract(b, handle_mask=handle_mask)
+        elif operation_name == "multiply":
+            result = a.multiply(b, handle_mask=handle_mask)
+        elif operation_name == "divide":
+            result = a.divide(b, handle_mask=handle_mask)
+        
+        print(f"Result mask: {result.mask}")
+        return True
+    except Exception as e:
+        print(f"Error: {type(e).__name__}: {e}")
+        return False
+
+print("Testing mask propagation in NDDataRef arithmetic operations:")
+
+# Test all operations with different mask combinations
+operations = ["add", "subtract", "multiply", "divide"]
+
+# Case 1: no mask with constant
+print("\n=== Case 1: no mask with constant ===")
+for op in operations:
+    test_operation(op, nref_nomask, 1.0)
+
+# Case 2: no mask with no mask
+print("\n=== Case 2: no mask with no mask ===")
+for op in operations:
+    test_operation(op, nref_nomask, nref_nomask)
+
+# Case 3: mask with constant
+print("\n=== Case 3: mask with constant ===")
+for op in operations:
+    test_operation(op, nref_mask, 1.0)
+
+# Case 4: mask with mask
+print("\n=== Case 4: mask with mask ===")
+for op in operations:
+    test_operation(op, nref_mask, nref_mask)
+
+# Case 5: mask with no mask
+print("\n=== Case 5: mask with no mask ===")
+for op in operations:
+    test_operation(op, nref_mask, nref_nomask)
+
+# Case 6: no mask with mask
+print("\n=== Case 6: no mask with mask ===")
+for op in operations:
+    test_operation(op, nref_nomask, nref_mask)
+
+# Test with different mask handling functions
+print("\n=== Testing with different mask handling functions ===")
+mask_handlers = [np.logical_or, np.logical_and, np.logical_xor]
+for handler in mask_handlers:
+    print(f"\nTesting with {handler.__name__}:")
+    test_operation("add", nref_mask, nref_nomask, handle_mask=handler)
+    test_operation("add", nref_mask, 1.0, handle_mask=handler)
\ No newline at end of file
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100644
index 0000000000..b7c6ff452e
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,52 @@
+import numpy as np
+from astropy.nddata import NDDataRef
+
+# Create test data
+array = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
+mask = np.array([[0, 1, 64], [8, 0, 1], [2, 1, 0]])
+
+# Create NDDataRef objects
+nref_nomask = NDDataRef(array)
+nref_mask = NDDataRef(array, mask=mask)
+
+print("Testing mask propagation in NDDataRef arithmetic operations:")
+
+# Test 1: multiply no mask by constant (no mask * no mask)
+print("\nTest 1: multiply no mask by constant (no mask * no mask)")
+try:
+    result = nref_nomask.multiply(1., handle_mask=np.bitwise_or)
+    print(f"Result mask: {result.mask}")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test 2: multiply no mask by itself (no mask * no mask)
+print("\nTest 2: multiply no mask by itself (no mask * no mask)")
+try:
+    result = nref_nomask.multiply(nref_nomask, handle_mask=np.bitwise_or)
+    print(f"Result mask: {result.mask}")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test 3: multiply mask by constant (mask * no mask)
+print("\nTest 3: multiply mask by constant (mask * no mask)")
+try:
+    result = nref_mask.multiply(1., handle_mask=np.bitwise_or)
+    print(f"Result mask: {result.mask}")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test 4: multiply mask by itself (mask * mask)
+print("\nTest 4: multiply mask by itself (mask * mask)")
+try:
+    result = nref_mask.multiply(nref_mask, handle_mask=np.bitwise_or)
+    print(f"Result mask: {result.mask}")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test 5: multiply mask by no mask (mask * no mask)
+print("\nTest 5: multiply mask by no mask (mask * no mask)")
+try:
+    result = nref_mask.multiply(nref_nomask, handle_mask=np.bitwise_or)
+    print(f"Result mask: {result.mask}")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
\ No newline at end of file

</diff>
```

---

## STEP 13

### RESPONSE
```
Let me clean up the test files and submit again:
```

### ACTION
```
rm /testbed/reproduce_issue.py /testbed/comprehensive_test.py
```

---

## STEP 14

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/astropy/nddata/mixins/ndarithmetic.py b/astropy/nddata/mixins/ndarithmetic.py
index 4153dfccb2..cd839a546b 100644
--- a/astropy/nddata/mixins/ndarithmetic.py
+++ b/astropy/nddata/mixins/ndarithmetic.py
@@ -520,7 +520,8 @@ class NDArithmeticMixin:
         elif self.mask is None and operand is not None:
             # Make a copy so there is no reference in the result.
             return deepcopy(operand.mask)
-        elif operand is None:
+        elif operand is None or operand.mask is None:
+            # If operand is None or operand has no mask, return a copy of self.mask
             return deepcopy(self.mask)
         else:
             # Now lets calculate the resulting mask (operation enforces copy)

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

