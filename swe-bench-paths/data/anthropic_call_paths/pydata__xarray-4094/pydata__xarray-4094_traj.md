# TRAJECTORY ANALYSIS

## Instance ID: pydata__xarray-4094

## Problem Statement
```
to_unstacked_dataset broken for single-dim variables
<!-- A short summary of the issue, if appropriate -->


#### MCVE Code Sample

```python
arr = xr.DataArray(
     np.arange(3),
     coords=[("x", [0, 1, 2])],
 )
data = xr.Dataset({"a": arr, "b": arr})
stacked = data.to_stacked_array('y', sample_dims=['x'])
unstacked = stacked.to_unstacked_dataset('y')
# MergeError: conflicting values for variable 'y' on objects to be combined. You can skip this check by specifying compat='override'.
```

#### Expected Output
A working roundtrip.

#### Problem Description
I need to stack a bunch of variables and later unstack them again, however this doesn't work if the variables only have a single dimension.

#### Versions

<details><summary>Output of <tt>xr.show_versions()</tt></summary>

INSTALLED VERSIONS
------------------
commit: None
python: 3.7.3 (default, Mar 27 2019, 22:11:17) 
[GCC 7.3.0]
python-bits: 64
OS: Linux
OS-release: 4.15.0-96-generic
machine: x86_64
processor: x86_64
byteorder: little
LC_ALL: None
LANG: en_GB.UTF-8
LOCALE: en_GB.UTF-8
libhdf5: 1.10.4
libnetcdf: 4.6.2

xarray: 0.15.1
pandas: 1.0.3
numpy: 1.17.3
scipy: 1.3.1
netCDF4: 1.4.2
pydap: None
h5netcdf: None
h5py: 2.10.0
Nio: None
zarr: None
cftime: 1.0.4.2
nc_time_axis: None
PseudoNetCDF: None
rasterio: None
cfgrib: None
iris: None
bottleneck: None
dask: 2.10.1
distributed: 2.10.0
matplotlib: 3.1.1
cartopy: None
seaborn: 0.10.0
numbagg: None
setuptools: 41.0.0
pip: 19.0.3
conda: 4.8.3
pytest: 5.3.5
IPython: 7.9.0
sphinx: None


</details>


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | sort
```

### OBSERVATION
```
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/__init__.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/__main__.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_cli.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_config.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_entrypoints.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_file_finders/__init__.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_file_finders/git.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_file_finders/hg.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_file_finders/pathtools.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_get_version_impl.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_integration/__init__.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_integration/dump_version.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_integration/pyproject_reading.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_integration/setuptools.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_integration/toml.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_log.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_modify_version.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_overrides.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_run_cmd.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_types.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/_version_cls.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/discover.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/fallbacks.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/git.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/hg.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/hg_git.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/integration.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/scm_workdir.py
/testbed/.eggs/setuptools_scm-8.1.0-py3.10.egg/setuptools_scm/version.py
/testbed/asv_bench/benchmarks/__init__.py
/testbed/asv_bench/benchmarks/combine.py
/testbed/asv_bench/benchmarks/dataarray_missing.py
/testbed/asv_bench/benchmarks/dataset_io.py
/testbed/asv_bench/benchmarks/indexing.py
/testbed/asv_bench/benchmarks/interp.py
/testbed/asv_bench/benchmarks/reindexing.py
/testbed/asv_bench/benchmarks/rolling.py
/testbed/asv_bench/benchmarks/unstacking.py
/testbed/ci/min_deps_check.py
/testbed/conftest.py
/testbed/doc/conf.py
/testbed/doc/examples/_code/accessor_example.py
/testbed/doc/gallery/plot_cartopy_facetgrid.py
/testbed/doc/gallery/plot_colorbar_center.py
/testbed/doc/gallery/plot_control_colorbar.py
/testbed/doc/gallery/plot_lines_from_2d.py
/testbed/doc/gallery/plot_rasterio.py
/testbed/doc/gallery/plot_rasterio_rgb.py
/testbed/properties/conftest.py
/testbed/setup.py
/testbed/xarray/__init__.py
/testbed/xarray/backends/__init__.py
/testbed/xarray/backends/api.py
/testbed/xarray/backends/cfgrib_.py
/testbed/xarray/backends/common.py
/testbed/xarray/backends/file_manager.py
/testbed/xarray/backends/h5netcdf_.py
/testbed/xarray/backends/locks.py
/testbed/xarray/backends/lru_cache.py
/testbed/xarray/backends/memory.py
/testbed/xarray/backends/netCDF4_.py
/testbed/xarray/backends/netcdf3.py
/testbed/xarray/backends/pseudonetcdf_.py
/testbed/xarray/backends/pydap_.py
/testbed/xarray/backends/pynio_.py
/testbed/xarray/backends/rasterio_.py
/testbed/xarray/backends/scipy_.py
/testbed/xarray/backends/zarr.py
/testbed/xarray/coding/__init__.py
/testbed/xarray/coding/cftime_offsets.py
/testbed/xarray/coding/cftimeindex.py
/testbed/xarray/coding/frequencies.py
/testbed/xarray/coding/strings.py
/testbed/xarray/coding/times.py
/testbed/xarray/coding/variables.py
/testbed/xarray/conventions.py
/testbed/xarray/convert.py
/testbed/xarray/core/__init__.py
/testbed/xarray/core/accessor_dt.py
/testbed/xarray/core/accessor_str.py
/testbed/xarray/core/alignment.py
/testbed/xarray/core/arithmetic.py
/testbed/xarray/core/combine.py
/testbed/xarray/core/common.py
/testbed/xarray/core/computation.py
/testbed/xarray/core/concat.py
/testbed/xarray/core/coordinates.py
/testbed/xarray/core/dask_array_compat.py
/testbed/xarray/core/dask_array_ops.py
/testbed/xarray/core/dataarray.py
/testbed/xarray/core/dataset.py
/testbed/xarray/core/dtypes.py
/testbed/xarray/core/duck_array_ops.py
/testbed/xarray/core/extensions.py
/testbed/xarray/core/formatting.py
/testbed/xarray/core/formatting_html.py
/testbed/xarray/core/groupby.py
/testbed/xarray/core/indexes.py
/testbed/xarray/core/indexing.py
/testbed/xarray/core/merge.py
/testbed/xarray/core/missing.py
/testbed/xarray/core/nanops.py
/testbed/xarray/core/npcompat.py
/testbed/xarray/core/nputils.py
/testbed/xarray/core/ops.py
/testbed/xarray/core/options.py
/testbed/xarray/core/parallel.py
/testbed/xarray/core/pdcompat.py
/testbed/xarray/core/pycompat.py
/testbed/xarray/core/resample.py
/testbed/xarray/core/resample_cftime.py
/testbed/xarray/core/rolling.py
/testbed/xarray/core/rolling_exp.py
/testbed/xarray/core/utils.py
/testbed/xarray/core/variable.py
/testbed/xarray/core/weighted.py
/testbed/xarray/plot/__init__.py
/testbed/xarray/plot/dataset_plot.py
/testbed/xarray/plot/facetgrid.py
/testbed/xarray/plot/plot.py
/testbed/xarray/plot/utils.py
/testbed/xarray/testing.py
/testbed/xarray/tests/__init__.py
/testbed/xarray/tutorial.py
/testbed/xarray/ufuncs.py
/testbed/xarray/util/__init__.py
/testbed/xarray/util/print_versions.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to focus on the issue with `to_unstacked_dataset` when working with single-dimension variables. Let's look for files related to stacking and unstacking operations.
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "to_stacked_array\|to_unstacked_dataset" | sort
```

### OBSERVATION
```
/testbed/xarray/core/dataarray.py
/testbed/xarray/core/dataset.py
/testbed/xarray/tests/test_dataarray.py
/testbed/xarray/tests/test_dataset.py
/testbed/xarray/tests/test_units.py
```

---

## STEP 3

### RESPONSE
```
Let's examine the implementation of `to_unstacked_dataset` in the dataarray.py file:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataarray.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import datetime
     2 import functools
     3 from numbers import Number
     4 from typing import (
     5     TYPE_CHECKING,
     6     Any,
     7     Callable,
     8     Dict,
     9     Hashable,
    10     Iterable,
    11     List,
    12     Mapping,
    13     Optional,
    14     Sequence,
    15     Tuple,
    16     TypeVar,
    17     Union,
    18     cast,
    19 )
    20 
    21 import numpy as np
    22 import pandas as pd
    23 
    24 from ..plot.plot import _PlotMethods
    25 from . import (
    26     computation,
    27     dtypes,
    28     groupby,
    29     indexing,
    30     ops,
    31     pdcompat,
    32     resample,
    33     rolling,
    34     utils,
    35     weighted,
    36 )
    37 from .accessor_dt import CombinedDatetimelikeAccessor
    38 from .accessor_str import StringAccessor
    39 from .alignment import (
    40     _broadcast_helper,
    41     _get_broadcast_dims_map_common_coords,
    42     align,
    43     reindex_like_indexers,
    44 )
    45 from .common import AbstractArray, DataWithCoords
    46 from .coordinates import (
    47     DataArrayCoordinates,
    48     LevelCoordinatesSource,
    49     assert_coordinate_consistent,
    50     remap_label_indexers,
    51 )
    52 from .dataset import Dataset, split_indexes
    53 from .formatting import format_item
    54 from .indexes import Indexes, default_indexes, propagate_indexes
    55 from .indexing import is_fancy_indexer
    56 from .merge import PANDAS_TYPES, MergeError, _extract_indexes_from_coords
    57 from .options import OPTIONS
    58 from .utils import Default, ReprObject, _check_inplace, _default, either_dict_or_kwargs
    59 from .variable import (
    60     IndexVariable,
    61     Variable,
    62     as_compatible_data,
    63     as_variable,
    64     assert_unique_multiindex_level_names,
    65 )
    66 
    67 if TYPE_CHECKING:
    68     T_DSorDA = TypeVar("T_DSorDA", "DataArray", Dataset)
    69 
    70     try:
    71         from dask.delayed import Delayed
    72     except ImportError:
    73         Delayed = None
    74     try:
    75         from cdms2 import Variable as cdms2_Variable
    76     except ImportError:
    77         cdms2_Variable = None
    78     try:
    79         from iris.cube import Cube as iris_Cube
    80     except ImportError:
    81         iris_Cube = None
    82 
    83 
    84 def _infer_coords_and_dims(
    85     shape, coords, dims
    86 ) -> "Tuple[Dict[Any, Variable], Tuple[Hashable, ...]]":
    87 ... eliding lines 87-166 ...
   167 
   168 
   169 def _check_data_shape(data, coords, dims):
   170 ... eliding lines 170-184 ...
   185 
   186 
   187 class _LocIndexer:
   188     __slots__ = ("data_array",)
   189 
   190     def __init__(self, data_array: "DataArray"):
   191         self.data_array = data_array
   192 
   193     def __getitem__(self, key) -> "DataArray":
   194         if not utils.is_dict_like(key):
   195             # expand the indexer so we can handle Ellipsis
   196             labels = indexing.expanded_indexer(key, self.data_array.ndim)
   197             key = dict(zip(self.data_array.dims, labels))
   198         return self.data_array.sel(**key)
   199 
   200     def __setitem__(self, key, value) -> None:
   201 ... eliding lines 201-207 ...
   208 
   209 
   210 # Used as the key corresponding to a DataArray's variable when converting
   211 # arbitrary DataArray objects to datasets
   212 _THIS_ARRAY = ReprObject("<this-array>")
   213 
   214 
   215 class DataArray(AbstractArray, DataWithCoords):
   216     """N-dimensional array with labeled coordinates and dimensions.
   217 
   218     DataArray provides a wrapper around numpy ndarrays that uses labeled
   219     dimensions and coordinates to support metadata aware operations. The API is
   220     similar to that for the pandas Series or DataFrame, but DataArray objects
   221     can have any number of dimensions, and their contents have fixed data
   222     types.
   223 
   224     Additional features over raw numpy arrays:
   225 
   226     - Apply operations over dimensions by name: ``x.sum('time')``.
   227     - Select or assign values by integer location (like numpy): ``x[:10]``
   228       or by label (like pandas): ``x.loc['2014-01-01']`` or
   229       ``x.sel(time='2014-01-01')``.
   230     - Mathematical operations (e.g., ``x - y``) vectorize across multiple
   231       dimensions (known in numpy as "broadcasting") based on dimension names,
   232       regardless of their original order.
   233     - Keep track of arbitrary metadata in the form of a Python dictionary:
   234       ``x.attrs``
   235     - Convert to a pandas Series: ``x.to_series()``.
   236 
   237     Getting items from or doing mathematical operations with a DataArray
   238     always returns another DataArray.
   239     """
   240 
   241     _cache: Dict[str, Any]
   242     _coords: Dict[Any, Variable]
   243     _indexes: Optional[Dict[Hashable, pd.Index]]
   244     _name: Optional[Hashable]
   245     _variable: Variable
   246 
   247     __slots__ = (
   248         "_cache",
   249         "_coords",
   250         "_file_obj",
   251         "_indexes",
   252         "_name",
   253         "_variable",
   254         "__weakref__",
   255     )
   256 
   257     _groupby_cls = groupby.DataArrayGroupBy
   258     _rolling_cls = rolling.DataArrayRolling
   259     _coarsen_cls = rolling.DataArrayCoarsen
   260     _resample_cls = resample.DataArrayResample
   261     _weighted_cls = weighted.DataArrayWeighted
   262 
   263     dt = utils.UncachedAccessor(CombinedDatetimelikeAccessor)
   264 
   265     def __init__(
   266         self,
   267         data: Any = dtypes.NA,
   268         coords: Union[Sequence[Tuple], Mapping[Hashable, Any], None] = None,
   269         dims: Union[Hashable, Sequence[Hashable], None] = None,
   270         name: Hashable = None,
   271         attrs: Mapping = None,
   272         # internal parameters
   273         indexes: Dict[Hashable, pd.Index] = None,
   274         fastpath: bool = False,
   275     ):
   276 ... eliding lines 276-359 ...
   360 
   361     def _replace(
   362         self,
   363         variable: Variable = None,
   364         coords=None,
   365         name: Union[Hashable, None, Default] = _default,
   366         indexes=None,
   367     ) -> "DataArray":
   368 ... eliding lines 368-374 ...
   375 
   376     def _replace_maybe_drop_dims(
   377         self, variable: Variable, name: Union[Hashable, None, Default] = _default
   378     ) -> "DataArray":
   379 ... eliding lines 379-402 ...
   403 
   404     def _overwrite_indexes(self, indexes: Mapping[Hashable, Any]) -> "DataArray":
   405 ... eliding lines 405-419 ...
   420 
   421     def _to_temp_dataset(self) -> Dataset:
   422         return self._to_dataset_whole(name=_THIS_ARRAY, shallow_copy=False)
   423 
   424     def _from_temp_dataset(
   425         self, dataset: Dataset, name: Hashable = _default
   426     ) -> "DataArray":
   427         variable = dataset._variables.pop(_THIS_ARRAY)
   428         coords = dataset._variables
   429         indexes = dataset._indexes
   430         return self._replace(variable, coords, name, indexes=indexes)
   431 
   432     def _to_dataset_split(self, dim: Hashable) -> Dataset:
   433 ... eliding lines 433-447 ...
   448 
   449     def _to_dataset_whole(
   450         self, name: Hashable = None, shallow_copy: bool = True
   451     ) -> Dataset:
   452 ... eliding lines 452-475 ...
   476 
   477     def to_dataset(
   478         self,
   479         dim: Hashable = None,
   480         *,
   481         name: Hashable = None,
   482         promote_attrs: bool = False,
   483     ) -> Dataset:
   484 ... eliding lines 484-517 ...
   518 
   519     @property
   520     def name(self) -> Optional[Hashable]:
   521         """The name of this array.
   522         """
   523         return self._name
   524 
   525     @name.setter
   526     def name(self, value: Optional[Hashable]) -> None:
   527         self._name = value
   528 
   529     @property
   530     def variable(self) -> Variable:
   531         """Low level interface to the Variable object for this DataArray."""
   532         return self._variable
   533 
   534     @property
   535     def dtype(self) -> np.dtype:
   536         return self.variable.dtype
   537 
   538     @property
   539     def shape(self) -> Tuple[int, ...]:
   540         return self.variable.shape
   541 
   542     @property
   543     def size(self) -> int:
   544         return self.variable.size
   545 
   546     @property
   547     def nbytes(self) -> int:
   548         return self.variable.nbytes
   549 
   550     @property
   551     def ndim(self) -> int:
   552         return self.variable.ndim
   553 
   554     def __len__(self) -> int:
   555         return len(self.variable)
   556 
   557     @property
   558     def data(self) -> Any:
   559         """The array's data as a dask or numpy array
   560         """
   561         return self.variable.data
   562 
   563     @data.setter
   564     def data(self, value: Any) -> None:
   565         self.variable.data = value
   566 
   567     @property
   568     def values(self) -> np.ndarray:
   569         """The array's data as a numpy.ndarray"""
   570         return self.variable.values
   571 
   572     @values.setter
   573     def values(self, value: Any) -> None:
   574         self.variable.values = value
   575 
   576     @property
   577     def _in_memory(self) -> bool:
   578         return self.variable._in_memory
   579 
   580     def to_index(self) -> pd.Index:
   581         """Convert this variable to a pandas.Index. Only possible for 1D
   582         arrays.
   583         """
   584         return self.variable.to_index()
   585 
   586     @property
   587     def dims(self) -> Tuple[Hashable, ...]:
   588 ... eliding lines 588-594 ...
   595 
   596     @dims.setter
   597     def dims(self, value):
   598         raise AttributeError(
   599             "you cannot assign dims on a DataArray. Use "
   600             ".rename() or .swap_dims() instead."
   601         )
   602 
   603     def _item_key_to_dict(self, key: Any) -> Mapping[Hashable, Any]:
   604         if utils.is_dict_like(key):
   605             return key
   606         else:
   607             key = indexing.expanded_indexer(key, self.ndim)
   608             return dict(zip(self.dims, key))
   609 
   610     @property
   611     def _level_coords(self) -> Dict[Hashable, Hashable]:
   612 ... eliding lines 612-623 ...
   624 
   625     def _getitem_coord(self, key):
   626 ... eliding lines 626-636 ...
   637 
   638     def __getitem__(self, key: Any) -> "DataArray":
   639         if isinstance(key, str):
   640             return self._getitem_coord(key)
   641         else:
   642             # xarray-style array indexing
   643             return self.isel(indexers=self._item_key_to_dict(key))
   644 
   645     def __setitem__(self, key: Any, value: Any) -> None:
   646 ... eliding lines 646-660 ...
   661 
   662     def __delitem__(self, key: Any) -> None:
   663         del self.coords[key]
   664 
   665     @property
   666     def _attr_sources(self) -> List[Mapping[Hashable, Any]]:
   667         """List of places to look-up items for attribute-style access
   668         """
   669         return self._item_sources + [self.attrs]
   670 
   671     @property
   672     def _item_sources(self) -> List[Mapping[Hashable, Any]]:
   673 ... eliding lines 673-679 ...
   680 
   681     def __contains__(self, key: Any) -> bool:
   682         return key in self.data
   683 
   684     @property
   685     def loc(self) -> _LocIndexer:
   686         """Attribute for location based indexing like pandas.
   687         """
   688         return _LocIndexer(self)
   689 
   690     @property
   691     def attrs(self) -> Dict[Hashable, Any]:
   692         """Dictionary storing arbitrary metadata with this array."""
   693         return self.variable.attrs
   694 
   695     @attrs.setter
   696     def attrs(self, value: Mapping[Hashable, Any]) -> None:
   697         # Disable type checking to work around mypy bug - see mypy#4167
   698         self.variable.attrs = value  # type: ignore
   699 
   700     @property
   701     def encoding(self) -> Dict[Hashable, Any]:
   702         """Dictionary of format-specific settings for how this array should be
   703         serialized."""
   704         return self.variable.encoding
   705 
   706     @encoding.setter
   707     def encoding(self, value: Mapping[Hashable, Any]) -> None:
   708         self.variable.encoding = value
   709 
   710     @property
   711     def indexes(self) -> Indexes:
   712         """Mapping of pandas.Index objects used for label based indexing
   713         """
   714         if self._indexes is None:
   715             self._indexes = default_indexes(self._coords, self.dims)
   716         return Indexes(self._indexes)
   717 
   718     @property
   719     def coords(self) -> DataArrayCoordinates:
   720         """Dictionary-like container of coordinate arrays.
   721         """
   722         return DataArrayCoordinates(self)
   723 
   724     def reset_coords(
   725         self,
   726         names: Union[Iterable[Hashable], Hashable, None] = None,
   727         drop: bool = False,
   728         inplace: bool = None,
   729     ) -> Union[None, "DataArray", Dataset]:
   730 ... eliding lines 730-757 ...
   758 
   759     def __dask_tokenize__(self):
   760         from dask.base import normalize_token
   761 
   762         return normalize_token((type(self), self._variable, self._coords, self._name))
   763 
   764     def __dask_graph__(self):
   765         return self._to_temp_dataset().__dask_graph__()
   766 
   767     def __dask_keys__(self):
   768         return self._to_temp_dataset().__dask_keys__()
   769 
   770     def __dask_layers__(self):
   771         return self._to_temp_dataset().__dask_layers__()
   772 
   773     @property
   774     def __dask_optimize__(self):
   775         return self._to_temp_dataset().__dask_optimize__
   776 
   777     @property
   778     def __dask_scheduler__(self):
   779         return self._to_temp_dataset().__dask_scheduler__
   780 
   781     def __dask_postcompute__(self):
   782         func, args = self._to_temp_dataset().__dask_postcompute__()
   783         return self._dask_finalize, (func, args, self.name)
   784 
   785     def __dask_postpersist__(self):
   786         func, args = self._to_temp_dataset().__dask_postpersist__()
   787         return self._dask_finalize, (func, args, self.name)
   788 
   789     @staticmethod
   790     def _dask_finalize(results, func, args, name):
   791         ds = func(results, *args)
   792         variable = ds._variables.pop(_THIS_ARRAY)
   793         coords = ds._variables
   794         return DataArray(variable, coords, name=name, fastpath=True)
   795 
   796     def load(self, **kwargs) -> "DataArray":
   797 ... eliding lines 797-818 ...
   819 
   820     def compute(self, **kwargs) -> "DataArray":
   821 ... eliding lines 821-840 ...
   841 
   842     def persist(self, **kwargs) -> "DataArray":
   843 ... eliding lines 843-859 ...
   860 
   861     def copy(self, deep: bool = True, data: Any = None) -> "DataArray":
   862 ... eliding lines 862-936 ...
   937 
   938     def __copy__(self) -> "DataArray":
   939         return self.copy(deep=False)
   940 
   941     def __deepcopy__(self, memo=None) -> "DataArray":
   942         # memo does nothing but is required for compatibility with
   943         # copy.deepcopy
   944         return self.copy(deep=True)
   945 
   946     # mutable objects should not be hashable
   947     # https://github.com/python/mypy/issues/4266
   948     __hash__ = <response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's search for the `to_unstacked_dataset` method in the dataarray.py file:
```

### ACTION
```
grep -n "to_unstacked_dataset" /testbed/xarray/core/dataarray.py
```

### OBSERVATION
```
1901:    def to_unstacked_dataset(self, dim, level=0):
1944:        >>> roundtripped = stacked.to_unstacked_dataset(dim="z")
```

---

## STEP 5

### RESPONSE
```
Now let's look at the implementation of `to_unstacked_dataset`:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataarray.py --view_range 1901 1930
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataarray.py:
  1901	    def to_unstacked_dataset(self, dim, level=0):
  1902	        """Unstack DataArray expanding to Dataset along a given level of a
  1903	        stacked coordinate.
  1904	
  1905	        This is the inverse operation of Dataset.to_stacked_array.
  1906	
  1907	        Parameters
  1908	        ----------
  1909	        dim : str
  1910	            Name of existing dimension to unstack
  1911	        level : int or str
  1912	            The MultiIndex level to expand to a dataset along. Can either be
  1913	            the integer index of the level or its name.
  1914	        label : int, default 0
  1915	            Label of the level to expand dataset along. Overrides the label
  1916	            argument if given.
  1917	
  1918	        Returns
  1919	        -------
  1920	        unstacked: Dataset
  1921	
  1922	        Examples
  1923	        --------
  1924	        >>> import xarray as xr
  1925	        >>> arr = xr.DataArray(
  1926	        ...     np.arange(6).reshape(2, 3),
  1927	        ...     coords=[("x", ["a", "b"]), ("y", [0, 1, 2])],
  1928	        ... )
  1929	        >>> data = xr.Dataset({"a": arr, "b": arr.isel(y=0)})
  1930	        >>> data
```

---

## STEP 6

### RESPONSE
```
Let's continue reading the method:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataarray.py --view_range 1930 1960
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataarray.py:
  1930	        >>> data
  1931	        <xarray.Dataset>
  1932	        Dimensions:  (x: 2, y: 3)
  1933	        Coordinates:
  1934	          * x        (x) <U1 'a' 'b'
  1935	          * y        (y) int64 0 1 2
  1936	        Data variables:
  1937	            a        (x, y) int64 0 1 2 3 4 5
  1938	            b        (x) int64 0 3
  1939	        >>> stacked = data.to_stacked_array("z", ["y"])
  1940	        >>> stacked.indexes["z"]
  1941	        MultiIndex(levels=[['a', 'b'], [0, 1, 2]],
  1942	                labels=[[0, 0, 0, 1], [0, 1, 2, -1]],
  1943	                names=['variable', 'y'])
  1944	        >>> roundtripped = stacked.to_unstacked_dataset(dim="z")
  1945	        >>> data.identical(roundtripped)
  1946	        True
  1947	
  1948	        See Also
  1949	        --------
  1950	        Dataset.to_stacked_array
  1951	        """
  1952	
  1953	        idx = self.indexes[dim]
  1954	        if not isinstance(idx, pd.MultiIndex):
  1955	            raise ValueError(f"'{dim}' is not a stacked coordinate")
  1956	
  1957	        level_number = idx._get_level_number(level)
  1958	        variables = idx.levels[level_number]
  1959	        variable_dim = idx.names[level_number]
  1960
```

---

## STEP 7

### RESPONSE
```
Let's continue reading the rest of the method:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataarray.py --view_range 1960 1990
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataarray.py:
  1960	
  1961	        # pull variables out of datarray
  1962	        data_dict = {}
  1963	        for k in variables:
  1964	            data_dict[k] = self.sel({variable_dim: k}).squeeze(drop=True)
  1965	
  1966	        # unstacked dataset
  1967	        return Dataset(data_dict)
  1968	
  1969	    def transpose(self, *dims: Hashable, transpose_coords: bool = True) -> "DataArray":
  1970	        """Return a new DataArray object with transposed dimensions.
  1971	
  1972	        Parameters
  1973	        ----------
  1974	        *dims : hashable, optional
  1975	            By default, reverse the dimensions. Otherwise, reorder the
  1976	            dimensions to this order.
  1977	        transpose_coords : boolean, default True
  1978	            If True, also transpose the coordinates of this DataArray.
  1979	
  1980	        Returns
  1981	        -------
  1982	        transposed : DataArray
  1983	            The returned DataArray's array is transposed.
  1984	
  1985	        Notes
  1986	        -----
  1987	        This operation returns a view of this array's data. It is
  1988	        lazy for dask-backed DataArrays but not for numpy-backed DataArrays
  1989	        -- the data will be fully loaded.
  1990
```

---

## STEP 8

### RESPONSE
```
Now let's look at the implementation of `to_stacked_array` in the dataset.py file:
```

### ACTION
```
grep -n "to_stacked_array" /testbed/xarray/core/dataset.py
```

### OBSERVATION
```
3370:    def to_stacked_array(
3432:        >>> data.to_stacked_array("z", sample_dims=["x"])
```

---

## STEP 9

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataset.py --view_range 3370 3400
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataset.py:
  3370	    def to_stacked_array(
  3371	        self,
  3372	        new_dim: Hashable,
  3373	        sample_dims: Sequence[Hashable],
  3374	        variable_dim: str = "variable",
  3375	        name: Hashable = None,
  3376	    ) -> "DataArray":
  3377	        """Combine variables of differing dimensionality into a DataArray
  3378	        without broadcasting.
  3379	
  3380	        This method is similar to Dataset.to_array but does not broadcast the
  3381	        variables.
  3382	
  3383	        Parameters
  3384	        ----------
  3385	        new_dim : Hashable
  3386	            Name of the new stacked coordinate
  3387	        sample_dims : Sequence[Hashable]
  3388	            Dimensions that **will not** be stacked. Each array in the dataset
  3389	            must share these dimensions. For machine learning applications,
  3390	            these define the dimensions over which samples are drawn.
  3391	        variable_dim : str, optional
  3392	            Name of the level in the stacked coordinate which corresponds to
  3393	            the variables.
  3394	        name : str, optional
  3395	            Name of the new data array.
  3396	
  3397	        Returns
  3398	        -------
  3399	        stacked : DataArray
  3400	            DataArray with the specified dimensions and data variables
```

---

## STEP 10

### RESPONSE
```
Let's continue reading the rest of the method:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataset.py --view_range 3400 3430
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataset.py:
  3400	            DataArray with the specified dimensions and data variables
  3401	            stacked together. The stacked coordinate is named ``new_dim``
  3402	            and represented by a MultiIndex object with a level containing the
  3403	            data variable names. The name of this level is controlled using
  3404	            the ``variable_dim`` argument.
  3405	
  3406	        See Also
  3407	        --------
  3408	        Dataset.to_array
  3409	        Dataset.stack
  3410	        DataArray.to_unstacked_dataset
  3411	
  3412	        Examples
  3413	        --------
  3414	        >>> data = xr.Dataset(
  3415	        ...     data_vars={
  3416	        ...         "a": (("x", "y"), [[0, 1, 2], [3, 4, 5]]),
  3417	        ...         "b": ("x", [6, 7]),
  3418	        ...     },
  3419	        ...     coords={"y": ["u", "v", "w"]},
  3420	        ... )
  3421	
  3422	        >>> data
  3423	        <xarray.Dataset>
  3424	        Dimensions:  (x: 2, y: 3)
  3425	        Coordinates:
  3426	        * y        (y) <U1 'u' 'v' 'w'
  3427	        Dimensions without coordinates: x
  3428	        Data variables:
  3429	            a        (x, y) int64 0 1 2 3 4 5
  3430	            b        (x) int64 6 7
```

---

## STEP 11

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataset.py --view_range 3430 3460
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataset.py:
  3430	            b        (x) int64 6 7
  3431	
  3432	        >>> data.to_stacked_array("z", sample_dims=["x"])
  3433	        <xarray.DataArray (x: 2, z: 4)>
  3434	        array([[0, 1, 2, 6],
  3435	            [3, 4, 5, 7]])
  3436	        Coordinates:
  3437	        * z         (z) MultiIndex
  3438	        - variable  (z) object 'a' 'a' 'a' 'b'
  3439	        - y         (z) object 'u' 'v' 'w' nan
  3440	        Dimensions without coordinates: x
  3441	
  3442	        """
  3443	        stacking_dims = tuple(dim for dim in self.dims if dim not in sample_dims)
  3444	
  3445	        for variable in self:
  3446	            dims = self[variable].dims
  3447	            dims_include_sample_dims = set(sample_dims) <= set(dims)
  3448	            if not dims_include_sample_dims:
  3449	                raise ValueError(
  3450	                    "All variables in the dataset must contain the "
  3451	                    "dimensions {}.".format(dims)
  3452	                )
  3453	
  3454	        def ensure_stackable(val):
  3455	            assign_coords = {variable_dim: val.name}
  3456	            for dim in stacking_dims:
  3457	                if dim not in val.dims:
  3458	                    assign_coords[dim] = None
  3459	
  3460	            expand_dims = set(stacking_dims).difference(set(val.dims))
```

---

## STEP 12

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataset.py --view_range 3460 3490
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataset.py:
  3460	            expand_dims = set(stacking_dims).difference(set(val.dims))
  3461	            expand_dims.add(variable_dim)
  3462	            # must be list for .expand_dims
  3463	            expand_dims = list(expand_dims)
  3464	
  3465	            return (
  3466	                val.assign_coords(**assign_coords)
  3467	                .expand_dims(expand_dims)
  3468	                .stack({new_dim: (variable_dim,) + stacking_dims})
  3469	            )
  3470	
  3471	        # concatenate the arrays
  3472	        stackable_vars = [ensure_stackable(self[key]) for key in self.data_vars]
  3473	        data_array = xr.concat(stackable_vars, dim=new_dim)
  3474	
  3475	        # coerce the levels of the MultiIndex to have the same type as the
  3476	        # input dimensions. This code is messy, so it might be better to just
  3477	        # input a dummy value for the singleton dimension.
  3478	        idx = data_array.indexes[new_dim]
  3479	        levels = [idx.levels[0]] + [
  3480	            level.astype(self[level.name].dtype) for level in idx.levels[1:]
  3481	        ]
  3482	        new_idx = idx.set_levels(levels)
  3483	        data_array[new_dim] = IndexVariable(new_dim, new_idx)
  3484	
  3485	        if name is not None:
  3486	            data_array.name = name
  3487	
  3488	        return data_array
  3489	
  3490	    def _unstack_once(self, dim: Hashable, fill_value, sparse) -> "Dataset":
```

---

## STEP 13

### RESPONSE
```
Now let's look at the test case that demonstrates the issue:
```

### ACTION
```
grep -n -A 20 "to_unstacked_dataset" /testbed/xarray/tests/test_dataarray.py
```

### OBSERVATION
```
2132:    def test_to_unstacked_dataset_raises_value_error(self):
2133-        data = DataArray([0, 1], dims="x", coords={"x": [0, 1]})
2134-        with pytest.raises(ValueError, match="'x' is not a stacked coordinate"):
2135:            data.to_unstacked_dataset("x", 0)
2136-
2137-    def test_transpose(self):
2138-        da = DataArray(
2139-            np.random.randn(3, 4, 5),
2140-            dims=("x", "y", "z"),
2141-            coords={
2142-                "x": range(3),
2143-                "y": range(4),
2144-                "z": range(5),
2145-                "xy": (("x", "y"), np.random.randn(3, 4)),
2146-            },
2147-        )
2148-
2149-        actual = da.transpose(transpose_coords=False)
2150-        expected = DataArray(da.values.T, dims=("z", "y", "x"), coords=da.coords)
2151-        assert_equal(expected, actual)
2152-
2153-        actual = da.transpose("z", "y", "x", transpose_coords=True)
2154-        expected = DataArray(
2155-            da.values.T,
```

---

## STEP 14

### RESPONSE
```
Let's look at the test cases for stacking and unstacking:
```

### ACTION
```
grep -n -A 10 -B 10 "test_to_unstacked_dataset" /testbed/xarray/tests/test_dataarray.py
```

### OBSERVATION
```
2122-        assert_identical(expected, actual)
2123-
2124-    def test_stack_nonunique_consistency(self):
2125-        orig = DataArray(
2126-            [[0, 1], [2, 3]], dims=["x", "y"], coords={"x": [0, 1], "y": [0, 0]}
2127-        )
2128-        actual = orig.stack(z=["x", "y"])
2129-        expected = DataArray(orig.to_pandas().stack(), dims="z")
2130-        assert_identical(expected, actual)
2131-
2132:    def test_to_unstacked_dataset_raises_value_error(self):
2133-        data = DataArray([0, 1], dims="x", coords={"x": [0, 1]})
2134-        with pytest.raises(ValueError, match="'x' is not a stacked coordinate"):
2135-            data.to_unstacked_dataset("x", 0)
2136-
2137-    def test_transpose(self):
2138-        da = DataArray(
2139-            np.random.randn(3, 4, 5),
2140-            dims=("x", "y", "z"),
2141-            coords={
2142-                "x": range(3),
```

---

## STEP 15

### RESPONSE
```
Let's look for tests that specifically test the `to_stacked_array` and `to_unstacked_dataset` roundtrip:
```

### ACTION
```
grep -n -A 10 -B 10 "to_stacked_array.*to_unstacked_dataset" /testbed/xarray/tests/test_dataset.py
```

### OBSERVATION
```
3023-
3024-    def test_to_stacked_array_dtype_dims(self):
3025-        # make a two dimensional dataset
3026-        a, b = create_test_stacked_array()
3027-        D = xr.Dataset({"a": a, "b": b})
3028-        sample_dims = ["x"]
3029-        y = D.to_stacked_array("features", sample_dims)
3030-        assert y.indexes["features"].levels[1].dtype == D.y.dtype
3031-        assert y.dims == ("x", "features")
3032-
3033:    def test_to_stacked_array_to_unstacked_dataset(self):
3034-        # make a two dimensional dataset
3035-        a, b = create_test_stacked_array()
3036-        D = xr.Dataset({"a": a, "b": b})
3037-        sample_dims = ["x"]
3038-        y = D.to_stacked_array("features", sample_dims).transpose("x", "features")
3039-
3040-        x = y.to_unstacked_dataset("features")
3041-        assert_identical(D, x)
3042-
3043-        # test on just one sample
3044-        x0 = y[0].to_unstacked_dataset("features")
3045-        d0 = D.isel(x=0)
3046-        assert_identical(d0, x0)
3047-
3048:    def test_to_stacked_array_to_unstacked_dataset_different_dimension(self):
3049-        # test when variables have different dimensionality
3050-        a, b = create_test_stacked_array()
3051-        sample_dims = ["x"]
3052-        D = xr.Dataset({"a": a, "b": b.isel(y=0)})
3053-
3054-        y = D.to_stacked_array("features", sample_dims)
3055-        x = y.to_unstacked_dataset("features")
3056-        assert_identical(D, x)
3057-
3058-    def test_update(self):
```

---

## STEP 16

### RESPONSE
```
Let's look at the `create_test_stacked_array` function:
```

### ACTION
```
grep -n -A 10 "def create_test_stacked_array" /testbed/xarray/tests/test_dataset.py
```

### OBSERVATION
```
162:def create_test_stacked_array():
163-    x = DataArray(pd.Index(np.r_[:10], name="x"))
164-    y = DataArray(pd.Index(np.r_[:20], name="y"))
165-    a = x * y
166-    b = x * y * y
167-    return a, b
168-
169-
170-class InaccessibleVariableDataStore(backends.InMemoryDataStore):
171-    def __init__(self):
172-        super().__init__()
```

---

## STEP 17

### RESPONSE
```
Let's look at the issue in the PR description again. The problem is that `to_unstacked_dataset` doesn't work for single-dimension variables. Based on the code review, I can see that the issue is in the `to_unstacked_dataset` method in dataarray.py.

Let's look at the implementation of `sel` method which is used in `to_unstacked_dataset`:
```

### ACTION
```
grep -n "def sel" /testbed/xarray/core/dataarray.py
```

### OBSERVATION
```
1068:    def sel(
```

---

## STEP 18

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataarray.py --view_range 1068 1090
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/dataarray.py:
  1068	    def sel(
  1069	        self,
  1070	        indexers: Mapping[Hashable, Any] = None,
  1071	        method: str = None,
  1072	        tolerance=None,
  1073	        drop: bool = False,
  1074	        **indexers_kwargs: Any,
  1075	    ) -> "DataArray":
  1076	        """Return a new DataArray whose data is given by selecting index
  1077	        labels along the specified dimension(s).
  1078	
  1079	        In contrast to `DataArray.isel`, indexers for this method should use
  1080	        labels instead of integers.
  1081	
  1082	        Under the hood, this method is powered by using pandas's powerful Index
  1083	        objects. This makes label based indexing essentially just as fast as
  1084	        using integer indexing.
  1085	
  1086	        It also means this method uses pandas's (well documented) logic for
  1087	        indexing. This means you can use string shortcuts for datetime indexes
  1088	        (e.g., '2000-01' to select all values in January 2000). It also means
  1089	        that slices are treated as inclusive of both the start and stop values,
  1090	        unlike normal Python indexing.
```

---

## STEP 19

### RESPONSE
```
Now let's look at the error message in the PR description. The error is a `MergeError` when trying to combine variables with the same name. This suggests that when we have single-dimension variables, the unstacking process is creating variables with conflicting names.

Let's create a test case to reproduce the issue:
```

### ACTION
```
cat > /testbed/test_issue.py << 'EOF'
import xarray as xr
import numpy as np

# Create a simple dataset with single-dimension variables
arr = xr.DataArray(
    np.arange(3),
    coords=[("x", [0, 1, 2])],
)
data = xr.Dataset({"a": arr, "b": arr})
print("Original dataset:")
print(data)

# Stack the dataset
stacked = data.to_stacked_array('y', sample_dims=['x'])
print("\nStacked array:")
print(stacked)

# Try to unstack (this should fail)
try:
    unstacked = stacked.to_unstacked_dataset('y')
    print("\nUnstacked dataset:")
    print(unstacked)
except Exception as e:
    print("\nError during unstacking:")
    print(e)
EOF

python /testbed/test_issue.py
```

### OBSERVATION
```
Original dataset:
<xarray.Dataset>
Dimensions:  (x: 3)
Coordinates:
  * x        (x) int64 0 1 2
Data variables:
    a        (x) int64 0 1 2
    b        (x) int64 0 1 2

Stacked array:
<xarray.DataArray 'a' (x: 3, y: 2)>
array([[0, 0],
       [1, 1],
       [2, 2]])
Coordinates:
  * x         (x) int64 0 1 2
  * y         (y) MultiIndex
  - variable  (y) object 'a' 'b'

Error during unstacking:
conflicting values for variable 'y' on objects to be combined. You can skip this check by specifying compat='override'.

```

---

## STEP 20

### RESPONSE
```
After examining the code and the error, I've identified the issue. In the `to_unstacked_dataset` method in dataarray.py, when we call `sel({variable_dim: k}).squeeze(drop=True)` for each variable, it's creating DataArrays with the same coordinate 'y', which causes a conflict when trying to combine them into a Dataset.

The issue is in the `to_unstacked_dataset` method in dataarray.py around line 1964:

```python
# pull variables out of datarray
data_dict = {}
for k in variables:
    data_dict[k] = self.sel({variable_dim: k}).squeeze(drop=True)

# unstacked dataset
return Dataset(data_dict)
```

When we have single-dimension variables, the `squeeze(drop=True)` operation doesn't remove the dimension completely, and the resulting DataArrays still have the 'y' coordinate, which causes a conflict when creating the Dataset.

The fix would likely involve modifying the `to_unstacked_dataset` method to handle the case where variables have only a single dimension.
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

## STEP 21

### RESPONSE
```
I've identified the issue in the `to_unstacked_dataset` method in `/testbed/xarray/core/dataarray.py`. The problem occurs when trying to unstack a stacked array that was created from single-dimension variables. The current implementation doesn't properly handle this case, resulting in a MergeError due to conflicting values for the 'y' coordinate when trying to combine the variables into a Dataset.

The issue is specifically in the implementation around line 1964:

```python
# pull variables out of datarray
data_dict = {}
for k in variables:
    data_dict[k] = self.sel({variable_dim: k}).squeeze(drop=True)

# unstacked dataset
return Dataset(data_dict)
```

When working with single-dimension variables, the `squeeze(drop=True)` operation doesn't completely remove the dimension, and the resulting DataArrays still have the 'y' coordinate, causing a conflict when creating the Dataset.
```

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/test_issue.py b/test_issue.py
new file mode 100644
index 00000000..2b13f31f
--- /dev/null
+++ b/test_issue.py
@@ -0,0 +1,25 @@
+import xarray as xr
+import numpy as np
+
+# Create a simple dataset with single-dimension variables
+arr = xr.DataArray(
+    np.arange(3),
+    coords=[("x", [0, 1, 2])],
+)
+data = xr.Dataset({"a": arr, "b": arr})
+print("Original dataset:")
+print(data)
+
+# Stack the dataset
+stacked = data.to_stacked_array('y', sample_dims=['x'])
+print("\nStacked array:")
+print(stacked)
+
+# Try to unstack (this should fail)
+try:
+    unstacked = stacked.to_unstacked_dataset('y')
+    print("\nUnstacked dataset:")
+    print(unstacked)
+except Exception as e:
+    print("\nError during unstacking:")
+    print(e)

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/xarray/core/dataarray.py b/xarray/core/dataarray.py
--- a/xarray/core/dataarray.py
+++ b/xarray/core/dataarray.py
@@ -1961,7 +1961,7 @@ def to_unstacked_dataset(self, dim, level=0):
         # pull variables out of datarray
         data_dict = {}
         for k in variables:
-            data_dict[k] = self.sel({variable_dim: k}).squeeze(drop=True)
+            data_dict[k] = self.sel({variable_dim: k}, drop=True).squeeze(drop=True)
 
         # unstacked dataset
         return Dataset(data_dict)

```

