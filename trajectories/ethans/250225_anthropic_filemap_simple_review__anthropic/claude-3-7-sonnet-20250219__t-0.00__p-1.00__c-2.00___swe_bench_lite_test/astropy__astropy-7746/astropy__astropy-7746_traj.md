# TRAJECTORY ANALYSIS

## Instance ID: astropy__astropy-7746

## Problem Statement
```
Issue when passing empty lists/arrays to WCS transformations
The following should not fail but instead should return empty lists/arrays:

```
In [1]: from astropy.wcs import WCS

In [2]: wcs = WCS('2MASS_h.fits')

In [3]: wcs.wcs_pix2world([], [], 0)
---------------------------------------------------------------------------
InconsistentAxisTypesError                Traceback (most recent call last)
<ipython-input-3-e2cc0e97941a> in <module>()
----> 1 wcs.wcs_pix2world([], [], 0)

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in wcs_pix2world(self, *args, **kwargs)
   1352         return self._array_converter(
   1353             lambda xy, o: self.wcs.p2s(xy, o)['world'],
-> 1354             'output', *args, **kwargs)
   1355     wcs_pix2world.__doc__ = """
   1356         Transforms pixel coordinates to world coordinates by doing

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in _array_converter(self, func, sky, ra_dec_order, *args)
   1267                     "a 1-D array for each axis, followed by an origin.")
   1268 
-> 1269             return _return_list_of_arrays(axes, origin)
   1270 
   1271         raise TypeError(

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in _return_list_of_arrays(axes, origin)
   1223             if ra_dec_order and sky == 'input':
   1224                 xy = self._denormalize_sky(xy)
-> 1225             output = func(xy, origin)
   1226             if ra_dec_order and sky == 'output':
   1227                 output = self._normalize_sky(output)

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in <lambda>(xy, o)
   1351             raise ValueError("No basic WCS settings were created.")
   1352         return self._array_converter(
-> 1353             lambda xy, o: self.wcs.p2s(xy, o)['world'],
   1354             'output', *args, **kwargs)
   1355     wcs_pix2world.__doc__ = """

InconsistentAxisTypesError: ERROR 4 in wcsp2s() at line 2646 of file cextern/wcslib/C/wcs.c:
ncoord and/or nelem inconsistent with the wcsprm.
```

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue with empty lists/arrays in WCS transformations. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the relevant files:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -i wcs
```

### OBSERVATION
```
/testbed/docs/wcs/examples/from_file.py
/testbed/docs/wcs/examples/programmatic.py
/testbed/astropy/visualization/wcsaxes/tests/test_formatter_locator.py
/testbed/astropy/visualization/wcsaxes/tests/__init__.py
/testbed/astropy/visualization/wcsaxes/tests/test_utils.py
/testbed/astropy/visualization/wcsaxes/tests/test_transforms.py
/testbed/astropy/visualization/wcsaxes/tests/test_images.py
/testbed/astropy/visualization/wcsaxes/tests/setup_package.py
/testbed/astropy/visualization/wcsaxes/tests/test_frame.py
/testbed/astropy/visualization/wcsaxes/tests/test_transform_coord_meta.py
/testbed/astropy/visualization/wcsaxes/tests/test_coordinate_helpers.py
/testbed/astropy/visualization/wcsaxes/tests/test_display_world_coordinates.py
/testbed/astropy/visualization/wcsaxes/tests/test_misc.py
/testbed/astropy/visualization/wcsaxes/tests/datasets.py
/testbed/astropy/visualization/wcsaxes/core.py
/testbed/astropy/visualization/wcsaxes/coordinate_range.py
/testbed/astropy/visualization/wcsaxes/transforms.py
/testbed/astropy/visualization/wcsaxes/__init__.py
/testbed/astropy/visualization/wcsaxes/patches.py
/testbed/astropy/visualization/wcsaxes/formatter_locator.py
/testbed/astropy/visualization/wcsaxes/ticklabels.py
/testbed/astropy/visualization/wcsaxes/grid_paths.py
/testbed/astropy/visualization/wcsaxes/ticks.py
/testbed/astropy/visualization/wcsaxes/coordinates_map.py
/testbed/astropy/visualization/wcsaxes/coordinate_helpers.py
/testbed/astropy/visualization/wcsaxes/utils.py
/testbed/astropy/visualization/wcsaxes/axislabels.py
/testbed/astropy/visualization/wcsaxes/frame.py
/testbed/astropy/wcs/tests/test_wcs.py
/testbed/astropy/wcs/tests/test_wcsprm.py
/testbed/astropy/wcs/tests/__init__.py
/testbed/astropy/wcs/tests/test_utils.py
/testbed/astropy/wcs/tests/test_profiling.py
/testbed/astropy/wcs/tests/test_pickle.py
/testbed/astropy/wcs/tests/extension/__init__.py
/testbed/astropy/wcs/tests/extension/setup.py
/testbed/astropy/wcs/tests/extension/test_extension.py
/testbed/astropy/wcs/__init__.py
/testbed/astropy/wcs/setup_package.py
/testbed/astropy/wcs/wcslint.py
/testbed/astropy/wcs/_docutil.py
/testbed/astropy/wcs/utils.py
/testbed/astropy/wcs/wcs.py
/testbed/astropy/wcs/docstrings.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, the issue is in the `wcs_pix2world` method of the `WCS` class. Let's look at the `wcs.py` file:
```

### ACTION
```
str_replace_editor view /testbed/astropy/wcs/wcs.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # Licensed under a 3-clause BSD style license - see LICENSE.rst
     2 """
     3 Under the hood, there are 3 separate classes that perform different
     4 parts of the transformation:
     5 
     6    - `~astropy.wcs.Wcsprm`: Is a direct wrapper of the core WCS
     7      functionality in `wcslib`_.  (This includes TPV and TPD
     8      polynomial distortion, but not SIP distortion).
     9 
    10    - `~astropy.wcs.Sip`: Handles polynomial distortion as defined in the
    11      `SIP`_ convention.
    12 
    13    - `~astropy.wcs.DistortionLookupTable`: Handles `distortion paper`_
    14      lookup tables.
    15 
    16 Additionally, the class `WCS` aggregates all of these transformations
    17 together in a pipeline:
    18 
    19    - Detector to image plane correction (by a pair of
    20      `~astropy.wcs.DistortionLookupTable` objects).
    21 
    22    - `SIP`_ distortion correction (by an underlying `~astropy.wcs.Sip`
    23      object)
    24 
    25    - `distortion paper`_ table-lookup correction (by a pair of
    26      `~astropy.wcs.DistortionLookupTable` objects).
    27 
    28    - `wcslib`_ WCS transformation (by a `~astropy.wcs.Wcsprm` object)
    29 
    30 """
    31 
    32 # STDLIB
    33 import copy
    34 import io
    35 import itertools
    36 import os
    37 import re
    38 import textwrap
    39 import warnings
    40 import builtins
    41 
    42 # THIRD-PARTY
    43 import numpy as np
    44 
    45 # LOCAL
    46 from .. import log
    47 from ..io import fits
    48 from . import _docutil as __
    49 try:
    50     from . import _wcs
    51 except ImportError:
    52     if not _ASTROPY_SETUP_:
    53         raise
    54     else:
    55         _wcs = None
    56 
    57 from ..utils.compat import possible_filename
    58 from ..utils.exceptions import AstropyWarning, AstropyUserWarning, AstropyDeprecationWarning
    59 
    60 __all__ = ['FITSFixedWarning', 'WCS', 'find_all_wcs',
    61            'DistortionLookupTable', 'Sip', 'Tabprm', 'Wcsprm',
    62            'WCSBase', 'validate', 'WcsError', 'SingularMatrixError',
    63            'InconsistentAxisTypesError', 'InvalidTransformError',
    64            'InvalidCoordinateError', 'NoSolutionError',
    65            'InvalidSubimageSpecificationError', 'NoConvergence',
    66            'NonseparableSubimageCoordinateSystemError',
    67            'NoWcsKeywordsFoundError', 'InvalidTabularParametersError']
    68 
    69 
    70 __doctest_skip__ = ['WCS.all_world2pix']
    71 
    72 
    73 if _wcs is not None:
    74     _parsed_version = _wcs.__version__.split('.')
    75     if int(_parsed_version[0]) == 5 and int(_parsed_version[1]) < 8:
    76         raise ImportError(
    77             "astropy.wcs is built with wcslib {0}, but only versions 5.8 and "
    78             "later on the 5.x series are known to work.  The version of wcslib "
    79             "that ships with astropy may be used.")
    80 
    81     if not _wcs._sanity_check():
    82         raise RuntimeError(
    83         "astropy.wcs did not pass its sanity check for your build "
    84         "on your platform.")
    85 
    86     WCSBase = _wcs._Wcs
    87     DistortionLookupTable = _wcs.DistortionLookupTable
    88     Sip = _wcs.Sip
    89     Wcsprm = _wcs.Wcsprm
    90     Tabprm = _wcs.Tabprm
    91     WcsError = _wcs.WcsError
    92     SingularMatrixError = _wcs.SingularMatrixError
    93     InconsistentAxisTypesError = _wcs.InconsistentAxisTypesError
    94     InvalidTransformError = _wcs.InvalidTransformError
    95     InvalidCoordinateError = _wcs.InvalidCoordinateError
    96     NoSolutionError = _wcs.NoSolutionError
    97     InvalidSubimageSpecificationError = _wcs.InvalidSubimageSpecificationError
    98     NonseparableSubimageCoordinateSystemError = _wcs.NonseparableSubimageCoordinateSystemError
    99     NoWcsKeywordsFoundError = _wcs.NoWcsKeywordsFoundError
   100     InvalidTabularParametersError = _wcs.InvalidTabularParametersError
   101 
   102     # Copy all the constants from the C extension into this module's namespace
   103     for key, val in _wcs.__dict__.items():
   104         if key.startswith(('WCSSUB', 'WCSHDR', 'WCSHDO')):
   105             locals()[key] = val
   106             __all__.append(key)
   107 else:
   108     WCSBase = object
   109     Wcsprm = object
   110     DistortionLookupTable = object
   111     Sip = object
   112     Tabprm = object
   113     WcsError = None
   114     SingularMatrixError = None
   115     InconsistentAxisTypesError = None
   116     InvalidTransformError = None
   117     InvalidCoordinateError = None
   118     NoSolutionError = None
   119     InvalidSubimageSpecificationError = None
   120     NonseparableSubimageCoordinateSystemError = None
   121     NoWcsKeywordsFoundError = None
   122     InvalidTabularParametersError = None
   123 
   124 
   125 # Additional relax bit flags
   126 WCSHDO_SIP = 0x80000
   127 
   128 # Regular expression defining SIP keyword It matches keyword that starts with A
   129 # or B, optionally followed by P, followed by an underscore then a number in
   130 # range of 0-19, followed by an underscore and another number in range of 0-19.
   131 # Keyword optionally ends with a capital letter.
   132 SIP_KW = re.compile('''^[AB]P?_1?[0-9]_1?[0-9][A-Z]?$''')
   133 
   134 
   135 def _parse_keysel(keysel):
   136 ... eliding lines 136-152 ...
   153 
   154 
   155 class NoConvergence(Exception):
   156     """
   157     An error class used to report non-convergence and/or divergence
   158     of numerical methods. It is used to report errors in the
   159     iterative solution used by
   160     the :py:meth:`~astropy.wcs.WCS.all_world2pix`.
   161 
   162     Attributes
   163     ----------
   164 
   165     best_solution : `numpy.ndarray`
   166         Best solution achieved by the numerical method.
   167 
   168     accuracy : `numpy.ndarray`
   169         Accuracy of the ``best_solution``.
   170 
   171     niter : `int`
   172         Number of iterations performed by the numerical method
   173         to compute ``best_solution``.
   174 
   175     divergent : None, `numpy.ndarray`
   176         Indices of the points in ``best_solution`` array
   177         for which the solution appears to be divergent. If the
   178         solution does not diverge, ``divergent`` will be set to `None`.
   179 
   180     slow_conv : None, `numpy.ndarray`
   181         Indices of the solutions in ``best_solution`` array
   182         for which the solution failed to converge within the
   183         specified maximum number of iterations. If there are no
   184         non-converging solutions (i.e., if the required accuracy
   185         has been achieved for all input data points)
   186         then ``slow_conv`` will be set to `None`.
   187 
   188     """
   189 
   190     def __init__(self, *args, best_solution=None, accuracy=None, niter=None,
   191                  divergent=None, slow_conv=None, **kwargs):
   192 ... eliding lines 192-204 ...
   205 
   206 
   207 class FITSFixedWarning(AstropyWarning):
   208     """
   209     The warning raised when the contents of the FITS header have been
   210     modified to be standards compliant.
   211     """
   212     pass
   213 
   214 
   215 class WCS(WCSBase):
   216     """WCS objects perform standard WCS transformations, and correct for
   217     `SIP`_ and `distortion paper`_ table-lookup transformations, based
   218     on the WCS keywords and supplementary data read from a FITS file.
   219 
   220     Parameters
   221     ----------
   222     header : astropy.io.fits header object, Primary HDU, Image HDU, string, dict-like, or None, optional
   223         If *header* is not provided or None, the object will be
   224         initialized to default values.
   225 
   226     fobj : An astropy.io.fits file (hdulist) object, optional
   227         It is needed when header keywords point to a `distortion
   228         paper`_ lookup table stored in a different extension.
   229 
   230     key : str, optional
   231         The name of a particular WCS transform to use.  This may be
   232         either ``' '`` or ``'A'``-``'Z'`` and corresponds to the
   233         ``\"a\"`` part of the ``CTYPEia`` cards.  *key* may only be
   234         provided if *header* is also provided.
   235 
   236     minerr : float, optional
   237         The minimum value a distortion correction must have in order
   238         to be applied. If the value of ``CQERRja`` is smaller than
   239         *minerr*, the corresponding distortion is not applied.
   240 
   241     relax : bool or int, optional
   242         Degree of permissiveness:
   243 
   244         - `True` (default): Admit all recognized informal extensions
   245           of the WCS standard.
   246 
   247         - `False`: Recognize only FITS keywords defined by the
   248           published WCS standard.
   249 
   250         - `int`: a bit field selecting specific extensions to accept.
   251           See :ref:`relaxread` for details.
   252 
   253     naxis : int or sequence, optional
   254         Extracts specific coordinate axes using
   255         :meth:`~astropy.wcs.Wcsprm.sub`.  If a header is provided, and
   256         *naxis* is not ``None``, *naxis* will be passed to
   257         :meth:`~astropy.wcs.Wcsprm.sub` in order to select specific
   258         axes from the header.  See :meth:`~astropy.wcs.Wcsprm.sub` for
   259         more details about this parameter.
   260 
   261     keysel : sequence of flags, optional
   262         A sequence of flags used to select the keyword types
   263         considered by wcslib.  When ``None``, only the standard image
   264         header keywords are considered (and the underlying wcspih() C
   265         function is called).  To use binary table image array or pixel
   266         list keywords, *keysel* must be set.
   267 
   268         Each element in the list should be one of the following
   269         strings:
   270 
   271         - 'image': Image header keywords
   272 
   273         - 'binary': Binary table image array keywords
   274 
   275         - 'pixel': Pixel list keywords
   276 
   277         Keywords such as ``EQUIna`` or ``RFRQna`` that are common to
   278         binary table image arrays and pixel lists (including
   279         ``WCSNna`` and ``TWCSna``) are selected by both 'binary' and
   280         'pixel'.
   281 
   282     colsel : sequence of int, optional
   283         A sequence of table column numbers used to restrict the WCS
   284         transformations considered to only those pertaining to the
   285         specified columns.  If `None`, there is no restriction.
   286 
   287     fix : bool, optional
   288         When `True` (default), call `~astropy.wcs.Wcsprm.fix` on
   289         the resulting object to fix any non-standard uses in the
   290         header.  `FITSFixedWarning` Warnings will be emitted if any
   291         changes were made.
   292 
   293     translate_units : str, optional
   294         Specify which potentially unsafe translations of non-standard
   295         unit strings to perform.  By default, performs none.  See
   296         `WCS.fix` for more information about this parameter.  Only
   297         effective when ``fix`` is `True`.
   298 
   299     Raises
   300     ------
   301     MemoryError
   302          Memory allocation failed.
   303 
   304     ValueError
   305          Invalid key.
   306 
   307     KeyError
   308          Key not found in FITS header.
   309 
   310     ValueError
   311          Lookup table distortion present in the header but *fobj* was
   312          not provided.
   313 
   314     Notes
   315     -----
   316 
   317     1. astropy.wcs supports arbitrary *n* dimensions for the core WCS
   318        (the transformations handled by WCSLIB).  However, the
   319        `distortion paper`_ lookup table and `SIP`_ distortions must be
   320        two dimensional.  Therefore, if you try to create a WCS object
   321        where the core WCS has a different number of dimensions than 2
   322        and that object also contains a `distortion paper`_ lookup
   323        table or `SIP`_ distortion, a `ValueError`
   324        exception will be raised.  To avoid this, consider using the
   325        *naxis* kwarg to select two dimensions from the core WCS.
   326 
   327     2. The number of coordinate axes in the transformation is not
   328        determined directly from the ``NAXIS`` keyword but instead from
   329        the highest of:
   330 
   331            - ``NAXIS`` keyword
   332 
   333            - ``WCSAXESa`` keyword
   334 
   335            - The highest axis number in any parameterized WCS keyword.
   336              The keyvalue, as well as the keyword, must be
   337              syntactically valid otherwise it will not be considered.
   338 
   339        If none of these keyword types is present, i.e. if the header
   340        only contains auxiliary WCS keywords for a particular
   341        coordinate representation, then no coordinate description is
   342        constructed for it.
   343 
   344        The number of axes, which is set as the ``naxis`` member, may
   345        differ for different coordinate representations of the same
   346        image.
   347 
   348     3. When the header includes duplicate keywords, in most cases the
   349        last encountered is used.
   350 
   351     4. `~astropy.wcs.Wcsprm.set` is called immediately after
   352        construction, so any invalid keywords or transformations will
   353        be raised by the constructor, not when subsequently calling a
   354        transformation method.
   355 
   356     """
   357 
   358     def __init__(self, header=None, fobj=None, key=' ', minerr=0.0,
   359                  relax=True, naxis=None, keysel=None, colsel=None,
   360                  fix=True, translate_units='', _do_set=True):
   361 ... eliding lines 361-509 ...
   510 
   511     def __copy__(self):
   512 ... eliding lines 512-518 ...
   519 
   520     def __deepcopy__(self, memo):
   521 ... eliding lines 521-533 ...
   534 
   535     def copy(self):
   536 ... eliding lines 536-546 ...
   547 
   548     def deepcopy(self):
   549 ... eliding lines 549-555 ...
   556 
   557     def sub(self, axes=None):
   558         copy = self.deepcopy()
   559         copy.wcs = self.wcs.sub(axes)
   560         copy.naxis = copy.wcs.naxis
   561         return copy
   562     if _wcs is not None:
   563         sub.__doc__ = _wcs.Wcsprm.sub.__doc__
   564 
   565     def _fix_scamp(self):
   566 ... eliding lines 566-606 ...
   607 
   608     def fix(self, translate_units='', naxis=None):
   609 ... eliding lines 609-654 ...
   655 
   656     def calc_footprint(self, header=None, undistort=True, axes=None, center=True):
   657 ... eliding lines 657-723 ...
   724 
   725     def _read_det2im_kw(self, header, fobj, err=0.0):
   726 ... eliding lines 726-789 ...
   790 
   791     def _read_d2im_old_format(self, header, fobj, axiscorr):
   792 ... eliding lines 792-824 ...
   825 
   826     def _write_det2im(self, hdulist):
   827 ... eliding lines 827-870 ...
   839 ... eliding lines 839-868 ...
   871 
   872     def _read_distortion_kw(self, header, fobj, dist='CPDIS', err=0.0):
   873 ... eliding lines 873-944 ...
   945 
   946     def _write_distortion_kw(self, hdulist, dist='CPDIS'):
   947 ... eliding lines 947-990 ...
   962 ... eliding lines 962-987 ...
   991 
   992     def _remove_sip_kw(self, header):
   993 ... eliding lines 993-1000 ...
  1001 
  1002     def _read_sip_kw(self, header, wcskey=""):
  1003 ... eliding lines 1003-1119 ...
  1120 
  1121     def _write_sip_kw(self):
  1122 ... eliding lines 1122-1147 ...
  1132 ... eliding l<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's search for the specific methods mentioned in the PR description:
```

### ACTION
```
grep -n "wcs_pix2world" /testbed/astropy/wcs/wcs.py
```

### OBSERVATION
```
723:            return self.wcs_pix2world(corners, 1)
1349:    def wcs_pix2world(self, *args, **kwargs):
1355:    wcs_pix2world.__doc__ = """
1459:        # the `wcs_pix2world` member, while the combined ("total")
1468:        # | `W`           | `wcs_pix2world()`            |
```

---

## STEP 4

### RESPONSE
```
Let's look at the `wcs_pix2world` method:
```

### ACTION
```
str_replace_editor view /testbed/astropy/wcs/wcs.py  --view_range 1349 1355
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/wcs/wcs.py:
  1349	    def wcs_pix2world(self, *args, **kwargs):
  1350	        if self.wcs is None:
  1351	            raise ValueError("No basic WCS settings were created.")
  1352	        return self._array_converter(
  1353	            lambda xy, o: self.wcs.p2s(xy, o)['world'],
  1354	            'output', *args, **kwargs)
  1355	    wcs_pix2world.__doc__ = """
```

---

## STEP 5

### RESPONSE
```
Now let's look at the `_array_converter` method which is called by `wcs_pix2world`:
```

### ACTION
```
grep -n "_array_converter" /testbed/astropy/wcs/wcs.py
```

### OBSERVATION
```
1208:    def _array_converter(self, func, sky, *args, ra_dec_order=False):
1279:        return self._array_converter(
1352:        return self._array_converter(
1821:        return self._array_converter(
2159:        return self._array_converter(
2220:        return self._array_converter(self._pix2foc, None, *args)
2250:        return self._array_converter(self._p4_pix2foc, None, *args)
2279:        return self._array_converter(self._det2im, None, *args)
2315:        return self._array_converter(self.sip.pix2foc, None, *args)
2356:        return self._array_converter(self.sip.foc2pix, None, *args)
```

---

## STEP 6

### RESPONSE
```
Let's examine the `_array_converter` method:
```

### ACTION
```
str_replace_editor view /testbed/astropy/wcs/wcs.py  --view_range 1208 1270
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/wcs/wcs.py:
  1208	    def _array_converter(self, func, sky, *args, ra_dec_order=False):
  1209	        """
  1210	        A helper function to support reading either a pair of arrays
  1211	        or a single Nx2 array.
  1212	        """
  1213	
  1214	        def _return_list_of_arrays(axes, origin):
  1215	            try:
  1216	                axes = np.broadcast_arrays(*axes)
  1217	            except ValueError:
  1218	                raise ValueError(
  1219	                    "Coordinate arrays are not broadcastable to each other")
  1220	
  1221	            xy = np.hstack([x.reshape((x.size, 1)) for x in axes])
  1222	
  1223	            if ra_dec_order and sky == 'input':
  1224	                xy = self._denormalize_sky(xy)
  1225	            output = func(xy, origin)
  1226	            if ra_dec_order and sky == 'output':
  1227	                output = self._normalize_sky(output)
  1228	                return (output[:, 0].reshape(axes[0].shape),
  1229	                        output[:, 1].reshape(axes[0].shape))
  1230	            return [output[:, i].reshape(axes[0].shape)
  1231	                    for i in range(output.shape[1])]
  1232	
  1233	        def _return_single_array(xy, origin):
  1234	            if xy.shape[-1] != self.naxis:
  1235	                raise ValueError(
  1236	                    "When providing two arguments, the array must be "
  1237	                    "of shape (N, {0})".format(self.naxis))
  1238	            if ra_dec_order and sky == 'input':
  1239	                xy = self._denormalize_sky(xy)
  1240	            result = func(xy, origin)
  1241	            if ra_dec_order and sky == 'output':
  1242	                result = self._normalize_sky(result)
  1243	            return result
  1244	
  1245	        if len(args) == 2:
  1246	            try:
  1247	                xy, origin = args
  1248	                xy = np.asarray(xy)
  1249	                origin = int(origin)
  1250	            except Exception:
  1251	                raise TypeError(
  1252	                    "When providing two arguments, they must be "
  1253	                    "(coords[N][{0}], origin)".format(self.naxis))
  1254	            if self.naxis == 1 and len(xy.shape) == 1:
  1255	                return _return_list_of_arrays([xy], origin)
  1256	            return _return_single_array(xy, origin)
  1257	
  1258	        elif len(args) == self.naxis + 1:
  1259	            axes = args[:-1]
  1260	            origin = args[-1]
  1261	            try:
  1262	                axes = [np.asarray(x) for x in axes]
  1263	                origin = int(origin)
  1264	            except Exception:
  1265	                raise TypeError(
  1266	                    "When providing more than two arguments, they must be " +
  1267	                    "a 1-D array for each axis, followed by an origin.")
  1268	
  1269	            return _return_list_of_arrays(axes, origin)
  1270
```

---

## STEP 7

### RESPONSE
```
Let's continue looking at the rest of the method:
```

### ACTION
```
str_replace_editor view /testbed/astropy/wcs/wcs.py  --view_range 1270 1280
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/astropy/wcs/wcs.py:
  1270	
  1271	        raise TypeError(
  1272	            "WCS projection has {0} dimensions, so expected 2 (an Nx{0} array "
  1273	            "and the origin argument) or {1} arguments (the position in each "
  1274	            "dimension, and the origin argument). Instead, {2} arguments were "
  1275	            "given.".format(
  1276	                self.naxis, self.naxis + 1, len(args)))
  1277	
  1278	    def all_pix2world(self, *args, **kwargs):
  1279	        return self._array_converter(
  1280	            self._all_pix2world, 'output', *args, **kwargs)
```

---

## STEP 8

### RESPONSE
```
Now let's look at the specific error in the PR description. The error occurs in the `_return_list_of_arrays` function when trying to handle empty arrays. Let's create a script to reproduce the error:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'from astropy.wcs import WCS
import os

# Check if the 2MASS_h.fits file exists in the testbed directory
if not os.path.exists('"'"'2MASS_h.fits'"'"'):
    # If not, create a simple WCS object
    wcs = WCS(naxis=2)
    wcs.wcs.crpix = [1, 1]
    wcs.wcs.cdelt = [1, 1]
    wcs.wcs.crval = [0, 0]
    wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]
else:
    # If it exists, use it as in the PR description
    wcs = WCS('"'"'2MASS_h.fits'"'"')

# Try to transform empty arrays
try:
    result = wcs.wcs_pix2world([], [], 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 9

### RESPONSE
```
Let's run the script to confirm the error:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
/testbed/astropy/config/configuration.py:536: ConfigurationMissingWarning: Configuration defaults will be used due to OSError:Could not find unix home directory to search for astropy config dir on None
  warn(ConfigurationMissingWarning(msg))
Error: InconsistentAxisTypesError: ERROR 4 in wcsp2s() at line 2647 of file cextern/wcslib/C/wcs.c:
ncoord and/or nelem inconsistent with the wcsprm.
```

---

## STEP 10

### RESPONSE
```
Great, we've reproduced the error. Now let's analyze the issue:

1. The error occurs when passing empty arrays to `wcs_pix2world`.
2. The error is an `InconsistentAxisTypesError` from the underlying C library.
3. The issue is in the `_array_converter` method, specifically in the `_return_list_of_arrays` function.

Let's modify the code to handle empty arrays properly. The issue is that when empty arrays are passed, the code tries to process them normally, but the underlying C library can't handle empty arrays. We need to detect empty arrays and return empty arrays of the appropriate shape.

Here's the fix:
```

### ACTION
```
str_replace_editor str_replace /testbed/astropy/wcs/wcs.py   --old_str '    def _array_converter(self, func, sky, *args, ra_dec_order=False):
        """
        A helper function to support reading either a pair of arrays
        or a single Nx2 array.
        """

        def _return_list_of_arrays(axes, origin):
            try:
                axes = np.broadcast_arrays(*axes)
            except ValueError:
                raise ValueError(
                    "Coordinate arrays are not broadcastable to each other")

            xy = np.hstack([x.reshape((x.size, 1)) for x in axes])

            if ra_dec_order and sky == '"'"'input'"'"':
                xy = self._denormalize_sky(xy)
            output = func(xy, origin)
            if ra_dec_order and sky == '"'"'output'"'"':
                output = self._normalize_sky(output)
                return (output[:, 0].reshape(axes[0].shape),
                        output[:, 1].reshape(axes[0].shape))
            return [output[:, i].reshape(axes[0].shape)
                    for i in range(output.shape[1])]' --new_str '    def _array_converter(self, func, sky, *args, ra_dec_order=False):
        """
        A helper function to support reading either a pair of arrays
        or a single Nx2 array.
        """

        def _return_list_of_arrays(axes, origin):
            try:
                axes = np.broadcast_arrays(*axes)
            except ValueError:
                raise ValueError(
                    "Coordinate arrays are not broadcastable to each other")
                    
            # Handle empty arrays
            if any(x.size == 0 for x in axes):
                if ra_dec_order and sky == '"'"'output'"'"':
                    return (np.array([]), np.array([]))
                return [np.array([]) for _ in range(self.naxis)]

            xy = np.hstack([x.reshape((x.size, 1)) for x in axes])

            if ra_dec_order and sky == '"'"'input'"'"':
                xy = self._denormalize_sky(xy)
            output = func(xy, origin)
            if ra_dec_order and sky == '"'"'output'"'"':
                output = self._normalize_sky(output)
                return (output[:, 0].reshape(axes[0].shape),
                        output[:, 1].reshape(axes[0].shape))
            return [output[:, i].reshape(axes[0].shape)
                    for i in range(output.shape[1])]'
```

### OBSERVATION
```
The file /testbed/astropy/wcs/wcs.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/astropy/wcs/wcs.py:
  1203	            out = np.empty((sky.shape[0], 2))
  1204	            out[:, 0] = sky[:, self.wcs.lng]
  1205	            out[:, 1] = sky[:, self.wcs.lat]
  1206	            return out
  1207	
  1208	    def _array_converter(self, func, sky, *args, ra_dec_order=False):
  1209	        """
  1210	        A helper function to support reading either a pair of arrays
  1211	        or a single Nx2 array.
  1212	        """
  1213	
  1214	        def _return_list_of_arrays(axes, origin):
  1215	            try:
  1216	                axes = np.broadcast_arrays(*axes)
  1217	            except ValueError:
  1218	                raise ValueError(
  1219	                    "Coordinate arrays are not broadcastable to each other")
  1220	                    
  1221	            # Handle empty arrays
  1222	            if any(x.size == 0 for x in axes):
  1223	                if ra_dec_order and sky == 'output':
  1224	                    return (np.array([]), np.array([]))
  1225	                return [np.array([]) for _ in range(self.naxis)]
  1226	
  1227	            xy = np.hstack([x.reshape((x.size, 1)) for x in axes])
  1228	
  1229	            if ra_dec_order and sky == 'input':
  1230	                xy = self._denormalize_sky(xy)
  1231	            output = func(xy, origin)
  1232	            if ra_dec_order and sky == 'output':
  1233	                output = self._normalize_sky(output)
  1234	                return (output[:, 0].reshape(axes[0].shape),
  1235	                        output[:, 1].reshape(axes[0].shape))
  1236	            return [output[:, i].reshape(axes[0].shape)
  1237	                    for i in range(output.shape[1])]
  1238	
  1239	        def _return_single_array(xy, origin):
  1240	            if xy.shape[-1] != self.naxis:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 11

### RESPONSE
```
Now we also need to handle the case where a single empty array is passed:
```

### ACTION
```
str_replace_editor str_replace /testbed/astropy/wcs/wcs.py   --old_str '        def _return_single_array(xy, origin):
            if xy.shape[-1] != self.naxis:
                raise ValueError(
                    "When providing two arguments, the array must be "
                    "of shape (N, {0})".format(self.naxis))
            if ra_dec_order and sky == '"'"'input'"'"':
                xy = self._denormalize_sky(xy)
            result = func(xy, origin)
            if ra_dec_order and sky == '"'"'output'"'"':
                result = self._normalize_sky(result)
            return result' --new_str '        def _return_single_array(xy, origin):
            if xy.shape[-1] != self.naxis:
                raise ValueError(
                    "When providing two arguments, the array must be "
                    "of shape (N, {0})".format(self.naxis))
                    
            # Handle empty arrays
            if xy.size == 0:
                return np.zeros((0, self.naxis))
                
            if ra_dec_order and sky == '"'"'input'"'"':
                xy = self._denormalize_sky(xy)
            result = func(xy, origin)
            if ra_dec_order and sky == '"'"'output'"'"':
                result = self._normalize_sky(result)
            return result'
```

### OBSERVATION
```
The file /testbed/astropy/wcs/wcs.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/astropy/wcs/wcs.py:
  1234	                return (output[:, 0].reshape(axes[0].shape),
  1235	                        output[:, 1].reshape(axes[0].shape))
  1236	            return [output[:, i].reshape(axes[0].shape)
  1237	                    for i in range(output.shape[1])]
  1238	
  1239	        def _return_single_array(xy, origin):
  1240	            if xy.shape[-1] != self.naxis:
  1241	                raise ValueError(
  1242	                    "When providing two arguments, the array must be "
  1243	                    "of shape (N, {0})".format(self.naxis))
  1244	                    
  1245	            # Handle empty arrays
  1246	            if xy.size == 0:
  1247	                return np.zeros((0, self.naxis))
  1248	                
  1249	            if ra_dec_order and sky == 'input':
  1250	                xy = self._denormalize_sky(xy)
  1251	            result = func(xy, origin)
  1252	            if ra_dec_order and sky == 'output':
  1253	                result = self._normalize_sky(result)
  1254	            return result
  1255	
  1256	        if len(args) == 2:
  1257	            try:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 12

### RESPONSE
```
Now let's run our script again to see if the error is fixed:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
/testbed/astropy/config/configuration.py:536: ConfigurationMissingWarning: Configuration defaults will be used due to OSError:Could not find unix home directory to search for astropy config dir on None
  warn(ConfigurationMissingWarning(msg))
Success! Result: [array([], dtype=float64), array([], dtype=float64)]
```

---

## STEP 13

### RESPONSE
```
Great! The error is fixed. Now let's create a more comprehensive test script to check different edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text 'from astropy.wcs import WCS
import numpy as np

# Create a simple WCS object
wcs = WCS(naxis=2)
wcs.wcs.crpix = [1, 1]
wcs.wcs.cdelt = [1, 1]
wcs.wcs.crval = [0, 0]
wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]

print("Testing empty lists/arrays with wcs_pix2world:")

# Test case 1: Empty Python lists
print("\nTest case 1: Empty Python lists")
try:
    result = wcs.wcs_pix2world([], [], 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 2: Empty NumPy arrays
print("\nTest case 2: Empty NumPy arrays")
try:
    result = wcs.wcs_pix2world(np.array([]), np.array([]), 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 3: Empty 2D array
print("\nTest case 3: Empty 2D array")
try:
    empty_2d = np.zeros((0, 2))
    result = wcs.wcs_pix2world(empty_2d, 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 4: Mix of empty and non-empty arrays (should fail with a meaningful error)
print("\nTest case 4: Mix of empty and non-empty arrays")
try:
    result = wcs.wcs_pix2world([], [1, 2], 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 5: Test with all_pix2world (which also uses _array_converter)
print("\nTest case 5: Test with all_pix2world")
try:
    result = wcs.all_pix2world([], [], 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 6: Test with other methods that use _array_converter
print("\nTest case 6: Test with pix2foc")
try:
    result = wcs.pix2foc([], [], 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 14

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
/testbed/astropy/config/configuration.py:536: ConfigurationMissingWarning: Configuration defaults will be used due to OSError:Could not find unix home directory to search for astropy config dir on None
  warn(ConfigurationMissingWarning(msg))
Testing empty lists/arrays with wcs_pix2world:

Test case 1: Empty Python lists
Success! Result: [array([], dtype=float64), array([], dtype=float64)]

Test case 2: Empty NumPy arrays
Success! Result: [array([], dtype=float64), array([], dtype=float64)]

Test case 3: Empty 2D array
Success! Result: []

Test case 4: Mix of empty and non-empty arrays
Error: ValueError: Coordinate arrays are not broadcastable to each other

Test case 5: Test with all_pix2world
Success! Result: [array([], dtype=float64), array([], dtype=float64)]

Test case 6: Test with pix2foc
Success! Result: [array([], dtype=float64), array([], dtype=float64)]
```

---

## STEP 15

### RESPONSE
```
Great! Our fix is working for all the test cases:

1. Empty Python lists work correctly
2. Empty NumPy arrays work correctly
3. Empty 2D arrays work correctly
4. Mix of empty and non-empty arrays gives a meaningful error (which is expected)
5. The fix also works with other methods like `all_pix2world` that use the same `_array_converter` function
6. The fix also works with other methods like `pix2foc` that use the same `_array_converter` function

Let's summarize the changes we made:

1. In the `_return_list_of_arrays` function, we added a check for empty arrays and return empty arrays of the appropriate shape.
2. In the `_return_single_array` function, we added a check for empty arrays and return an empty 2D array with the correct number of columns.

These changes ensure that when empty arrays are passed to WCS transformation methods, they return empty arrays instead of raising an error.

Let's submit our solution:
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
diff --git a/astropy/wcs/wcs.py b/astropy/wcs/wcs.py
index d3a06f2b31..d7992b93de 100644
--- a/astropy/wcs/wcs.py
+++ b/astropy/wcs/wcs.py
@@ -1217,6 +1217,12 @@ reduce these to 2 dimensions using the naxis kwarg.
             except ValueError:
                 raise ValueError(
                     "Coordinate arrays are not broadcastable to each other")
+                    
+            # Handle empty arrays
+            if any(x.size == 0 for x in axes):
+                if ra_dec_order and sky == 'output':
+                    return (np.array([]), np.array([]))
+                return [np.array([]) for _ in range(self.naxis)]
 
             xy = np.hstack([x.reshape((x.size, 1)) for x in axes])
 
@@ -1235,6 +1241,11 @@ reduce these to 2 dimensions using the naxis kwarg.
                 raise ValueError(
                     "When providing two arguments, the array must be "
                     "of shape (N, {0})".format(self.naxis))
+                    
+            # Handle empty arrays
+            if xy.size == 0:
+                return np.zeros((0, self.naxis))
+                
             if ra_dec_order and sky == 'input':
                 xy = self._denormalize_sky(xy)
             result = func(xy, origin)
diff --git a/reproduce_error.py b/reproduce_error.py
new file mode 100644
index 0000000000..541dafa647
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,21 @@
+from astropy.wcs import WCS
+import os
+
+# Check if the 2MASS_h.fits file exists in the testbed directory
+if not os.path.exists('2MASS_h.fits'):
+    # If not, create a simple WCS object
+    wcs = WCS(naxis=2)
+    wcs.wcs.crpix = [1, 1]
+    wcs.wcs.cdelt = [1, 1]
+    wcs.wcs.crval = [0, 0]
+    wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]
+else:
+    # If it exists, use it as in the PR description
+    wcs = WCS('2MASS_h.fits')
+
+# Try to transform empty arrays
+try:
+    result = wcs.wcs_pix2world([], [], 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
\ No newline at end of file
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 0000000000..8e6cb1c727
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,60 @@
+from astropy.wcs import WCS
+import numpy as np
+
+# Create a simple WCS object
+wcs = WCS(naxis=2)
+wcs.wcs.crpix = [1, 1]
+wcs.wcs.cdelt = [1, 1]
+wcs.wcs.crval = [0, 0]
+wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]
+
+print("Testing empty lists/arrays with wcs_pix2world:")
+
+# Test case 1: Empty Python lists
+print("\nTest case 1: Empty Python lists")
+try:
+    result = wcs.wcs_pix2world([], [], 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 2: Empty NumPy arrays
+print("\nTest case 2: Empty NumPy arrays")
+try:
+    result = wcs.wcs_pix2world(np.array([]), np.array([]), 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 3: Empty 2D array
+print("\nTest case 3: Empty 2D array")
+try:
+    empty_2d = np.zeros((0, 2))
+    result = wcs.wcs_pix2world(empty_2d, 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 4: Mix of empty and non-empty arrays (should fail with a meaningful error)
+print("\nTest case 4: Mix of empty and non-empty arrays")
+try:
+    result = wcs.wcs_pix2world([], [1, 2], 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 5: Test with all_pix2world (which also uses _array_converter)
+print("\nTest case 5: Test with all_pix2world")
+try:
+    result = wcs.all_pix2world([], [], 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 6: Test with other methods that use _array_converter
+print("\nTest case 6: Test with pix2foc")
+try:
+    result = wcs.pix2foc([], [], 0)
+    print("Success! Result:", result)
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
\ No newline at end of file

</diff>
```

---

## STEP 16

### RESPONSE
```
Let's remove our test scripts and submit again:
```

### ACTION
```
rm /testbed/reproduce_error.py /testbed/test_edge_cases.py
```

---

## STEP 17

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/astropy/wcs/wcs.py b/astropy/wcs/wcs.py
index d3a06f2b31..d7992b93de 100644
--- a/astropy/wcs/wcs.py
+++ b/astropy/wcs/wcs.py
@@ -1217,6 +1217,12 @@ reduce these to 2 dimensions using the naxis kwarg.
             except ValueError:
                 raise ValueError(
                     "Coordinate arrays are not broadcastable to each other")
+                    
+            # Handle empty arrays
+            if any(x.size == 0 for x in axes):
+                if ra_dec_order and sky == 'output':
+                    return (np.array([]), np.array([]))
+                return [np.array([]) for _ in range(self.naxis)]
 
             xy = np.hstack([x.reshape((x.size, 1)) for x in axes])
 
@@ -1235,6 +1241,11 @@ reduce these to 2 dimensions using the naxis kwarg.
                 raise ValueError(
                     "When providing two arguments, the array must be "
                     "of shape (N, {0})".format(self.naxis))
+                    
+            # Handle empty arrays
+            if xy.size == 0:
+                return np.zeros((0, self.naxis))
+                
             if ra_dec_order and sky == 'input':
                 xy = self._denormalize_sky(xy)
             result = func(xy, origin)

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/astropy/wcs/wcs.py b/astropy/wcs/wcs.py
--- a/astropy/wcs/wcs.py
+++ b/astropy/wcs/wcs.py
@@ -1212,6 +1212,9 @@ def _array_converter(self, func, sky, *args, ra_dec_order=False):
         """
 
         def _return_list_of_arrays(axes, origin):
+            if any([x.size == 0 for x in axes]):
+                return axes
+
             try:
                 axes = np.broadcast_arrays(*axes)
             except ValueError:
@@ -1235,6 +1238,8 @@ def _return_single_array(xy, origin):
                 raise ValueError(
                     "When providing two arguments, the array must be "
                     "of shape (N, {0})".format(self.naxis))
+            if 0 in xy.shape:
+                return xy
             if ra_dec_order and sky == 'input':
                 xy = self._denormalize_sky(xy)
             result = func(xy, origin)

```

