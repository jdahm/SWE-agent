# TRAJECTORY ANALYSIS

## Instance ID: pydata__xarray-4248

## Problem Statement
```
Feature request: show units in dataset overview
Here's a hypothetical dataset:

```
<xarray.Dataset>
Dimensions:  (time: 3, x: 988, y: 822)
Coordinates:
  * x         (x) float64 ...
  * y         (y) float64 ...
  * time      (time) datetime64[ns] ...
Data variables:
    rainfall  (time, y, x) float32 ...
    max_temp  (time, y, x) float32 ...
```

It would be really nice if the units of the coordinates and of the data variables were shown in the `Dataset` repr, for example as:

```
<xarray.Dataset>
Dimensions:  (time: 3, x: 988, y: 822)
Coordinates:
  * x, in metres         (x)            float64 ...
  * y, in metres         (y)            float64 ...
  * time                 (time)         datetime64[ns] ...
Data variables:
    rainfall, in mm      (time, y, x)   float32 ...
    max_temp, in deg C   (time, y, x)   float32 ...
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to understand the codebase better.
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
/testbed/asv_bench/benchmarks/pandas.py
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
Let's look at the main structure of the repository to understand it better:
```

### ACTION
```
ls -la /testbed
```

### OBSERVATION
```
total 160
drwxrwxrwx 1 root root  4096 Oct 24 20:04 .
drwxr-xr-x 1 root root  4096 Apr  9 19:52 ..
drwxrwxrwx 2 root root  4096 Oct 24 20:04 .binder
-rw-r--r-- 1 root root   297 Oct 24 20:04 .codecov.yml
-rw-r--r-- 1 root root   153 Oct 24 20:04 .coveragerc
-rw-r--r-- 1 root root   212 Oct 24 20:04 .deepsource.toml
drwxr-xr-x 3 root root  4096 Oct 24 20:04 .eggs
drwxrwxrwx 1 root root  4096 Apr  9 19:52 .git
-rw-r--r-- 1 root root    69 Oct 24 20:04 .gitattributes
drwxrwxrwx 3 root root  4096 Oct 24 20:04 .github
-rw-r--r-- 1 root root   738 Oct 24 20:04 .gitignore
-rw-r--r-- 1 root root   220 Oct 24 20:04 .landscape.yml
-rw-r--r-- 1 root root   163 Oct 24 20:04 .pep8speaks.yml
-rw-r--r-- 1 root root   983 Oct 24 20:04 .pre-commit-config.yaml
-rw-r--r-- 1 root root  3230 Oct 24 20:04 CODE_OF_CONDUCT.md
-rw-r--r-- 1 root root   129 Oct 24 20:04 CONTRIBUTING.md
-rw-r--r-- 1 root root  5020 Oct 24 20:04 HOW_TO_RELEASE.md
-rw-r--r-- 1 root root 10273 Oct 24 20:04 LICENSE
-rw-r--r-- 1 root root   165 Oct 24 20:04 MANIFEST.in
-rw-r--r-- 1 root root  5977 Oct 24 20:04 README.rst
drwxrwxrwx 3 root root  4096 Oct 24 20:04 asv_bench
-rw-r--r-- 1 root root  2353 Oct 24 20:04 azure-pipelines.yml
drwxrwxrwx 4 root root  4096 Oct 24 20:04 ci
-rw-r--r-- 1 root root  1043 Oct 24 20:04 conftest.py
drwxrwxrwx 6 root root  4096 Oct 24 20:04 doc
drwxrwxrwx 2 root root  4096 Oct 24 20:04 licenses
drwxrwxrwx 2 root root  4096 Oct 24 20:04 properties
-rw-r--r-- 1 root root   132 Oct 24 20:04 readthedocs.yml
-rw-r--r-- 1 root root   280 Oct 24 20:04 requirements.txt
-rw-r--r-- 1 root root  6382 Oct 24 20:04 setup.cfg
-rwxr-xr-x 1 root root   379 Oct 24 20:04 setup.py
drwxrwxrwx 9 root root  4096 Oct 24 20:04 xarray
drwxr-xr-x 2 root root  4096 Oct 24 20:04 xarray.egg-info
```

---

## STEP 3

### RESPONSE
```
Based on the PR description, we need to modify the code that handles the representation of Dataset objects to include units in the output. Let's first look at the core dataset module:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/dataset.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import copy
     2 import datetime
     3 import functools
     4 import sys
     5 import warnings
     6 from collections import defaultdict
     7 from html import escape
     8 from numbers import Number
     9 from operator import methodcaller
    10 from pathlib import Path
    11 from typing import (
    12     TYPE_CHECKING,
    13     Any,
    14     Callable,
    15     DefaultDict,
    16     Dict,
    17     Hashable,
    18     Iterable,
    19     Iterator,
    20     List,
    21     Mapping,
    22     MutableMapping,
    23     Optional,
    24     Sequence,
    25     Set,
    26     Tuple,
    27     TypeVar,
    28     Union,
    29     cast,
    30     overload,
    31 )
    32 
    33 import numpy as np
    34 import pandas as pd
    35 
    36 import xarray as xr
    37 
    38 from ..coding.cftimeindex import _parse_array_of_cftime_strings
    39 from ..plot.dataset_plot import _Dataset_PlotMethods
    40 from . import (
    41     alignment,
    42     dtypes,
    43     duck_array_ops,
    44     formatting,
    45     formatting_html,
    46     groupby,
    47     ops,
    48     resample,
    49     rolling,
    50     utils,
    51     weighted,
    52 )
    53 from .alignment import _broadcast_helper, _get_broadcast_dims_map_common_coords, align
    54 from .common import (
    55     DataWithCoords,
    56     ImplementsDatasetReduce,
    57     _contains_datetime_like_objects,
    58 )
    59 from .coordinates import (
    60     DatasetCoordinates,
    61     LevelCoordinatesSource,
    62     assert_coordinate_consistent,
    63     remap_label_indexers,
    64 )
    65 from .duck_array_ops import datetime_to_numeric
    66 from .indexes import (
    67     Indexes,
    68     default_indexes,
    69     isel_variable_and_index,
    70     propagate_indexes,
    71     remove_unused_levels_categories,
    72     roll_index,
    73 )
    74 from .indexing import is_fancy_indexer
    75 from .merge import (
    76     dataset_merge_method,
    77     dataset_update_method,
    78     merge_coordinates_without_align,
    79     merge_data_and_coords,
    80 )
    81 from .missing import get_clean_interp_index
    82 from .options import OPTIONS, _get_keep_attrs
    83 from .pycompat import dask_array_type
    84 from .utils import (
    85     Default,
    86     Frozen,
    87     SortedKeysDict,
    88     _check_inplace,
    89     _default,
    90     decode_numpy_dict_values,
    91     drop_dims_from_indexers,
    92     either_dict_or_kwargs,
    93     hashable,
    94     infix_dims,
    95     is_dict_like,
    96     is_scalar,
    97     maybe_wrap_array,
    98 )
    99 from .variable import (
   100     IndexVariable,
   101     Variable,
   102     as_variable,
   103     assert_unique_multiindex_level_names,
   104     broadcast_variables,
   105 )
   106 
   107 if TYPE_CHECKING:
   108     from ..backends import AbstractDataStore, ZarrStore
   109     from .dataarray import DataArray
   110     from .merge import CoercibleMapping
   111 
   112     T_DSorDA = TypeVar("T_DSorDA", DataArray, "Dataset")
   113 
   114     try:
   115         from dask.delayed import Delayed
   116     except ImportError:
   117         Delayed = None
   118 
   119 
   120 # list of attributes of pd.DatetimeIndex that are ndarrays of time info
   121 _DATETIMEINDEX_COMPONENTS = [
   122     "year",
   123     "month",
   124     "day",
   125     "hour",
   126     "minute",
   127     "second",
   128     "microsecond",
   129     "nanosecond",
   130     "date",
   131     "time",
   132     "dayofyear",
   133     "weekofyear",
   134     "dayofweek",
   135     "quarter",
   136 ]
   137 
   138 
   139 def _get_virtual_variable(
   140     variables, key: Hashable, level_vars: Mapping = None, dim_sizes: Mapping = None
   141 ) -> Tuple[Hashable, Hashable, Variable]:
   142 ... eliding lines 142-184 ...
   185 
   186 
   187 def calculate_dimensions(variables: Mapping[Hashable, Variable]) -> Dict[Hashable, int]:
   188 ... eliding lines 188-211 ...
   212 
   213 
   214 def merge_indexes(
   215     indexes: Mapping[Hashable, Union[Hashable, Sequence[Hashable]]],
   216     variables: Mapping[Hashable, Variable],
   217     coord_names: Set[Hashable],
   218     append: bool = False,
   219 ) -> Tuple[Dict[Hashable, Variable], Set[Hashable]]:
   220 ... eliding lines 220-296 ...
   297 
   298 
   299 def split_indexes(
   300     dims_or_levels: Union[Hashable, Sequence[Hashable]],
   301     variables: Mapping[Hashable, Variable],
   302     coord_names: Set[Hashable],
   303     level_coords: Mapping[Hashable, Hashable],
   304     drop: bool = False,
   305 ) -> Tuple[Dict[Hashable, Variable], Set[Hashable]]:
   306 ... eliding lines 306-354 ...
   355 
   356 
   357 def _assert_empty(args: tuple, msg: str = "%s") -> None:
   358     if args:
   359         raise ValueError(msg % args)
   360 
   361 
   362 def as_dataset(obj: Any) -> "Dataset":
   363 ... eliding lines 363-372 ...
   373 
   374 
   375 class DataVariables(Mapping[Hashable, "DataArray"]):
   376     __slots__ = ("_dataset",)
   377 
   378     def __init__(self, dataset: "Dataset"):
   379         self._dataset = dataset
   380 
   381     def __iter__(self) -> Iterator[Hashable]:
   382         return (
   383             key
   384             for key in self._dataset._variables
   385             if key not in self._dataset._coord_names
   386         )
   387 
   388     def __len__(self) -> int:
   389         return len(self._dataset._variables) - len(self._dataset._coord_names)
   390 
   391     def __contains__(self, key: Hashable) -> bool:
   392         return key in self._dataset._variables and key not in self._dataset._coord_names
   393 
   394     def __getitem__(self, key: Hashable) -> "DataArray":
   395         if key not in self._dataset._coord_names:
   396             return cast("DataArray", self._dataset[key])
   397         raise KeyError(key)
   398 
   399     def __repr__(self) -> str:
   400         return formatting.data_vars_repr(self)
   401 
   402     @property
   403     def variables(self) -> Mapping[Hashable, Variable]:
   404         all_variables = self._dataset.variables
   405         return Frozen({k: all_variables[k] for k in self})
   406 
   407     def _ipython_key_completions_(self):
   408 ... eliding lines 408-413 ...
   414 
   415 
   416 class _LocIndexer:
   417     __slots__ = ("dataset",)
   418 
   419     def __init__(self, dataset: "Dataset"):
   420         self.dataset = dataset
   421 
   422     def __getitem__(self, key: Mapping[Hashable, Any]) -> "Dataset":
   423         if not utils.is_dict_like(key):
   424             raise TypeError("can only lookup dictionaries from Dataset.loc")
   425         return self.dataset.sel(key)
   426 
   427 
   428 class Dataset(Mapping, ImplementsDatasetReduce, DataWithCoords):
   429     """A multi-dimensional, in memory, array database.
   430 
   431     A dataset resembles an in-memory representation of a NetCDF file, and
   432     consists of variables, coordinates and attributes which together form a
   433     self describing dataset.
   434 
   435     Dataset implements the mapping interface with keys given by variable names
   436     and values given by DataArray objects for each variable name.
   437 
   438     One dimensional variables with name equal to their dimension are index
   439     coordinates used for label based indexing.
   440     """
   441 
   442     _attrs: Optional[Dict[Hashable, Any]]
   443     _cache: Dict[str, Any]
   444     _coord_names: Set[Hashable]
   445     _dims: Dict[Hashable, int]
   446     _encoding: Optional[Dict[Hashable, Any]]
   447     _indexes: Optional[Dict[Hashable, pd.Index]]
   448     _variables: Dict[Hashable, Variable]
   449 
   450     __slots__ = (
   451         "_attrs",
   452         "_cache",
   453         "_coord_names",
   454         "_dims",
   455         "_encoding",
   456         "_file_obj",
   457         "_indexes",
   458         "_variables",
   459         "__weakref__",
   460     )
   461 
   462     _groupby_cls = groupby.DatasetGroupBy
   463     _rolling_cls = rolling.DatasetRolling
   464     _coarsen_cls = rolling.DatasetCoarsen
   465     _resample_cls = resample.DatasetResample
   466     _weighted_cls = weighted.DatasetWeighted
   467 
   468     def __init__(
   469         self,
   470         # could make a VariableArgs to use more generally, and refine these
   471         # categories
   472         data_vars: Mapping[Hashable, Any] = None,
   473         coords: Mapping[Hashable, Any] = None,
   474         attrs: Mapping[Hashable, Any] = None,
   475     ):
   476 ... eliding lines 476-553 ...
   554 
   555     @classmethod
   556     def load_store(cls, store, decoder=None) -> "Dataset":
   557 ... eliding lines 557-565 ...
   566 
   567     @property
   568     def variables(self) -> Mapping[Hashable, Variable]:
   569 ... eliding lines 569-576 ...
   577 
   578     @property
   579     def attrs(self) -> Dict[Hashable, Any]:
   580         """Dictionary of global attributes on this dataset
   581         """
   582         if self._attrs is None:
   583             self._attrs = {}
   584         return self._attrs
   585 
   586     @attrs.setter
   587     def attrs(self, value: Mapping[Hashable, Any]) -> None:
   588         self._attrs = dict(value)
   589 
   590     @property
   591     def encoding(self) -> Dict:
   592         """Dictionary of global encoding attributes on this dataset
   593         """
   594         if self._encoding is None:
   595             self._encoding = {}
   596         return self._encoding
   597 
   598     @encoding.setter
   599     def encoding(self, value: Mapping) -> None:
   600         self._encoding = dict(value)
   601 
   602     @property
   603     def dims(self) -> Mapping[Hashable, int]:
   604 ... eliding lines 604-612 ...
   613 
   614     @property
   615     def sizes(self) -> Mapping[Hashable, int]:
   616 ... eliding lines 616-627 ...
   628 
   629     def load(self, **kwargs) -> "Dataset":
   630 ... eliding lines 630-668 ...
   669 
   670     def __dask_tokenize__(self):
   671         from dask.base import normalize_token
   672 
   673         return normalize_token(
   674             (type(self), self._variables, self._coord_names, self._attrs)
   675         )
   676 
   677     def __dask_graph__(self):
   678 ... eliding lines 678-690 ...
   691 
   692     def __dask_keys__(self):
   693 ... eliding lines 693-699 ...
   700 
   701     def __dask_layers__(self):
   702 ... eliding lines 702-711 ...
   712 
   713     @property
   714     def __dask_optimize__(self):
   715         import dask.array as da
   716 
   717         return da.Array.__dask_optimize__
   718 
   719     @property
   720     def __dask_scheduler__(self):
   721         import dask.array as da
   722 
   723         return da.Array.__dask_scheduler__
   724 
   725     def __dask_postcompute__(self):
   726 ... eliding lines 726-743 ...
   744 
   745     def __dask_postpersist__(self):
   746 ... eliding lines 746-763 ...
   764 
   765     @staticmethod
   766     def _dask_postcompute(results, info, *args):
   767 ... eliding lines 767-779 ...
   780 
   781     @staticmethod
   782     def _dask_postpersist(dsk, info, *args):
   783 ... eliding lines 783-792 ...
   793 
   794     def compute(self, **kwargs) -> "Dataset":
   795 ... eliding lines 795-814 ...
   815 
   816     def _persist_inplace(self, **kwargs) -> "Dataset":
   817 ... eliding lines 817-834 ...
   835 
   836     def persist(self, **kwargs) -> "Dataset":
   837 ... eliding lines 837-855 ...
   856 
   857     @classmethod
   858     def _construct_direct(
   859         cls,
   860         variables,
   861         coord_names,
   862         dims=None,
   863         attrs=None,
   864         indexes=None,
   865         encoding=None,
   866         file_obj=None,
   867     ):
   868 ... eliding lines 868-881 ...
   882 
   883     def _replace(
   884         self,
   885         variables: Dict[Hashable, Variable] = None,
   886         coord_names: Set[Hashable] = None,
   887         dims: Dict[Any, int] = None,
   888         attrs: Union[Dict[Hashable, Any], None, Default] = _default,
   889         indexes: Union[Dict[Any, pd.Index], None, Default] = _default,
   890         encoding: Union[dict, None, Default] = _default,
   891         inplace: bool = False,
   892     ) -> "Dataset":
   893 ... eliding lines 893-931 ...
   932 
   933     def _replace_with_new_dims(
   934         self,
   935         variables: Dict[Hashable, Variable],
   936         coord_names: set = None,
   937         attrs: Union[Dict[Hashable, Any], None, Default] = _default,
   938         indexes: Union[Dict[Hashable, pd.Index], None, Default] = _default,
   939         inplace: bool = False,
   940     ) -> "Dataset":
   941         """Replace variables with recalculated dimensions."""
   942         dims = calculate_dimensions(variables)
   943         return self._replace(
   944             variables, coord_names, dims, attrs, indexes, inplace=inplace
   945         )
   946 
   947     def _replace_vars_and_dims(
   948         self,
   949         variables: Dict[Hashable, Variable],
   950         coord_names: set = None,
   951         dims: Dict[Hashable, int] = None,
   952         attrs: Union[Dict[Hashable, Any], None, Default] = _default,
   953         inplace: bool = False,
   954     ) -> "Dataset":
   955 ... eliding lines 955-964 ...
   965 
   966     def _overwrite_indexes(self, indexes: Mapping[Any, pd.Index]) -> "Dataset":
   967 ... eliding lines 967-984 ...
   985 
   986     def copy(self, deep: bool = False, data: Mapping = None) -> "Dataset":
   987 ... eliding lines 987-1109 ...
  1110 
  1111     @property
  1112     def _level_coords(self) -> Dict[str, Hashable]:
  1113 ... eliding lines 1113-1122 ...
  1123 
  1124     def _copy_listed(self, names: Iterable[Hashable]) -> "Dataset":
  1125 ... eliding lines 1125-1158 ...
  1159 
  1160     def _construct_dataarray(self, name: Hashable) -> "DataArray":
  1161 ... eliding lines 1161-1184 ...
  1185 
  1186     def __copy__(self) -> "Dataset":
  1187         return self.copy(deep=False)
  1188 
  1189     def __deepcopy__(self, memo=None) -> "Dataset":
  1190         # memo does nothing but is required for compatibility with
  1191         # copy.deepcopy
  1192         return self.copy(deep=True)
  1193 
  1194     @property
  1195     def _attr_sources(self) -> List[Mapping[Hashable, Any]]:
  1196         """List of places to look-up items for attribute-style access
  1197         """
  1198         return self._item_sources + [self.attrs]
  1199 
  1200     @property
  1201     def _item_sources(self) -> List[Mapping[Hashable, Any]]:
  1202 ... eliding lines 1202-1209 ...
  1210 
  1211     def __contains__(self, key: object) -> bool:
  1212         """The 'in' operator will return true or false depending on whether
  1213         'key' is an array in the dataset or not.
  1214         """
  1215         return key in self._variables
  1216 
  1217     def __len__(self) -> int:
  1218         return len(self.data_vars)
  1219 
  1220     def __bool__(self) -> bool:
  1221         return bool(self.data_vars)
  1222 
  1223     def __iter__(self) -> Iterator[Hashable]:
  1224         return iter(self.data_vars)
  1225 
  1226     def __array__(self, dtype=None):
  1227 ... eliding lines 1227-1232 ...
  1233 
  1234     @property
  1235     def nbytes(self) -> int:
  1236         return sum(v.nbytes for v in self.variables.values())
  1237 
  1238     @property
  1239     def loc(self) -> _LocIndexer:
  1240         """Attribute for location based indexing. Only supports __getitem__,
  1241         and only when the key is a dict of the form {dim: labels}.
  1242         """
  1243    <response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the formatting module since that's likely where the Dataset representation is defined:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/formatting.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """String formatting routines for __repr__.
     2 """
     3 import contextlib
     4 import functools
     5 from datetime import datetime, timedelta
     6 from itertools import chain, zip_longest
     7 from typing import Hashable
     8 
     9 import numpy as np
    10 import pandas as pd
    11 from pandas.errors import OutOfBoundsDatetime
    12 
    13 from .duck_array_ops import array_equiv
    14 from .options import OPTIONS
    15 from .pycompat import dask_array_type, sparse_array_type
    16 
    17 
    18 def pretty_print(x, numchars: int):
    19 ... eliding lines 19-24 ...
    25 
    26 
    27 def maybe_truncate(obj, maxlen=500):
    28     s = str(obj)
    29     if len(s) > maxlen:
    30         s = s[: (maxlen - 3)] + "..."
    31     return s
    32 
    33 
    34 def wrap_indent(text, start="", length=None):
    35     if length is None:
    36         length = len(start)
    37     indent = "\n" + " " * length
    38     return start + indent.join(x for x in text.splitlines())
    39 
    40 
    41 def _get_indexer_at_least_n_items(shape, n_desired, from_end):
    42 ... eliding lines 42-51 ...
    52 
    53 
    54 def first_n_items(array, n_desired):
    55 ... eliding lines 55-70 ...
    71 
    72 
    73 def last_n_items(array, n_desired):
    74 ... eliding lines 74-85 ...
    86 
    87 
    88 def last_item(array):
    89 ... eliding lines 89-95 ...
    96 
    97 
    98 def format_timestamp(t):
    99 ... eliding lines 99-115 ...
   116 
   117 
   118 def format_timedelta(t, timedelta_format=None):
   119 ... eliding lines 119-132 ...
   133 
   134 
   135 def format_item(x, timedelta_format=None, quote_strings=True):
   136 ... eliding lines 136-146 ...
   147 
   148 
   149 def format_items(x):
   150 ... eliding lines 150-164 ...
   165 
   166 
   167 def format_array_flat(array, max_width: int):
   168 ... eliding lines 168-216 ...
   217 
   218 
   219 _KNOWN_TYPE_REPRS = {np.ndarray: "np.ndarray"}
   220 with contextlib.suppress(ImportError):
   221     import sparse
   222 
   223     _KNOWN_TYPE_REPRS[sparse.COO] = "sparse.COO"
   224 
   225 
   226 def inline_dask_repr(array):
   227 ... eliding lines 227-245 ...
   246 
   247 
   248 def inline_sparse_repr(array):
   249     """Similar to sparse.COO.__repr__, but without the redundant shape/dtype."""
   250     assert isinstance(array, sparse_array_type), array
   251     return "<{}: nnz={:d}, fill_value={!s}>".format(
   252         type(array).__name__, array.nnz, array.fill_value
   253     )
   254 
   255 
   256 def inline_variable_array_repr(var, max_width):
   257 ... eliding lines 257-268 ...
   269 
   270 
   271 def summarize_variable(
   272     name: Hashable, var, col_width: int, marker: str = " ", max_width: int = None
   273 ):
   274 ... eliding lines 274-291 ...
   292 
   293 
   294 def _summarize_coord_multiindex(coord, col_width, marker):
   295     first_col = pretty_print(f"  {marker} {coord.name} ", col_width)
   296     return "{}({}) MultiIndex".format(first_col, str(coord.dims[0]))
   297 
   298 
   299 def _summarize_coord_levels(coord, col_width, marker="-"):
   300 ... eliding lines 300-305 ...
   306 
   307 
   308 def summarize_datavar(name, var, col_width):
   309     return summarize_variable(name, var.variable, col_width)
   310 
   311 
   312 def summarize_coord(name: Hashable, var, col_width: int):
   313 ... eliding lines 313-324 ...
   325 
   326 
   327 def summarize_attr(key, value, col_width=None):
   328 ... eliding lines 328-336 ...
   337 
   338 
   339 EMPTY_REPR = "    *empty*"
   340 
   341 
   342 def _get_col_items(mapping):
   343 ... eliding lines 343-356 ...
   357 
   358 
   359 def _calculate_col_width(col_items):
   360     max_name_length = max(len(str(s)) for s in col_items) if col_items else 0
   361     col_width = max(max_name_length, 7) + 6
   362     return col_width
   363 
   364 
   365 def _mapping_repr(mapping, title, summarizer, col_width=None):
   366 ... eliding lines 366-373 ...
   374 
   375 
   376 data_vars_repr = functools.partial(
   377     _mapping_repr, title="Data variables", summarizer=summarize_datavar
   378 )
   379 
   380 
   381 attrs_repr = functools.partial(
   382     _mapping_repr, title="Attributes", summarizer=summarize_attr
   383 )
   384 
   385 
   386 def coords_repr(coords, col_width=None):
   387     if col_width is None:
   388         col_width = _calculate_col_width(_get_col_items(coords))
   389     return _mapping_repr(
   390         coords, title="Coordinates", summarizer=summarize_coord, col_width=col_width
   391     )
   392 
   393 
   394 def indexes_repr(indexes):
   395     summary = []
   396     for k, v in indexes.items():
   397         summary.append(wrap_indent(repr(v), f"{k}: "))
   398     return "\n".join(summary)
   399 
   400 
   401 def dim_summary(obj):
   402     elements = [f"{k}: {v}" for k, v in obj.sizes.items()]
   403     return ", ".join(elements)
   404 
   405 
   406 def unindexed_dims_repr(dims, coords):
   407 ... eliding lines 407-412 ...
   413 
   414 
   415 @contextlib.contextmanager
   416 def set_numpy_options(*args, **kwargs):
   417 ... eliding lines 417-422 ...
   423 
   424 
   425 def limit_lines(string: str, *, limit: int):
   426 ... eliding lines 426-433 ...
   434 
   435 
   436 def short_numpy_repr(array):
   437 ... eliding lines 437-450 ...
   451 
   452 
   453 def short_data_repr(array):
   454 ... eliding lines 454-466 ...
   467 
   468 
   469 def array_repr(arr):
   470     # used for DataArray, Variable and IndexVariable
   471 ... eliding lines 471-492 ...
   493 
   494 
   495 def dataset_repr(ds):
   496 ... eliding lines 496-515 ...
   516 
   517 
   518 def diff_dim_summary(a, b):
   519 ... eliding lines 519-524 ...
   525 
   526 
   527 def _diff_mapping_repr(a_mapping, b_mapping, compat, title, summarizer, col_width=None):
   528 ... eliding lines 528-594 ...
   536 ... eliding lines 536-541 ...
   595 
   596 
   597 diff_coords_repr = functools.partial(
   598     _diff_mapping_repr, title="Coordinates", summarizer=summarize_coord
   599 )
   600 
   601 
   602 diff_data_vars_repr = functools.partial(
   603     _diff_mapping_repr, title="Data variables", summarizer=summarize_datavar
   604 )
   605 
   606 
   607 diff_attrs_repr = functools.partial(
   608     _diff_mapping_repr, title="Attributes", summarizer=summarize_attr
   609 )
   610 
   611 
   612 def _compat_to_str(compat):
   613 ... eliding lines 613-621 ...
   622 
   623 
   624 def diff_array_repr(a, b, compat):
   625     # used for DataArray, Variable and IndexVariable
   626 ... eliding lines 626-655 ...
   656 
   657 
   658 def diff_dataset_repr(a, b, compat):
   659 ... eliding lines 659-678 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 5

### RESPONSE
```
Let's look at the `dataset_repr` function in the formatting module, which is likely responsible for generating the string representation of Dataset objects:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/formatting.py --view_range 495 515
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/formatting.py:
   495	def dataset_repr(ds):
   496	    summary = ["<xarray.{}>".format(type(ds).__name__)]
   497	
   498	    col_width = _calculate_col_width(_get_col_items(ds.variables))
   499	
   500	    dims_start = pretty_print("Dimensions:", col_width)
   501	    summary.append("{}({})".format(dims_start, dim_summary(ds)))
   502	
   503	    if ds.coords:
   504	        summary.append(coords_repr(ds.coords, col_width=col_width))
   505	
   506	    unindexed_dims_str = unindexed_dims_repr(ds.dims, ds.coords)
   507	    if unindexed_dims_str:
   508	        summary.append(unindexed_dims_str)
   509	
   510	    summary.append(data_vars_repr(ds.data_vars, col_width=col_width))
   511	
   512	    if ds.attrs:
   513	        summary.append(attrs_repr(ds.attrs))
   514	
   515	    return "\n".join(summary)
```

---

## STEP 6

### RESPONSE
```
Now let's look at the `summarize_coord` and `summarize_datavar` functions, which are used to format the coordinates and data variables:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/formatting.py --view_range 308 324
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/formatting.py:
   308	def summarize_datavar(name, var, col_width):
   309	    return summarize_variable(name, var.variable, col_width)
   310	
   311	
   312	def summarize_coord(name: Hashable, var, col_width: int):
   313	    is_index = name in var.dims
   314	    marker = "*" if is_index else " "
   315	    if is_index:
   316	        coord = var.variable.to_index_variable()
   317	        if coord.level_names is not None:
   318	            return "\n".join(
   319	                [
   320	                    _summarize_coord_multiindex(coord, col_width, marker),
   321	                    _summarize_coord_levels(coord, col_width),
   322	                ]
   323	            )
   324	    return summarize_variable(name, var.variable, col_width, marker)
```

---

## STEP 7

### RESPONSE
```
Let's look at the `summarize_variable` function:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/formatting.py --view_range 271 291
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/formatting.py:
   271	def summarize_variable(
   272	    name: Hashable, var, col_width: int, marker: str = " ", max_width: int = None
   273	):
   274	    """Summarize a variable in one line, e.g., for the Dataset.__repr__."""
   275	    if max_width is None:
   276	        max_width_options = OPTIONS["display_width"]
   277	        if not isinstance(max_width_options, int):
   278	            raise TypeError(f"`max_width` value of `{max_width}` is not a valid int")
   279	        else:
   280	            max_width = max_width_options
   281	    first_col = pretty_print(f"  {marker} {name} ", col_width)
   282	    if var.dims:
   283	        dims_str = "({}) ".format(", ".join(map(str, var.dims)))
   284	    else:
   285	        dims_str = ""
   286	    front_str = f"{first_col}{dims_str}{var.dtype} "
   287	
   288	    values_width = max_width - len(front_str)
   289	    values_str = inline_variable_array_repr(var, values_width)
   290	
   291	    return front_str + values_str
```

---

## STEP 8

### RESPONSE
```
Let's check if the Variable class has a units attribute:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/variable.py --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/variable.py:
     1	import copy
     2	import functools
     3	import itertools
     4	import numbers
     5	import warnings
     6	from collections import defaultdict
     7	from datetime import timedelta
     8	from distutils.version import LooseVersion
     9	from typing import (
    10	    Any,
    11	    Dict,
    12	    Hashable,
    13	    Mapping,
    14	    Optional,
    15	    Sequence,
    16	    Tuple,
    17	    TypeVar,
    18	    Union,
    19	)
    20	
    21	import numpy as np
    22	import pandas as pd
    23	
    24	import xarray as xr  # only for Dataset and DataArray
    25	
    26	from . import arithmetic, common, dtypes, duck_array_ops, indexing, nputils, ops, utils
    27	from .indexing import (
    28	    BasicIndexer,
    29	    OuterIndexer,
    30	    PandasIndexAdapter,
    31	    VectorizedIndexer,
    32	    as_indexable,
    33	)
    34	from .npcompat import IS_NEP18_ACTIVE
    35	from .options import _get_keep_attrs
    36	from .pycompat import cupy_array_type, dask_array_type, integer_types
    37	from .utils import (
    38	    OrderedSet,
    39	    _default,
    40	    decode_numpy_dict_values,
    41	    drop_dims_from_indexers,
    42	    either_dict_or_kwargs,
    43	    ensure_us_time_resolution,
    44	    infix_dims,
    45	)
    46	
    47	NON_NUMPY_SUPPORTED_ARRAY_TYPES = (
    48	    (indexing.ExplicitlyIndexed, pd.Index,) + dask_array_type + cupy_array_type
    49	)
    50	# https://github.com/python/mypy/issues/224
    51	BASIC_INDEXING_TYPES = integer_types + (slice,)  # type: ignore
    52	
    53	VariableType = TypeVar("VariableType", bound="Variable")
    54	"""Type annotation to be used when methods of Variable return self or a copy of self.
    55	When called from an instance of a subclass, e.g. IndexVariable, mypy identifies the
    56	output as an instance of the subclass.
    57	
    58	Usage::
    59	
    60	   class Variable:
    61	       def f(self: VariableType, ...) -> VariableType:
    62	           ...
    63	"""
    64	
    65	
    66	class MissingDimensionsError(ValueError):
    67	    """Error class used when we can't safely guess a dimension name.
    68	    """
    69	
    70	    # inherits from ValueError for backward compatibility
    71	    # TODO: move this to an xarray.exceptions module?
    72	
    73	
    74	def as_variable(obj, name=None) -> "Union[Variable, IndexVariable]":
    75	    """Convert an object into a Variable.
    76	
    77	    Parameters
    78	    ----------
    79	    obj : object
    80	        Object to convert into a Variable.
    81	
    82	        - If the object is already a Variable, return a shallow copy.
    83	        - Otherwise, if the object has 'dims' and 'data' attributes, convert
    84	          it into a new Variable.
    85	        - If all else fails, attempt to convert the object into a Variable by
    86	          unpacking it into the arguments for creating a new Variable.
    87	    name : str, optional
    88	        If provided:
    89	
    90	        - `obj` can be a 1D array, which is assumed to label coordinate values
    91	          along a dimension of this given name.
    92	        - Variables with name matching one of their dimensions are converted
    93	          into `IndexVariable` objects.
    94	
    95	    Returns
    96	    -------
    97	    var : Variable
    98	        The newly created variable.
    99	
   100	    """
```

---

## STEP 9

### RESPONSE
```
Let's look at more of the Variable class to see if it has attributes or methods related to units:
```

### ACTION
```
grep -n "units" /testbed/xarray/core/variable.py
```

---

## STEP 10

### RESPONSE
```
Let's check if there's any mention of units in the dataset.py file:
```

### ACTION
```
grep -n "units" /testbed/xarray/core/dataset.py
```

### OBSERVATION
```
4800:                                  'attrs': {'units':'s'}}},
```

---

## STEP 11

### RESPONSE
```
Let's check if there's any mention of units in the formatting.py file:
```

### ACTION
```
grep -n "units" /testbed/xarray/core/formatting.py
```

---

## STEP 12

### RESPONSE
```
Let's check if there's any mention of units in the attrs of variables:
```

### ACTION
```
grep -n "attrs" /testbed/xarray/core/variable.py | head -20
```

### OBSERVATION
```
35:from .options import _get_keep_attrs
117:                "(dims, data[, attrs, encoding]): "
294:    __slots__ = ("_dims", "_data", "_attrs", "_encoding")
296:    def __init__(self, dims, data, attrs=None, encoding=None, fastpath=False):
306:        attrs : dict_like or None, optional
318:        self._attrs = None
320:        if attrs is not None:
321:            self.attrs = attrs
412:        return normalize_token((type(self), self._dims, self.data, self._attrs))
438:            (array_func, array_args, self._dims, self._attrs, self._encoding),
445:            (array_func, array_args, self._dims, self._attrs, self._encoding),
449:    def _dask_finalize(results, array_func, array_args, dims, attrs, encoding):
454:        return Variable(dims, data, attrs=attrs, encoding=encoding)
468:            self.dims, self._data, self._attrs, encoding=self._encoding, fastpath=True
476:            self.dims, self._data, self._attrs, encoding=self._encoding, fastpath=True
487:        item = {"dims": self.dims, "attrs": decode_numpy_dict_values(self.attrs)}
725:        return type(self)(dims, data, self._attrs, self._encoding, fastpath=True)
799:    def attrs(self) -> Dict[Hashable, Any]:
802:        if self._attrs is None:
803:            self._attrs = {}
```

---

## STEP 13

### RESPONSE
```
Let's look at the attrs property in the Variable class:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/variable.py --view_range 798 810
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/variable.py:
   798	    @property
   799	    def attrs(self) -> Dict[Hashable, Any]:
   800	        """Dictionary of local attributes on this variable.
   801	        """
   802	        if self._attrs is None:
   803	            self._attrs = {}
   804	        return self._attrs
   805	
   806	    @attrs.setter
   807	    def attrs(self, value: Mapping[Hashable, Any]) -> None:
   808	        self._attrs = dict(value)
   809	
   810	    @property
```

---

## STEP 14

### RESPONSE
```
Now I understand the structure. The PR is asking to show units in the dataset overview. The units are stored in the `attrs` dictionary of each variable, and we need to modify the formatting code to display them.

Let's look at the `summarize_variable` function again, which is responsible for formatting variables in the dataset representation:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/formatting.py --view_range 271 291
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/formatting.py:
   271	def summarize_variable(
   272	    name: Hashable, var, col_width: int, marker: str = " ", max_width: int = None
   273	):
   274	    """Summarize a variable in one line, e.g., for the Dataset.__repr__."""
   275	    if max_width is None:
   276	        max_width_options = OPTIONS["display_width"]
   277	        if not isinstance(max_width_options, int):
   278	            raise TypeError(f"`max_width` value of `{max_width}` is not a valid int")
   279	        else:
   280	            max_width = max_width_options
   281	    first_col = pretty_print(f"  {marker} {name} ", col_width)
   282	    if var.dims:
   283	        dims_str = "({}) ".format(", ".join(map(str, var.dims)))
   284	    else:
   285	        dims_str = ""
   286	    front_str = f"{first_col}{dims_str}{var.dtype} "
   287	
   288	    values_width = max_width - len(front_str)
   289	    values_str = inline_variable_array_repr(var, values_width)
   290	
   291	    return front_str + values_str
```

---

## STEP 15

### RESPONSE
```
Based on my analysis, I've identified the necessary changes to meet the requirements in the PR description:

1. The main file that needs to be modified is `/testbed/xarray/core/formatting.py`.
2. Specifically, the `summarize_variable` function needs to be updated to include the units from the variable's attrs dictionary.
3. The change would involve modifying line 281 to include the units if they exist in the variable's attrs.

The change would look something like this:
```python
def summarize_variable(
    name: Hashable, var, col_width: int, marker: str = " ", max_width: int = None
):
    """Summarize a variable in one line, e.g., for the Dataset.__repr__."""
    if max_width is None:
        max_width_options = OPTIONS["display_width"]
        if not isinstance(max_width_options, int):
            raise TypeError(f"`max_width` value of `{max_width}` is not a valid int")
        else:
            max_width = max_width_options
    
    # Add units to the name if they exist in attrs
    display_name = name
    if "units" in var.attrs:
        display_name = f"{name}, in {var.attrs['units']}"
    
    first_col = pretty_print(f"  {marker} {display_name} ", col_width)
    if var.dims:
        dims_str = "({}) ".format(", ".join(map(str, var.dims)))
    else:
        dims_str = ""
    front_str = f"{first_col}{dims_str}{var.dtype} "

    values_width = max_width - len(front_str)
    values_str = inline_variable_array_repr(var, values_width)

    return front_str + values_str
```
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

## STEP 16

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/xarray/core/formatting.py b/xarray/core/formatting.py
--- a/xarray/core/formatting.py
+++ b/xarray/core/formatting.py
@@ -261,6 +261,8 @@ def inline_variable_array_repr(var, max_width):
         return inline_dask_repr(var.data)
     elif isinstance(var._data, sparse_array_type):
         return inline_sparse_repr(var.data)
+    elif hasattr(var._data, "_repr_inline_"):
+        return var._data._repr_inline_(max_width)
     elif hasattr(var._data, "__array_function__"):
         return maybe_truncate(repr(var._data).replace("\n", " "), max_width)
     else:

```

