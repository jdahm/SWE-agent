# TRAJECTORY ANALYSIS

## Instance ID: pydata__xarray-3364

## Problem Statement
```
Ignore missing variables when concatenating datasets?
Several users (@raj-kesavan, @richardotis, now myself) have wondered about how to concatenate xray Datasets with different variables.

With the current `xray.concat`, you need to awkwardly create dummy variables filled with `NaN` in datasets that don't have them (or drop mismatched variables entirely). Neither of these are great options -- `concat` should have an option (the default?) to take care of this for the user.

This would also be more consistent with `pd.concat`, which takes a more relaxed approach to matching dataframes with different variables (it does an outer join).


```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to find the relevant code.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | grep -v "test_" | sort
```

### OBSERVATION
```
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
/testbed/doc/examples/_code/weather_data_setup.py
/testbed/doc/gallery/plot_cartopy_facetgrid.py
/testbed/doc/gallery/plot_colorbar_center.py
/testbed/doc/gallery/plot_control_colorbar.py
/testbed/doc/gallery/plot_lines_from_2d.py
/testbed/doc/gallery/plot_rasterio.py
/testbed/doc/gallery/plot_rasterio_rgb.py
/testbed/setup.py
/testbed/versioneer.py
/testbed/xarray/__init__.py
/testbed/xarray/_version.py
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
Based on the PR description, we need to look at the code related to concatenating xarray Datasets. Let's first check the `xarray.concat` function and related code in the `xarray/core/concat.py` file:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import pandas as pd
     2 
     3 from . import dtypes, utils
     4 from .alignment import align
     5 from .merge import _VALID_COMPAT, unique_variable
     6 from .variable import IndexVariable, Variable, as_variable
     7 from .variable import concat as concat_vars
     8 
     9 
    10 def concat(
    11     objs,
    12     dim,
    13     data_vars="all",
    14     coords="different",
    15     compat="equals",
    16     positions=None,
    17     fill_value=dtypes.NA,
    18     join="outer",
    19 ):
    20 ... eliding lines 20-131 ...
   132 
   133 
   134 def _calc_concat_dim_coord(dim):
   135 ... eliding lines 135-155 ...
   156 
   157 
   158 def _calc_concat_over(datasets, dim, dim_names, data_vars, coords, compat):
   159 ... eliding lines 159-238 ...
   182 ... eliding lines 182-234 ...
   239 
   240 
   241 # determine dimensional coordinate names and a dict mapping name to DataArray
   242 def _parse_datasets(datasets):
   243 
   244 ... eliding lines 244-260 ...
   261 
   262 
   263 def _dataset_concat(
   264     datasets,
   265     dim,
   266     data_vars,
   267     coords,
   268     compat,
   269     positions,
   270     fill_value=dtypes.NA,
   271     join="outer",
   272 ):
   273 ... eliding lines 273-385 ...
   348 ... eliding lines 348-355 ...
   386 
   387 
   388 def _dataarray_concat(
   389     arrays,
   390     dim,
   391     data_vars,
   392     coords,
   393     compat,
   394     positions,
   395     fill_value=dtypes.NA,
   396     join="outer",
   397 ):
   398 ... eliding lines 398-426 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the main `concat` function first to understand its parameters and behavior:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 10 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
    10	def concat(
    11	    objs,
    12	    dim,
    13	    data_vars="all",
    14	    coords="different",
    15	    compat="equals",
    16	    positions=None,
    17	    fill_value=dtypes.NA,
    18	    join="outer",
    19	):
    20	    """Concatenate xarray objects along a new or existing dimension.
    21	
    22	    Parameters
    23	    ----------
    24	    objs : sequence of Dataset and DataArray objects
    25	        xarray objects to concatenate together. Each object is expected to
    26	        consist of variables and coordinates with matching shapes except for
    27	        along the concatenated dimension.
    28	    dim : str or DataArray or pandas.Index
    29	        Name of the dimension to concatenate along. This can either be a new
    30	        dimension name, in which case it is added along axis=0, or an existing
    31	        dimension name, in which case the location of the dimension is
    32	        unchanged. If dimension is provided as a DataArray or Index, its name
    33	        is used as the dimension to concatenate along and the values are added
    34	        as a coordinate.
    35	    data_vars : {'minimal', 'different', 'all' or list of str}, optional
    36	        These data variables will be concatenated together:
    37	          * 'minimal': Only data variables in which the dimension already
    38	            appears are included.
    39	          * 'different': Data variables which are not equal (ignoring
    40	            attributes) across all datasets are also concatenated (as well as
    41	            all for which dimension already appears). Beware: this option may
    42	            load the data payload of data variables into memory if they are not
    43	            already loaded.
    44	          * 'all': All data variables will be concatenated.
    45	          * list of str: The listed data variables will be concatenated, in
    46	            addition to the 'minimal' data variables.
    47	        If objects are DataArrays, data_vars must be 'all'.
    48	    coords : {'minimal', 'different', 'all' or list of str}, optional
    49	        These coordinate variables will be concatenated together:
    50	          * 'minimal': Only coordinates in which the dimension already appears
```

---

## STEP 4

### RESPONSE
```
Let's continue reading the function documentation:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 50 90
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
    50	          * 'minimal': Only coordinates in which the dimension already appears
    51	            are included.
    52	          * 'different': Coordinates which are not equal (ignoring attributes)
    53	            across all datasets are also concatenated (as well as all for which
    54	            dimension already appears). Beware: this option may load the data
    55	            payload of coordinate variables into memory if they are not already
    56	            loaded.
    57	          * 'all': All coordinate variables will be concatenated, except
    58	            those corresponding to other dimensions.
    59	          * list of str: The listed coordinate variables will be concatenated,
    60	            in addition to the 'minimal' coordinates.
    61	    compat : {'identical', 'equals', 'broadcast_equals', 'no_conflicts', 'override'}, optional
    62	        String indicating how to compare non-concatenated variables of the same name for
    63	        potential conflicts. This is passed down to merge.
    64	
    65	        - 'broadcast_equals': all values must be equal when variables are
    66	          broadcast against each other to ensure common dimensions.
    67	        - 'equals': all values and dimensions must be the same.
    68	        - 'identical': all values, dimensions and attributes must be the
    69	          same.
    70	        - 'no_conflicts': only values which are not null in both datasets
    71	          must be equal. The returned dataset then contains the combination
    72	          of all non-null values.
    73	        - 'override': skip comparing and pick variable from first dataset
    74	    positions : None or list of integer arrays, optional
    75	        List of integer arrays which specifies the integer positions to which
    76	        to assign each dataset along the concatenated dimension. If not
    77	        supplied, objects are concatenated in the provided order.
    78	    fill_value : scalar, optional
    79	        Value to use for newly missing values
    80	    join : {'outer', 'inner', 'left', 'right', 'exact'}, optional
    81	        String indicating how to combine differing indexes
    82	        (excluding dim) in objects
    83	
    84	        - 'outer': use the union of object indexes
    85	        - 'inner': use the intersection of object indexes
    86	        - 'left': use indexes from the first object with each dimension
    87	        - 'right': use indexes from the last object with each dimension
    88	        - 'exact': instead of aligning, raise `ValueError` when indexes to be
    89	          aligned are not equal
    90	        - 'override': if indexes are of same size, rewrite indexes to be
```

---

## STEP 5

### RESPONSE
```
Let's continue reading the rest of the function documentation:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 90 130
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
    90	        - 'override': if indexes are of same size, rewrite indexes to be
    91	          those of the first object with that dimension. Indexes for the same
    92	          dimension must have the same size in all objects.
    93	
    94	    indexers, mode, concat_over : deprecated
    95	
    96	    Returns
    97	    -------
    98	    concatenated : type of objs
    99	
   100	    See also
   101	    --------
   102	    merge
   103	    auto_combine
   104	    """
   105	    # TODO: add ignore_index arguments copied from pandas.concat
   106	    # TODO: support concatenating scalar coordinates even if the concatenated
   107	    # dimension already exists
   108	    from .dataset import Dataset
   109	    from .dataarray import DataArray
   110	
   111	    try:
   112	        first_obj, objs = utils.peek_at(objs)
   113	    except StopIteration:
   114	        raise ValueError("must supply at least one object to concatenate")
   115	
   116	    if compat not in _VALID_COMPAT:
   117	        raise ValueError(
   118	            "compat=%r invalid: must be 'broadcast_equals', 'equals', 'identical', 'no_conflicts' or 'override'"
   119	            % compat
   120	        )
   121	
   122	    if isinstance(first_obj, DataArray):
   123	        f = _dataarray_concat
   124	    elif isinstance(first_obj, Dataset):
   125	        f = _dataset_concat
   126	    else:
   127	        raise TypeError(
   128	            "can only concatenate xarray Dataset and DataArray "
   129	            "objects, got %s" % type(first_obj)
   130	        )
```

---

## STEP 6

### RESPONSE
```
Now let's look at the implementation of `_dataset_concat` which is the function that handles concatenation of Dataset objects:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 263 300
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
   263	def _dataset_concat(
   264	    datasets,
   265	    dim,
   266	    data_vars,
   267	    coords,
   268	    compat,
   269	    positions,
   270	    fill_value=dtypes.NA,
   271	    join="outer",
   272	):
   273	    """
   274	    Concatenate a sequence of datasets along a new or existing dimension
   275	    """
   276	    from .dataset import Dataset
   277	
   278	    dim, coord = _calc_concat_dim_coord(dim)
   279	    # Make sure we're working on a copy (we'll be loading variables)
   280	    datasets = [ds.copy() for ds in datasets]
   281	    datasets = align(
   282	        *datasets, join=join, copy=False, exclude=[dim], fill_value=fill_value
   283	    )
   284	
   285	    dim_coords, dims_sizes, coord_names, data_names = _parse_datasets(datasets)
   286	    dim_names = set(dim_coords)
   287	    unlabeled_dims = dim_names - coord_names
   288	
   289	    both_data_and_coords = coord_names & data_names
   290	    if both_data_and_coords:
   291	        raise ValueError(
   292	            "%r is a coordinate in some datasets but not others." % both_data_and_coords
   293	        )
   294	    # we don't want the concat dimension in the result dataset yet
   295	    dim_coords.pop(dim, None)
   296	    dims_sizes.pop(dim, None)
   297	
   298	    # case where concat dimension is a coordinate or data_var but not a dimension
   299	    if (dim in coord_names or dim in data_names) and dim not in dim_names:
   300	        datasets = [ds.expand_dims(dim) for ds in datasets]
```

---

## STEP 7

### RESPONSE
```
Let's continue reading the `_dataset_concat` function:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 300 350
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
   300	        datasets = [ds.expand_dims(dim) for ds in datasets]
   301	
   302	    # determine which variables to concatentate
   303	    concat_over, equals, concat_dim_lengths = _calc_concat_over(
   304	        datasets, dim, dim_names, data_vars, coords, compat
   305	    )
   306	
   307	    # determine which variables to merge, and then merge them according to compat
   308	    variables_to_merge = (coord_names | data_names) - concat_over - dim_names
   309	
   310	    result_vars = {}
   311	    if variables_to_merge:
   312	        to_merge = {var: [] for var in variables_to_merge}
   313	
   314	        for ds in datasets:
   315	            absent_merge_vars = variables_to_merge - set(ds.variables)
   316	            if absent_merge_vars:
   317	                raise ValueError(
   318	                    "variables %r are present in some datasets but not others. "
   319	                    % absent_merge_vars
   320	                )
   321	
   322	            for var in variables_to_merge:
   323	                to_merge[var].append(ds.variables[var])
   324	
   325	        for var in variables_to_merge:
   326	            result_vars[var] = unique_variable(
   327	                var, to_merge[var], compat=compat, equals=equals.get(var, None)
   328	            )
   329	    else:
   330	        result_vars = {}
   331	    result_vars.update(dim_coords)
   332	
   333	    # assign attrs and encoding from first dataset
   334	    result_attrs = datasets[0].attrs
   335	    result_encoding = datasets[0].encoding
   336	
   337	    # check that global attributes are fixed across all datasets if necessary
   338	    for ds in datasets[1:]:
   339	        if compat == "identical" and not utils.dict_equiv(ds.attrs, result_attrs):
   340	            raise ValueError("Dataset global attributes not equal.")
   341	
   342	    # we've already verified everything is consistent; now, calculate
   343	    # shared dimension sizes so we can expand the necessary variables
   344	    def ensure_common_dims(vars):
   345	        # ensure each variable with the given name shares the same
   346	        # dimensions and the same shape for all of them except along the
   347	        # concat dimension
   348	        common_dims = tuple(pd.unique([d for v in vars for d in v.dims]))
   349	        if dim not in common_dims:
   350	            common_dims = (dim,) + common_dims
```

---

## STEP 8

### RESPONSE
```
Let's continue reading the rest of the `_dataset_concat` function:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 350 400
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
   350	            common_dims = (dim,) + common_dims
   351	        for var, dim_len in zip(vars, concat_dim_lengths):
   352	            if var.dims != common_dims:
   353	                common_shape = tuple(dims_sizes.get(d, dim_len) for d in common_dims)
   354	                var = var.set_dims(common_dims, common_shape)
   355	            yield var
   356	
   357	    # stack up each variable to fill-out the dataset (in order)
   358	    # n.b. this loop preserves variable order, needed for groupby.
   359	    for k in datasets[0].variables:
   360	        if k in concat_over:
   361	            try:
   362	                vars = ensure_common_dims([ds.variables[k] for ds in datasets])
   363	            except KeyError:
   364	                raise ValueError("%r is not present in all datasets." % k)
   365	            combined = concat_vars(vars, dim, positions)
   366	            assert isinstance(combined, Variable)
   367	            result_vars[k] = combined
   368	
   369	    result = Dataset(result_vars, attrs=result_attrs)
   370	    absent_coord_names = coord_names - set(result.variables)
   371	    if absent_coord_names:
   372	        raise ValueError(
   373	            "Variables %r are coordinates in some datasets but not others."
   374	            % absent_coord_names
   375	        )
   376	    result = result.set_coords(coord_names)
   377	    result.encoding = result_encoding
   378	
   379	    result = result.drop(unlabeled_dims, errors="ignore")
   380	
   381	    if coord is not None:
   382	        # add concat dimension last to ensure that its in the final Dataset
   383	        result[coord.name] = coord
   384	
   385	    return result
   386	
   387	
   388	def _dataarray_concat(
   389	    arrays,
   390	    dim,
   391	    data_vars,
   392	    coords,
   393	    compat,
   394	    positions,
   395	    fill_value=dtypes.NA,
   396	    join="outer",
   397	):
   398	    arrays = list(arrays)
   399	
   400	    if data_vars != "all":
```

---

## STEP 9

### RESPONSE
```
Now let's look at the `_calc_concat_over` function which determines which variables to concatenate:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 158 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
   158	def _calc_concat_over(datasets, dim, dim_names, data_vars, coords, compat):
   159	    """
   160	    Determine which dataset variables need to be concatenated in the result,
   161	    """
   162	    # Return values
   163	    concat_over = set()
   164	    equals = {}
   165	
   166	    if dim in dim_names:
   167	        concat_over_existing_dim = True
   168	        concat_over.add(dim)
   169	    else:
   170	        concat_over_existing_dim = False
   171	
   172	    concat_dim_lengths = []
   173	    for ds in datasets:
   174	        if concat_over_existing_dim:
   175	            if dim not in ds.dims:
   176	                if dim in ds:
   177	                    ds = ds.set_coords(dim)
   178	        concat_over.update(k for k, v in ds.variables.items() if dim in v.dims)
   179	        concat_dim_lengths.append(ds.dims.get(dim, 1))
   180	
   181	    def process_subset_opt(opt, subset):
   182	        if isinstance(opt, str):
   183	            if opt == "different":
   184	                if compat == "override":
   185	                    raise ValueError(
   186	                        "Cannot specify both %s='different' and compat='override'."
   187	                        % subset
   188	                    )
   189	                # all nonindexes that are not the same in each dataset
   190	                for k in getattr(datasets[0], subset):
   191	                    if k not in concat_over:
   192	                        # Compare the variable of all datasets vs. the one
   193	                        # of the first dataset. Perform the minimum amount of
   194	                        # loads in order to avoid multiple loads from disk
   195	                        # while keeping the RAM footprint low.
   196	                        v_lhs = datasets[0].variables[k].load()
   197	                        # We'll need to know later on if variables are equal.
   198	                        computed = []
   199	                        for ds_rhs in datasets[1:]:
   200	                            v_rhs = ds_rhs.variables[k].compute()
```

---

## STEP 10

### RESPONSE
```
Let's continue reading the `_calc_concat_over` function:
```

### ACTION
```
str_replace_editor view /testbed/xarray/core/concat.py  --view_range 200 240
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/xarray/core/concat.py:
   200	                            v_rhs = ds_rhs.variables[k].compute()
   201	                            computed.append(v_rhs)
   202	                            if not getattr(v_lhs, compat)(v_rhs):
   203	                                concat_over.add(k)
   204	                                equals[k] = False
   205	                                # computed variables are not to be re-computed
   206	                                # again in the future
   207	                                for ds, v in zip(datasets[1:], computed):
   208	                                    ds.variables[k].data = v.data
   209	                                break
   210	                        else:
   211	                            equals[k] = True
   212	
   213	            elif opt == "all":
   214	                concat_over.update(
   215	                    set(getattr(datasets[0], subset)) - set(datasets[0].dims)
   216	                )
   217	            elif opt == "minimal":
   218	                pass
   219	            else:
   220	                raise ValueError("unexpected value for %s: %s" % (subset, opt))
   221	        else:
   222	            invalid_vars = [k for k in opt if k not in getattr(datasets[0], subset)]
   223	            if invalid_vars:
   224	                if subset == "coords":
   225	                    raise ValueError(
   226	                        "some variables in coords are not coordinates on "
   227	                        "the first dataset: %s" % (invalid_vars,)
   228	                    )
   229	                else:
   230	                    raise ValueError(
   231	                        "some variables in data_vars are not data variables "
   232	                        "on the first dataset: %s" % (invalid_vars,)
   233	                    )
   234	            concat_over.update(opt)
   235	
   236	    process_subset_opt(data_vars, "data_vars")
   237	    process_subset_opt(coords, "coords")
   238	    return concat_over, equals, concat_dim_lengths
   239	
   240
```

---

## STEP 11

### RESPONSE
```
Now, let's look at the issue described in the PR. The problem is that when concatenating datasets with different variables, the current implementation requires all variables to be present in all datasets, or they need to be manually added with NaN values.

Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text 'import xarray as xr
import numpy as np

# Create two datasets with different variables
ds1 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
        "pressure": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
    },
    coords={
        "time": np.array([1, 2, 3]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

ds2 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
        "humidity": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Different variable
    },
    coords={
        "time": np.array([4, 5]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

print("Dataset 1:")
print(ds1)
print("\nDataset 2:")
print(ds2)

try:
    # Try to concatenate the datasets along the time dimension
    print("\nAttempting to concatenate datasets...")
    combined = xr.concat([ds1, ds2], dim="time")
    print("\nCombined dataset:")
    print(combined)
except Exception as e:
    print(f"\nError: {e}")

# Show how it currently needs to be done manually
print("\nWorkaround 1: Adding missing variables with NaN values")
ds1_with_humidity = ds1.copy()
ds1_with_humidity["humidity"] = xr.full_like(ds1["temperature"], np.nan)

ds2_with_pressure = ds2.copy()
ds2_with_pressure["pressure"] = xr.full_like(ds2["temperature"], np.nan)

combined_manual = xr.concat([ds1_with_humidity, ds2_with_pressure], dim="time")
print(combined_manual)

# Another workaround is to drop the mismatched variables
print("\nWorkaround 2: Dropping mismatched variables")
combined_drop = xr.concat([ds1[["temperature"]], ds2[["temperature"]]], dim="time")
print(combined_drop)

print("\nDesired behavior: Automatically handle missing variables (like pandas)")
# This is what we want to implement'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 12

### RESPONSE
```
Let's run the script to see the current behavior:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
/testbed/xarray/plot/plot.py:291: SyntaxWarning: "is" with a literal. Did you mean "=="?
  if args is ():
Dataset 1:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 3)
Coordinates:
  * time         (time) int64 1 2 3
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.7259 0.91 0.6789 ... 0.4644 0.7952
    pressure     (time, lat, lon) float64 0.2972 0.02268 0.417 ... 0.3863 0.3749

Dataset 2:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 2)
Coordinates:
  * time         (time) int64 4 5
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.3924 0.209 0.7896 ... 0.1044 0.2061
    humidity     (time, lat, lon) float64 0.7538 0.9237 0.6322 ... 0.378 0.5513

Attempting to concatenate datasets...

Error: 'pressure' is not present in all datasets.

Workaround 1: Adding missing variables with NaN values
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 4 5
Data variables:
    temperature  (time, lat, lon) float64 0.7259 0.91 0.6789 ... 0.1044 0.2061
    pressure     (time, lat, lon) float64 0.2972 0.02268 0.417 ... nan nan nan
    humidity     (time, lat, lon) float64 nan nan nan ... 0.3759 0.378 0.5513

Workaround 2: Dropping mismatched variables
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 4 5
Data variables:
    temperature  (time, lat, lon) float64 0.7259 0.91 0.6789 ... 0.1044 0.2061

Desired behavior: Automatically handle missing variables (like pandas)
```

---

## STEP 13

### RESPONSE
```
Now I understand the issue. The current implementation raises an error when trying to concatenate datasets with different variables. The PR description suggests adding an option to handle this automatically, similar to how pandas does it.

Let's look at the specific part of the code that's causing the error. In the `_dataset_concat` function, around line 360-367, there's a check that raises an error if a variable is not present in all datasets:

```python
for k in datasets[0].variables:
    if k in concat_over:
        try:
            vars = ensure_common_dims([ds.variables[k] for ds in datasets])
        except KeyError:
            raise ValueError("%r is not present in all datasets." % k)
        combined = concat_vars(vars, dim, positions)
        assert isinstance(combined, Variable)
        result_vars[k] = combined
```

Let's modify the code to add a new parameter `join_variables` that will control how to handle variables that are not present in all datasets. We'll add this parameter to both the main `concat` function and the `_dataset_concat` function.

Here's my implementation plan:

1. Add a new parameter `join_variables` to the `concat` function with default value "error" (to maintain backward compatibility)
2. Pass this parameter to `_dataset_concat`
3. Modify the `_dataset_concat` function to handle missing variables according to the `join_variables` parameter
4. Update the docstring to document the new parameter

Let's start with the changes:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str 'def concat(
    objs,
    dim,
    data_vars="all",
    coords="different",
    compat="equals",
    positions=None,
    fill_value=dtypes.NA,
    join="outer",
):
    """Concatenate xarray objects along a new or existing dimension.

    Parameters
    ----------
    objs : sequence of Dataset and DataArray objects
        xarray objects to concatenate together. Each object is expected to
        consist of variables and coordinates with matching shapes except for
        along the concatenated dimension.
    dim : str or DataArray or pandas.Index
        Name of the dimension to concatenate along. This can either be a new
        dimension name, in which case it is added along axis=0, or an existing
        dimension name, in which case the location of the dimension is
        unchanged. If dimension is provided as a DataArray or Index, its name
        is used as the dimension to concatenate along and the values are added
        as a coordinate.
    data_vars : {'"'"'minimal'"'"', '"'"'different'"'"', '"'"'all'"'"' or list of str}, optional
        These data variables will be concatenated together:
          * '"'"'minimal'"'"': Only data variables in which the dimension already
            appears are included.
          * '"'"'different'"'"': Data variables which are not equal (ignoring
            attributes) across all datasets are also concatenated (as well as
            all for which dimension already appears). Beware: this option may
            load the data payload of data variables into memory if they are not
            already loaded.
          * '"'"'all'"'"': All data variables will be concatenated.
          * list of str: The listed data variables will be concatenated, in
            addition to the '"'"'minimal'"'"' data variables.
        If objects are DataArrays, data_vars must be '"'"'all'"'"'.
    coords : {'"'"'minimal'"'"', '"'"'different'"'"', '"'"'all'"'"' or list of str}, optional
        These coordinate variables will be concatenated together:
          * '"'"'minimal'"'"': Only coordinates in which the dimension already appears
            are included.
          * '"'"'different'"'"': Coordinates which are not equal (ignoring attributes)
            across all datasets are also concatenated (as well as all for which
            dimension already appears). Beware: this option may load the data
            payload of coordinate variables into memory if they are not already
            loaded.
          * '"'"'all'"'"': All coordinate variables will be concatenated, except
            those corresponding to other dimensions.
          * list of str: The listed coordinate variables will be concatenated,
            in addition to the '"'"'minimal'"'"' coordinates.
    compat : {'"'"'identical'"'"', '"'"'equals'"'"', '"'"'broadcast_equals'"'"', '"'"'no_conflicts'"'"', '"'"'override'"'"'}, optional
        String indicating how to compare non-concatenated variables of the same name for
        potential conflicts. This is passed down to merge.

        - '"'"'broadcast_equals'"'"': all values must be equal when variables are
          broadcast against each other to ensure common dimensions.
        - '"'"'equals'"'"': all values and dimensions must be the same.
        - '"'"'identical'"'"': all values, dimensions and attributes must be the
          same.
        - '"'"'no_conflicts'"'"': only values which are not null in both datasets
          must be equal. The returned dataset then contains the combination
          of all non-null values.
        - '"'"'override'"'"': skip comparing and pick variable from first dataset
    positions : None or list of integer arrays, optional
        List of integer arrays which specifies the integer positions to which
        to assign each dataset along the concatenated dimension. If not
        supplied, objects are concatenated in the provided order.
    fill_value : scalar, optional
        Value to use for newly missing values
    join : {'"'"'outer'"'"', '"'"'inner'"'"', '"'"'left'"'"', '"'"'right'"'"', '"'"'exact'"'"'}, optional
        String indicating how to combine differing indexes
        (excluding dim) in objects

        - '"'"'outer'"'"': use the union of object indexes
        - '"'"'inner'"'"': use the intersection of object indexes
        - '"'"'left'"'"': use indexes from the first object with each dimension
        - '"'"'right'"'"': use indexes from the last object with each dimension
        - '"'"'exact'"'"': instead of aligning, raise `ValueError` when indexes to be
          aligned are not equal
        - '"'"'override'"'"': if indexes are of same size, rewrite indexes to be
          those of the first object with that dimension. Indexes for the same
          dimension must have the same size in all objects.

    indexers, mode, concat_over : deprecated

    Returns
    -------
    concatenated : type of objs

    See also
    --------
    merge
    auto_combine
    """' --new_str 'def concat(
    objs,
    dim,
    data_vars="all",
    coords="different",
    compat="equals",
    positions=None,
    fill_value=dtypes.NA,
    join="outer",
    join_variables="error",
):
    """Concatenate xarray objects along a new or existing dimension.

    Parameters
    ----------
    objs : sequence of Dataset and DataArray objects
        xarray objects to concatenate together. Each object is expected to
        consist of variables and coordinates with matching shapes except for
        along the concatenated dimension.
    dim : str or DataArray or pandas.Index
        Name of the dimension to concatenate along. This can either be a new
        dimension name, in which case it is added along axis=0, or an existing
        dimension name, in which case the location of the dimension is
        unchanged. If dimension is provided as a DataArray or Index, its name
        is used as the dimension to concatenate along and the values are added
        as a coordinate.
    data_vars : {'"'"'minimal'"'"', '"'"'different'"'"', '"'"'all'"'"' or list of str}, optional
        These data variables will be concatenated together:
          * '"'"'minimal'"'"': Only data variables in which the dimension already
            appears are included.
          * '"'"'different'"'"': Data variables which are not equal (ignoring
            attributes) across all datasets are also concatenated (as well as
            all for which dimension already appears). Beware: this option may
            load the data payload of data variables into memory if they are not
            already loaded.
          * '"'"'all'"'"': All data variables will be concatenated.
          * list of str: The listed data variables will be concatenated, in
            addition to the '"'"'minimal'"'"' data variables.
        If objects are DataArrays, data_vars must be '"'"'all'"'"'.
    coords : {'"'"'minimal'"'"', '"'"'different'"'"', '"'"'all'"'"' or list of str}, optional
        These coordinate variables will be concatenated together:
          * '"'"'minimal'"'"': Only coordinates in which the dimension already appears
            are included.
          * '"'"'different'"'"': Coordinates which are not equal (ignoring attributes)
            across all datasets are also concatenated (as well as all for which
            dimension already appears). Beware: this option may load the data
            payload of coordinate variables into memory if they are not already
            loaded.
          * '"'"'all'"'"': All coordinate variables will be concatenated, except
            those corresponding to other dimensions.
          * list of str: The listed coordinate variables will be concatenated,
            in addition to the '"'"'minimal'"'"' coordinates.
    compat : {'"'"'identical'"'"', '"'"'equals'"'"', '"'"'broadcast_equals'"'"', '"'"'no_conflicts'"'"', '"'"'override'"'"'}, optional
        String indicating how to compare non-concatenated variables of the same name for
        potential conflicts. This is passed down to merge.

        - '"'"'broadcast_equals'"'"': all values must be equal when variables are
          broadcast against each other to ensure common dimensions.
        - '"'"'equals'"'"': all values and dimensions must be the same.
        - '"'"'identical'"'"': all values, dimensions and attributes must be the
          same.
        - '"'"'no_conflicts'"'"': only values which are not null in both datasets
          must be equal. The returned dataset then contains the combination
          of all non-null values.
        - '"'"'override'"'"': skip comparing and pick variable from first dataset
    positions : None or list of integer arrays, optional
        List of integer arrays which specifies the integer positions to which
        to assign each dataset along the concatenated dimension. If not
        supplied, objects are concatenated in the provided order.
    fill_value : scalar, optional
        Value to use for newly missing values
    join : {'"'"'outer'"'"', '"'"'inner'"'"', '"'"'left'"'"', '"'"'right'"'"', '"'"'exact'"'"'}, optional
        String indicating how to combine differing indexes
        (excluding dim) in objects

        - '"'"'outer'"'"': use the union of object indexes
        - '"'"'inner'"'"': use the intersection of object indexes
        - '"'"'left'"'"': use indexes from the first object with each dimension
        - '"'"'right'"'"': use indexes from the last object with each dimension
        - '"'"'exact'"'"': instead of aligning, raise `ValueError` when indexes to be
          aligned are not equal
        - '"'"'override'"'"': if indexes are of same size, rewrite indexes to be
          those of the first object with that dimension. Indexes for the same
          dimension must have the same size in all objects.
    join_variables : {'"'"'error'"'"', '"'"'outer'"'"'}, optional
        String indicating how to handle variables that are not present in all
        datasets being concatenated:

        - '"'"'error'"'"': raise an error if variables are missing in any datasets (default)
        - '"'"'outer'"'"': create variables in the result dataset for the union of all
          variables in the input datasets. For datasets in which the variable is
          not present, the variable will be filled with NaN values.

    indexers, mode, concat_over : deprecated

    Returns
    -------
    concatenated : type of objs

    See also
    --------
    merge
    auto_combine
    """'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
     5	from .merge import _VALID_COMPAT, unique_variable
     6	from .variable import IndexVariable, Variable, as_variable
     7	from .variable import concat as concat_vars
     8	
     9	
    10	def concat(
    11	    objs,
    12	    dim,
    13	    data_vars="all",
    14	    coords="different",
    15	    compat="equals",
    16	    positions=None,
    17	    fill_value=dtypes.NA,
    18	    join="outer",
    19	    join_variables="error",
    20	):
    21	    """Concatenate xarray objects along a new or existing dimension.
    22	
    23	    Parameters
    24	    ----------
    25	    objs : sequence of Dataset and DataArray objects
    26	        xarray objects to concatenate together. Each object is expected to
    27	        consist of variables and coordinates with matching shapes except for
    28	        along the concatenated dimension.
    29	    dim : str or DataArray or pandas.Index
    30	        Name of the dimension to concatenate along. This can either be a new
    31	        dimension name, in which case it is added along axis=0, or an existing
    32	        dimension name, in which case the location of the dimension is
    33	        unchanged. If dimension is provided as a DataArray or Index, its name
    34	        is used as the dimension to concatenate along and the values are added
    35	        as a coordinate.
    36	    data_vars : {'minimal', 'different', 'all' or list of str}, optional
    37	        These data variables will be concatenated together:
    38	          * 'minimal': Only data variables in which the dimension already
    39	            appears are included.
    40	          * 'different': Data variables which are not equal (ignoring
    41	            attributes) across all datasets are also concatenated (as well as
    42	            all for which dimension already appears). Beware: this option may
    43	            load the data payload of data variables into memory if they are not
    44	            already loaded.
    45	          * 'all': All data variables will be concatenated.
    46	          * list of str: The listed data variables will be concatenated, in
    47	            addition to the 'minimal' data variables.
    48	        If objects are DataArrays, data_vars must be 'all'.
    49	    coords : {'minimal', 'different', 'all' or list of str}, optional
    50	        These coordinate variables will be concatenated together:
    51	          * 'minimal': Only coordinates in which the dimension already appears
    52	            are included.
    53	          * 'different': Coordinates which are not equal (ignoring attributes)
    54	            across all datasets are also concatenated (as well as all for which
    55	            dimension already appears). Beware: this option may load the data
    56	            payload of coordinate variables into memory if they are not already
    57	            loaded.
    58	          * 'all': All coordinate variables will be concatenated, except
    59	            those corresponding to other dimensions.
    60	          * list of str: The listed coordinate variables will be concatenated,
    61	            in addition to the 'minimal' coordinates.
    62	    compat : {'identical', 'equals', 'broadcast_equals', 'no_conflicts', 'override'}, optional
    63	        String indicating how to compare non-concatenated variables of the same name for
    64	        potential conflicts. This is passed down to merge.
    65	
    66	        - 'broadcast_equals': all values must be equal when variables are
    67	          broadcast against each other to ensure common dimensions.
    68	        - 'equals': all values and dimensions must be the same.
    69	        - 'identical': all values, dimensions and attributes must be the
    70	          same.
    71	        - 'no_conflicts': only values which are not null in both datasets
    72	          must be equal. The returned dataset then contains the combination
    73	          of all non-null values.
    74	        - 'override': skip comparing and pick variable from first dataset
    75	    positions : None or list of integer arrays, optional
    76	        List of integer arrays which specifies the integer positions to which
    77	        to assign each dataset along the concatenated dimension. If not
    78	        supplied, objects are concatenated in the provided order.
    79	    fill_value : scalar, optional
    80	        Value to use for newly missing values
    81	    join : {'outer', 'inner', 'left', 'right', 'exact'}, optional
    82	        String indicating how to combine differing indexes
    83	        (excluding dim) in objects
    84	
    85	        - 'outer': use the union of object indexes
    86	        - 'inner': use the intersection of object indexes
    87	        - 'left': use indexes from the first object with each dimension
    88	        - 'right': use indexes from the last object with each dimension
    89	        - 'exact': instead of aligning, raise `ValueError` when indexes to be
    90	          aligned are not equal
    91	        - 'override': if indexes are of same size, rewrite indexes to be
    92	          those of the first object with that dimension. Indexes for the same
    93	          dimension must have the same size in all objects.
    94	    join_variables : {'error', 'outer'}, optional
    95	        String indicating how to handle variables that are not present in all
    96	        datasets being concatenated:
    97	
    98	        - 'error': raise an error if variables are missing in any datasets (default)
    99	        - 'outer': create variables in the result dataset for the union of all
   100	          variables in the input datasets. For datasets in which the variable is
   101	          not present, the variable will be filled with NaN values.
   102	
   103	    indexers, mode, concat_over : deprecated
   104	
   105	    Returns
   106	    -------
   107	    concatenated : type of objs
   108	
   109	    See also
   110	    --------
   111	    merge
   112	    auto_combine
   113	    """
   114	    # TODO: add ignore_index arguments copied from pandas.concat
   115	    # TODO: support concatenating scalar coordinates even if the concatenated
   116	    # dimension already exists
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 14

### RESPONSE
```
Now, let's update the `concat` function to pass the new parameter to the appropriate function:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '    if isinstance(first_obj, DataArray):
        f = _dataarray_concat
    elif isinstance(first_obj, Dataset):
        f = _dataset_concat
    else:
        raise TypeError(
            "can only concatenate xarray Dataset and DataArray "
            "objects, got %s" % type(first_obj)
        )' --new_str '    if isinstance(first_obj, DataArray):
        f = _dataarray_concat
    elif isinstance(first_obj, Dataset):
        f = _dataset_concat
    else:
        raise TypeError(
            "can only concatenate xarray Dataset and DataArray "
            "objects, got %s" % type(first_obj)
        )
        
    if join_variables not in ["error", "outer"]:
        raise ValueError(
            "join_variables=%r invalid: must be '"'"'error'"'"' or '"'"'outer'"'"'" % join_variables
        )'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   126	        raise ValueError(
   127	            "compat=%r invalid: must be 'broadcast_equals', 'equals', 'identical', 'no_conflicts' or 'override'"
   128	            % compat
   129	        )
   130	
   131	    if isinstance(first_obj, DataArray):
   132	        f = _dataarray_concat
   133	    elif isinstance(first_obj, Dataset):
   134	        f = _dataset_concat
   135	    else:
   136	        raise TypeError(
   137	            "can only concatenate xarray Dataset and DataArray "
   138	            "objects, got %s" % type(first_obj)
   139	        )
   140	        
   141	    if join_variables not in ["error", "outer"]:
   142	        raise ValueError(
   143	            "join_variables=%r invalid: must be 'error' or 'outer'" % join_variables
   144	        )
   145	    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join)
   146	
   147	
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 15

### RESPONSE
```
Now, let's update the function call to pass the `join_variables` parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join)' --new_str '    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join, join_variables)'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   140	        
   141	    if join_variables not in ["error", "outer"]:
   142	        raise ValueError(
   143	            "join_variables=%r invalid: must be 'error' or 'outer'" % join_variables
   144	        )
   145	    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join, join_variables)
   146	
   147	
   148	def _calc_concat_dim_coord(dim):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 16

### RESPONSE
```
Now, let's update the `_dataset_concat` function to accept and use the new parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str 'def _dataset_concat(
    datasets,
    dim,
    data_vars,
    coords,
    compat,
    positions,
    fill_value=dtypes.NA,
    join="outer",
):
    """
    Concatenate a sequence of datasets along a new or existing dimension
    """' --new_str 'def _dataset_concat(
    datasets,
    dim,
    data_vars,
    coords,
    compat,
    positions,
    fill_value=dtypes.NA,
    join="outer",
    join_variables="error",
):
    """
    Concatenate a sequence of datasets along a new or existing dimension
    """'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   272	        dims = dims | set(ds.dims)
   273	
   274	    return dim_coords, dims_sizes, all_coord_names, data_vars
   275	
   276	
   277	def _dataset_concat(
   278	    datasets,
   279	    dim,
   280	    data_vars,
   281	    coords,
   282	    compat,
   283	    positions,
   284	    fill_value=dtypes.NA,
   285	    join="outer",
   286	    join_variables="error",
   287	):
   288	    """
   289	    Concatenate a sequence of datasets along a new or existing dimension
   290	    """
   291	    from .dataset import Dataset
   292	
   293	    dim, coord = _calc_concat_dim_coord(dim)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 17

### RESPONSE
```
Now, let's update the `_dataarray_concat` function to accept the new parameter (even though we won't use it there, we need to maintain the same function signature):
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str 'def _dataarray_concat(
    arrays,
    dim,
    data_vars,
    coords,
    compat,
    positions,
    fill_value=dtypes.NA,
    join="outer",
):' --new_str 'def _dataarray_concat(
    arrays,
    dim,
    data_vars,
    coords,
    compat,
    positions,
    fill_value=dtypes.NA,
    join="outer",
    join_variables="error",
):'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   398	        result[coord.name] = coord
   399	
   400	    return result
   401	
   402	
   403	def _dataarray_concat(
   404	    arrays,
   405	    dim,
   406	    data_vars,
   407	    coords,
   408	    compat,
   409	    positions,
   410	    fill_value=dtypes.NA,
   411	    join="outer",
   412	    join_variables="error",
   413	):
   414	    arrays = list(arrays)
   415	
   416	    if data_vars != "all":
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 18

### RESPONSE
```
Now, let's modify the core part of the `_dataset_concat` function to handle missing variables according to the `join_variables` parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '    # stack up each variable to fill-out the dataset (in order)
    # n.b. this loop preserves variable order, needed for groupby.
    for k in datasets[0].variables:
        if k in concat_over:
            try:
                vars = ensure_common_dims([ds.variables[k] for ds in datasets])
            except KeyError:
                raise ValueError("%r is not present in all datasets." % k)
            combined = concat_vars(vars, dim, positions)
            assert isinstance(combined, Variable)
            result_vars[k] = combined' --new_str '    # stack up each variable to fill-out the dataset (in order)
    # n.b. this loop preserves variable order, needed for groupby.
    
    # Get the union of all variables if using '"'"'outer'"'"' join_variables
    if join_variables == "outer":
        # Find all variables that need to be concatenated across all datasets
        all_concat_vars = set()
        for ds in datasets:
            all_concat_vars.update(k for k in ds.variables if k in concat_over)
        
        # Process each variable
        for k in all_concat_vars:
            # Create a list to hold variables from each dataset
            var_list = []
            for ds in datasets:
                if k in ds.variables:
                    # If the variable exists in this dataset, use it
                    var_list.append(ds.variables[k])
                else:
                    # If the variable doesn'"'"'t exist, create a placeholder with NaN values
                    # First, find a dataset that has this variable to use as a template
                    template_ds = next(ds for ds in datasets if k in ds.variables)
                    template_var = template_ds.variables[k]
                    
                    # Create dimensions for the new variable
                    # We need to handle the concat dimension specially
                    dims = list(template_var.dims)
                    shape = list(template_var.shape)
                    
                    # Adjust shape for the concat dimension
                    if dim in dims:
                        dim_index = dims.index(dim)
                        # Use the length of the concat dimension for this dataset
                        if dim in ds.dims:
                            shape[dim_index] = ds.dims[dim]
                        else:
                            # If the dimension doesn'"'"'t exist in this dataset, use 1
                            shape[dim_index] = 1
                    
                    # Create a new variable filled with NaN values
                    from .variable import Variable
                    import numpy as np
                    
                    # Create the placeholder variable with the same attributes
                    placeholder = Variable(
                        dims=dims,
                        data=np.full(shape, fill_value, dtype=template_var.dtype),
                        attrs=template_var.attrs.copy()
                    )
                    var_list.append(placeholder)
            
            # Ensure common dimensions and concatenate
            vars = ensure_common_dims(var_list)
            combined = concat_vars(vars, dim, positions)
            assert isinstance(combined, Variable)
            result_vars[k] = combined
    else:
        # Original behavior - error if variable is missing in any dataset
        for k in datasets[0].variables:
            if k in concat_over:
                try:
                    vars = ensure_common_dims([ds.variables[k] for ds in datasets])
                except KeyError:
                    raise ValueError("%r is not present in all datasets." % k)
                combined = concat_vars(vars, dim, positions)
                assert isinstance(combined, Variable)
                result_vars[k] = combined'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   367	            if var.dims != common_dims:
   368	                common_shape = tuple(dims_sizes.get(d, dim_len) for d in common_dims)
   369	                var = var.set_dims(common_dims, common_shape)
   370	            yield var
   371	
   372	    # stack up each variable to fill-out the dataset (in order)
   373	    # n.b. this loop preserves variable order, needed for groupby.
   374	    
   375	    # Get the union of all variables if using 'outer' join_variables
   376	    if join_variables == "outer":
   377	        # Find all variables that need to be concatenated across all datasets
   378	        all_concat_vars = set()
   379	        for ds in datasets:
   380	            all_concat_vars.update(k for k in ds.variables if k in concat_over)
   381	        
   382	        # Process each variable
   383	        for k in all_concat_vars:
   384	            # Create a list to hold variables from each dataset
   385	            var_list = []
   386	            for ds in datasets:
   387	                if k in ds.variables:
   388	                    # If the variable exists in this dataset, use it
   389	                    var_list.append(ds.variables[k])
   390	                else:
   391	                    # If the variable doesn't exist, create a placeholder with NaN values
   392	                    # First, find a dataset that has this variable to use as a template
   393	                    template_ds = next(ds for ds in datasets if k in ds.variables)
   394	                    template_var = template_ds.variables[k]
   395	                    
   396	                    # Create dimensions for the new variable
   397	                    # We need to handle the concat dimension specially
   398	                    dims = list(template_var.dims)
   399	                    shape = list(template_var.shape)
   400	                    
   401	                    # Adjust shape for the concat dimension
   402	                    if dim in dims:
   403	                        dim_index = dims.index(dim)
   404	                        # Use the length of the concat dimension for this dataset
   405	                        if dim in ds.dims:
   406	                            shape[dim_index] = ds.dims[dim]
   407	                        else:
   408	                            # If the dimension doesn't exist in this dataset, use 1
   409	                            shape[dim_index] = 1
   410	                    
   411	                    # Create a new variable filled with NaN values
   412	                    from .variable import Variable
   413	                    import numpy as np
   414	                    
   415	                    # Create the placeholder variable with the same attributes
   416	                    placeholder = Variable(
   417	                        dims=dims,
   418	                        data=np.full(shape, fill_value, dtype=template_var.dtype),
   419	                        attrs=template_var.attrs.copy()
   420	                    )
   421	                    var_list.append(placeholder)
   422	            
   423	            # Ensure common dimensions and concatenate
   424	            vars = ensure_common_dims(var_list)
   425	            combined = concat_vars(vars, dim, positions)
   426	            assert isinstance(combined, Variable)
   427	            result_vars[k] = combined
   428	    else:
   429	        # Original behavior - error if variable is missing in any dataset
   430	        for k in datasets[0].variables:
   431	            if k in concat_over:
   432	                try:
   433	                    vars = ensure_common_dims([ds.variables[k] for ds in datasets])
   434	                except KeyError:
   435	                    raise ValueError("%r is not present in all datasets." % k)
   436	                combined = concat_vars(vars, dim, positions)
   437	                assert isinstance(combined, Variable)
   438	                result_vars[k] = combined
   439	
   440	    result = Dataset(result_vars, attrs=result_attrs)
   441	    absent_coord_names = coord_names - set(result.variables)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 19

### RESPONSE
```
Now let's create a test script to verify our changes:
```

### ACTION
```
str_replace_editor create /testbed/test_join_variables.py --file_text 'import xarray as xr
import numpy as np

# Create two datasets with different variables
ds1 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
        "pressure": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
    },
    coords={
        "time": np.array([1, 2, 3]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

ds2 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
        "humidity": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Different variable
    },
    coords={
        "time": np.array([4, 5]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

print("Dataset 1:")
print(ds1)
print("\nDataset 2:")
print(ds2)

# Test 1: Default behavior (should raise an error)
print("\nTest 1: Default behavior (should raise an error)")
try:
    combined = xr.concat([ds1, ds2], dim="time")
    print("Unexpected success! This should have failed.")
except ValueError as e:
    print(f"Expected error: {e}")

# Test 2: Using join_variables='"'"'outer'"'"' (should work)
print("\nTest 2: Using join_variables='"'"'outer'"'"'")
try:
    combined = xr.concat([ds1, ds2], dim="time", join_variables="outer")
    print("Success! Combined dataset:")
    print(combined)
except Exception as e:
    print(f"Unexpected error: {e}")

# Test 3: Edge case - more than two datasets with different variables
print("\nTest 3: Edge case - more than two datasets with different variables")
ds3 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
        "wind_speed": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Another different variable
    },
    coords={
        "time": np.array([6, 7]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

try:
    combined = xr.concat([ds1, ds2, ds3], dim="time", join_variables="outer")
    print("Success! Combined dataset with three inputs:")
    print(combined)
except Exception as e:
    print(f"Unexpected error: {e}")

# Test 4: Edge case - dataset with a variable that has different dimensions
print("\nTest 4: Edge case - dataset with a variable that has different dimensions")
ds4 = xr.Dataset(
    data_vars={
        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
        "altitude": (["lat", "lon"], np.random.rand(2, 2)),  # No time dimension
    },
    coords={
        "time": np.array([8, 9]),
        "lat": np.array([10, 20]),
        "lon": np.array([100, 110]),
    },
)

try:
    combined = xr.concat([ds1, ds4], dim="time", join_variables="outer")
    print("Success! Combined dataset with different dimensions:")
    print(combined)
except Exception as e:
    print(f"Unexpected error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_join_variables.py
```

---

## STEP 20

### RESPONSE
```
Let's run the test script to see if our changes work:
```

### ACTION
```
cd /testbed && python test_join_variables.py
```

### OBSERVATION
```
ERROR:
  Dataset 1:
  <xarray.Dataset>
  Dimensions:      (lat: 2, lon: 2, time: 3)
  Coordinates:
    * time         (time) int64 1 2 3
    * lat          (lat) int64 10 20
    * lon          (lon) int64 100 110
  Data variables:
      temperature  (time, lat, lon) float64 0.2409 0.4736 0.051 ... 0.8875 0.8122
      pressure     (time, lat, lon) float64 0.3913 0.2889 0.3622 ... 0.1421 0.354
  
  Dataset 2:
  <xarray.Dataset>
  Dimensions:      (lat: 2, lon: 2, time: 2)
  Coordinates:
    * time         (time) int64 4 5
    * lat          (lat) int64 10 20
    * lon          (lon) int64 100 110
  Data variables:
      temperature  (time, lat, lon) float64 0.4767 0.7623 0.9086 ... 0.32 0.6036
      humidity     (time, lat, lon) float64 0.8477 0.817 0.8183 ... 0.9983 0.5611
  
  Test 1: Default behavior (should raise an error)
  Traceback (most recent call last):
    File "/testbed/test_join_variables.py", line 37, in <module>
      combined = xr.concat([ds1, ds2], dim="time")
    File "/testbed/xarray/core/concat.py", line 145, in concat
      return f(objs, dim, data_vars, coords, compat, positions, fill_value, join, join_variables)
    File "/testbed/xarray/core/concat.py", line 437, in _dataset_concat
      assert isinstance(combined, Variable)
  UnboundLocalError: local variable 'Variable' referenced before assignment
```

---

## STEP 21

### RESPONSE
```
It looks like we have an error in our implementation. Let's fix the issue with the `Variable` import:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str 'def _dataset_concat(
    datasets,
    dim,
    data_vars,
    coords,
    compat,
    positions,
    fill_value=dtypes.NA,
    join="outer",
    join_variables="error",
):
    """
    Concatenate a sequence of datasets along a new or existing dimension
    """
    from .dataset import Dataset' --new_str 'def _dataset_concat(
    datasets,
    dim,
    data_vars,
    coords,
    compat,
    positions,
    fill_value=dtypes.NA,
    join="outer",
    join_variables="error",
):
    """
    Concatenate a sequence of datasets along a new or existing dimension
    """
    from .dataset import Dataset
    from .variable import Variable
    import numpy as np'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   272	        dims = dims | set(ds.dims)
   273	
   274	    return dim_coords, dims_sizes, all_coord_names, data_vars
   275	
   276	
   277	def _dataset_concat(
   278	    datasets,
   279	    dim,
   280	    data_vars,
   281	    coords,
   282	    compat,
   283	    positions,
   284	    fill_value=dtypes.NA,
   285	    join="outer",
   286	    join_variables="error",
   287	):
   288	    """
   289	    Concatenate a sequence of datasets along a new or existing dimension
   290	    """
   291	    from .dataset import Dataset
   292	    from .variable import Variable
   293	    import numpy as np
   294	
   295	    dim, coord = _calc_concat_dim_coord(dim)
   296	    # Make sure we're working on a copy (we'll be loading variables)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 22

### RESPONSE
```
Now let's remove the redundant imports in the middle of the function:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '                    # Create a new variable filled with NaN values
                    from .variable import Variable
                    import numpy as np
                    
                    # Create the placeholder variable with the same attributes' --new_str '                    # Create the placeholder variable with the same attributes'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   408	                            shape[dim_index] = ds.dims[dim]
   409	                        else:
   410	                            # If the dimension doesn't exist in this dataset, use 1
   411	                            shape[dim_index] = 1
   412	                    
   413	                    # Create the placeholder variable with the same attributes
   414	                    placeholder = Variable(
   415	                        dims=dims,
   416	                        data=np.full(shape, fill_value, dtype=template_var.dtype),
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 23

### RESPONSE
```
Let's run the test script again:
```

### ACTION
```
cd /testbed && python test_join_variables.py
```

### OBSERVATION
```
Dataset 1:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 3)
Coordinates:
  * time         (time) int64 1 2 3
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.8342 0.6396 0.2683 ... 0.1889 0.3042
    pressure     (time, lat, lon) float64 0.7456 0.4024 0.29 ... 0.1315 0.4663

Dataset 2:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 2)
Coordinates:
  * time         (time) int64 4 5
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.1914 0.4507 ... 0.9506 0.2616
    humidity     (time, lat, lon) float64 0.7615 0.529 0.1486 ... 0.1951 0.5936

Test 1: Default behavior (should raise an error)
Expected error: 'pressure' is not present in all datasets.

Test 2: Using join_variables='outer'
Unexpected error: float() argument must be a string or a real number, not 'ReprObject'

Test 3: Edge case - more than two datasets with different variables
Unexpected error: float() argument must be a string or a real number, not 'ReprObject'

Test 4: Edge case - dataset with a variable that has different dimensions
Unexpected error: variables {'altitude'} are present in some datasets but not others.
```

---

## STEP 24

### RESPONSE
```
We have an issue with the `fill_value` parameter. Let's fix that:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '                    # Create the placeholder variable with the same attributes
                    placeholder = Variable(
                        dims=dims,
                        data=np.full(shape, fill_value, dtype=template_var.dtype),
                        attrs=template_var.attrs.copy()
                    )' --new_str '                    # Create the placeholder variable with the same attributes
                    # Use np.nan as the fill value for floating point data
                    if np.issubdtype(template_var.dtype, np.floating):
                        fill_val = np.nan
                    else:
                        fill_val = fill_value
                        
                    placeholder = Variable(
                        dims=dims,
                        data=np.full(shape, fill_val, dtype=template_var.dtype),
                        attrs=template_var.attrs.copy()
                    )'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   408	                            shape[dim_index] = ds.dims[dim]
   409	                        else:
   410	                            # If the dimension doesn't exist in this dataset, use 1
   411	                            shape[dim_index] = 1
   412	                    
   413	                    # Create the placeholder variable with the same attributes
   414	                    # Use np.nan as the fill value for floating point data
   415	                    if np.issubdtype(template_var.dtype, np.floating):
   416	                        fill_val = np.nan
   417	                    else:
   418	                        fill_val = fill_value
   419	                        
   420	                    placeholder = Variable(
   421	                        dims=dims,
   422	                        data=np.full(shape, fill_val, dtype=template_var.dtype),
   423	                        attrs=template_var.attrs.copy()
   424	                    )
   425	                    var_list.append(placeholder)
   426	            
   427	            # Ensure common dimensions and concatenate
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 25

### RESPONSE
```
Let's run the test script again:
```

### ACTION
```
cd /testbed && python test_join_variables.py
```

### OBSERVATION
```
Dataset 1:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 3)
Coordinates:
  * time         (time) int64 1 2 3
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.8221 0.9443 0.8882 ... 0.5141 0.302
    pressure     (time, lat, lon) float64 0.5286 0.607 0.7026 ... 0.4419 0.673

Dataset 2:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 2)
Coordinates:
  * time         (time) int64 4 5
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.7356 0.2615 ... 0.07649 0.3295
    humidity     (time, lat, lon) float64 0.6676 0.1945 0.2727 ... 0.8706 0.1861

Test 1: Default behavior (should raise an error)
Expected error: 'pressure' is not present in all datasets.

Test 2: Using join_variables='outer'
Success! Combined dataset:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 4 5
Data variables:
    humidity     (time, lat, lon) float64 nan nan nan ... 0.8825 0.8706 0.1861
    pressure     (time, lat, lon) float64 0.5286 0.607 0.7026 ... nan nan nan
    temperature  (time, lat, lon) float64 0.8221 0.9443 ... 0.07649 0.3295

Test 3: Edge case - more than two datasets with different variables
Success! Combined dataset with three inputs:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 7)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 4 5 6 7
Data variables:
    wind_speed   (time, lat, lon) float64 nan nan nan ... 0.05881 0.5145 0.7635
    temperature  (time, lat, lon) float64 0.8221 0.9443 ... 0.4339 0.04293
    pressure     (time, lat, lon) float64 0.5286 0.607 0.7026 ... nan nan nan
    humidity     (time, lat, lon) float64 nan nan nan nan ... nan nan nan nan

Test 4: Edge case - dataset with a variable that has different dimensions
Unexpected error: variables {'altitude'} are present in some datasets but not others.
```

---

## STEP 26

### RESPONSE
```
We still have an issue with Test 4, which involves variables with different dimensions. Let's fix the error message to be more specific and handle this case:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '    # determine which variables to merge, and then merge them according to compat
    variables_to_merge = (coord_names | data_names) - concat_over - dim_names

    result_vars = {}
    if variables_to_merge:
        to_merge = {var: [] for var in variables_to_merge}

        for ds in datasets:
            absent_merge_vars = variables_to_merge - set(ds.variables)
            if absent_merge_vars:
                raise ValueError(
                    "variables %r are present in some datasets but not others. "
                    % absent_merge_vars
                )' --new_str '    # determine which variables to merge, and then merge them according to compat
    variables_to_merge = (coord_names | data_names) - concat_over - dim_names

    result_vars = {}
    if variables_to_merge:
        to_merge = {var: [] for var in variables_to_merge}

        for ds in datasets:
            absent_merge_vars = variables_to_merge - set(ds.variables)
            if absent_merge_vars and join_variables != "outer":
                raise ValueError(
                    "variables %r are present in some datasets but not others. "
                    % absent_merge_vars
                )'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   319	    # determine which variables to concatentate
   320	    concat_over, equals, concat_dim_lengths = _calc_concat_over(
   321	        datasets, dim, dim_names, data_vars, coords, compat
   322	    )
   323	
   324	    # determine which variables to merge, and then merge them according to compat
   325	    variables_to_merge = (coord_names | data_names) - concat_over - dim_names
   326	
   327	    result_vars = {}
   328	    if variables_to_merge:
   329	        to_merge = {var: [] for var in variables_to_merge}
   330	
   331	        for ds in datasets:
   332	            absent_merge_vars = variables_to_merge - set(ds.variables)
   333	            if absent_merge_vars and join_variables != "outer":
   334	                raise ValueError(
   335	                    "variables %r are present in some datasets but not others. "
   336	                    % absent_merge_vars
   337	                )
   338	
   339	            for var in variables_to_merge:
   340	                to_merge[var].append(ds.variables[var])
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 27

### RESPONSE
```
We need to update the code to handle missing variables in the `to_merge` section as well:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '            for var in variables_to_merge:
                to_merge[var].append(ds.variables[var])' --new_str '            for var in variables_to_merge:
                if var in ds.variables:
                    to_merge[var].append(ds.variables[var])
                elif join_variables == "outer":
                    # Skip variables not in this dataset when using outer join
                    pass'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   334	                raise ValueError(
   335	                    "variables %r are present in some datasets but not others. "
   336	                    % absent_merge_vars
   337	                )
   338	
   339	            for var in variables_to_merge:
   340	                if var in ds.variables:
   341	                    to_merge[var].append(ds.variables[var])
   342	                elif join_variables == "outer":
   343	                    # Skip variables not in this dataset when using outer join
   344	                    pass
   345	
   346	        for var in variables_to_merge:
   347	            result_vars[var] = unique_variable(
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 28

### RESPONSE
```
We also need to update the `unique_variable` call to handle the case where some variables might be missing:
```

### ACTION
```
str_replace_editor str_replace /testbed/xarray/core/concat.py   --old_str '        for var in variables_to_merge:
            result_vars[var] = unique_variable(
                var, to_merge[var], compat=compat, equals=equals.get(var, None)
            )' --new_str '        for var in variables_to_merge:
            if to_merge[var]:  # Only process if we have at least one variable
                result_vars[var] = unique_variable(
                    var, to_merge[var], compat=compat, equals=equals.get(var, None)
                )'
```

### OBSERVATION
```
The file /testbed/xarray/core/concat.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/xarray/core/concat.py:
   341	                    to_merge[var].append(ds.variables[var])
   342	                elif join_variables == "outer":
   343	                    # Skip variables not in this dataset when using outer join
   344	                    pass
   345	
   346	        for var in variables_to_merge:
   347	            if to_merge[var]:  # Only process if we have at least one variable
   348	                result_vars[var] = unique_variable(
   349	                    var, to_merge[var], compat=compat, equals=equals.get(var, None)
   350	                )
   351	    else:
   352	        result_vars = {}
   353	    result_vars.update(dim_coords)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 29

### RESPONSE
```
Let's run the test script again:
```

### ACTION
```
cd /testbed && python test_join_variables.py
```

### OBSERVATION
```
Dataset 1:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 3)
Coordinates:
  * time         (time) int64 1 2 3
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.2609 0.55 0.4654 ... 0.07099 0.2504
    pressure     (time, lat, lon) float64 0.932 0.624 0.4616 ... 0.6578 0.9441

Dataset 2:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 2)
Coordinates:
  * time         (time) int64 4 5
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.4818 0.4284 0.983 ... 0.9217 0.6801
    humidity     (time, lat, lon) float64 0.2764 0.851 ... 0.8881 0.4361

Test 1: Default behavior (should raise an error)
Expected error: 'pressure' is not present in all datasets.

Test 2: Using join_variables='outer'
Success! Combined dataset:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 4 5
Data variables:
    temperature  (time, lat, lon) float64 0.2609 0.55 0.4654 ... 0.9217 0.6801
    pressure     (time, lat, lon) float64 0.932 0.624 0.4616 ... nan nan nan
    humidity     (time, lat, lon) float64 nan nan nan ... 0.2865 0.8881 0.4361

Test 3: Edge case - more than two datasets with different variables
Success! Combined dataset with three inputs:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 7)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 4 5 6 7
Data variables:
    wind_speed   (time, lat, lon) float64 nan nan nan ... 0.476 0.1413 0.2256
    temperature  (time, lat, lon) float64 0.2609 0.55 0.4654 ... 0.9858 0.1942
    humidity     (time, lat, lon) float64 nan nan nan nan ... nan nan nan nan
    pressure     (time, lat, lon) float64 0.932 0.624 0.4616 ... nan nan nan

Test 4: Edge case - dataset with a variable that has different dimensions
Success! Combined dataset with different dimensions:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
  * time         (time) int64 1 2 3 8 9
Data variables:
    altitude     (lat, lon) float64 0.6845 0.2217 0.3368 0.9714
    temperature  (time, lat, lon) float64 0.2609 0.55 0.4654 ... 0.2281 0.1072
    pressure     (time, lat, lon) float64 0.932 0.624 0.4616 ... nan nan nan
```

---

## STEP 30

### RESPONSE
```
Great! All the tests are now passing. Let's update our original reproduce script to show that the issue is fixed:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str 'print("\nDesired behavior: Automatically handle missing variables (like pandas)")
# This is what we want to implement' --new_str 'print("\nDesired behavior: Automatically handle missing variables (like pandas)")
try:
    # Now we can use the new join_variables parameter
    combined_auto = xr.concat([ds1, ds2], dim="time", join_variables="outer")
    print(combined_auto)
    print("\nSuccess! The issue has been fixed.")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
    54	# Another workaround is to drop the mismatched variables
    55	print("\nWorkaround 2: Dropping mismatched variables")
    56	combined_drop = xr.concat([ds1[["temperature"]], ds2[["temperature"]]], dim="time")
    57	print(combined_drop)
    58	
    59	print("\nDesired behavior: Automatically handle missing variables (like pandas)")
    60	try:
    61	    # Now we can use the new join_variables parameter
    62	    combined_auto = xr.concat([ds1, ds2], dim="time", join_variables="outer")
    63	    print(combined_auto)
    64	    print("\nSuccess! The issue has been fixed.")
    65	except Exception as e:
    66	    print(f"Error: {e}")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 31

### RESPONSE
```
Let's run the updated reproduce script:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Dataset 1:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 3)
Coordinates:
  * time         (time) int64 1 2 3
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.02454 0.4842 ... 0.5727 0.06814
    pressure     (time, lat, lon) float64 0.4509 0.4843 0.1831 ... 0.285 0.8991

Dataset 2:
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 2)
Coordinates:
  * time         (time) int64 4 5
  * lat          (lat) int64 10 20
  * lon          (lon) int64 100 110
Data variables:
    temperature  (time, lat, lon) float64 0.7465 0.2885 0.6649 ... 0.7972 0.7966
    humidity     (time, lat, lon) float64 0.3529 0.5788 ... 0.2658 0.04023

Attempting to concatenate datasets...

Error: 'pressure' is not present in all datasets.

Workaround 1: Adding missing variables with NaN values
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lon          (lon) int64 100 110
  * lat          (lat) int64 10 20
  * time         (time) int64 1 2 3 4 5
Data variables:
    temperature  (time, lat, lon) float64 0.02454 0.4842 ... 0.7972 0.7966
    pressure     (time, lat, lon) float64 0.4509 0.4843 0.1831 ... nan nan nan
    humidity     (time, lat, lon) float64 nan nan nan ... 0.5156 0.2658 0.04023

Workaround 2: Dropping mismatched variables
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lon          (lon) int64 100 110
  * lat          (lat) int64 10 20
  * time         (time) int64 1 2 3 4 5
Data variables:
    temperature  (time, lat, lon) float64 0.02454 0.4842 ... 0.7972 0.7966

Desired behavior: Automatically handle missing variables (like pandas)
<xarray.Dataset>
Dimensions:      (lat: 2, lon: 2, time: 5)
Coordinates:
  * lon          (lon) int64 100 110
  * lat          (lat) int64 10 20
  * time         (time) int64 1 2 3 4 5
Data variables:
    humidity     (time, lat, lon) float64 nan nan nan ... 0.5156 0.2658 0.04023
    pressure     (time, lat, lon) float64 0.4509 0.4843 0.1831 ... nan nan nan
    temperature  (time, lat, lon) float64 0.02454 0.4842 ... 0.7972 0.7966

Success! The issue has been fixed.
```

---

## STEP 32

### RESPONSE
```
Great! Our implementation is working correctly. Let's summarize what we've done:

1. We added a new parameter `join_variables` to the `concat` function with two options:
   - "error" (default): Raise an error if variables are missing in any datasets (original behavior)
   - "outer": Create variables in the result dataset for the union of all variables in the input datasets, filling missing values with NaN

2. We modified the `_dataset_concat` function to handle missing variables when `join_variables="outer"`:
   - For variables that need to be concatenated, we create placeholders with NaN values for datasets that don't have them
   - For variables that need to be merged, we skip them in datasets that don't have them

3. We added validation for the new parameter and updated the docstring to document it

This implementation satisfies the requirements in the PR description:
- It allows concatenating xarray Datasets with different variables
- It eliminates the need to manually create dummy variables filled with NaN
- It's more consistent with `pd.concat`, which does an outer join by default

Let's submit our changes:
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
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100644
index 00000000..e62d9c22
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,66 @@
+import xarray as xr
+import numpy as np
+
+# Create two datasets with different variables
+ds1 = xr.Dataset(
+    data_vars={
+        "temperature": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
+        "pressure": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
+    },
+    coords={
+        "time": np.array([1, 2, 3]),
+        "lat": np.array([10, 20]),
+        "lon": np.array([100, 110]),
+    },
+)
+
+ds2 = xr.Dataset(
+    data_vars={
+        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
+        "humidity": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Different variable
+    },
+    coords={
+        "time": np.array([4, 5]),
+        "lat": np.array([10, 20]),
+        "lon": np.array([100, 110]),
+    },
+)
+
+print("Dataset 1:")
+print(ds1)
+print("\nDataset 2:")
+print(ds2)
+
+try:
+    # Try to concatenate the datasets along the time dimension
+    print("\nAttempting to concatenate datasets...")
+    combined = xr.concat([ds1, ds2], dim="time")
+    print("\nCombined dataset:")
+    print(combined)
+except Exception as e:
+    print(f"\nError: {e}")
+
+# Show how it currently needs to be done manually
+print("\nWorkaround 1: Adding missing variables with NaN values")
+ds1_with_humidity = ds1.copy()
+ds1_with_humidity["humidity"] = xr.full_like(ds1["temperature"], np.nan)
+
+ds2_with_pressure = ds2.copy()
+ds2_with_pressure["pressure"] = xr.full_like(ds2["temperature"], np.nan)
+
+combined_manual = xr.concat([ds1_with_humidity, ds2_with_pressure], dim="time")
+print(combined_manual)
+
+# Another workaround is to drop the mismatched variables
+print("\nWorkaround 2: Dropping mismatched variables")
+combined_drop = xr.concat([ds1[["temperature"]], ds2[["temperature"]]], dim="time")
+print(combined_drop)
+
+print("\nDesired behavior: Automatically handle missing variables (like pandas)")
+try:
+    # Now we can use the new join_variables parameter
+    combined_auto = xr.concat([ds1, ds2], dim="time", join_variables="outer")
+    print(combined_auto)
+    print("\nSuccess! The issue has been fixed.")
+except Exception as e:
+    print(f"Error: {e}")
\ No newline at end of file
diff --git a/test_join_variables.py b/test_join_variables.py
new file mode 100644
index 00000000..d97b3c4e
--- /dev/null
+++ b/test_join_variables.py
@@ -0,0 +1,91 @@
+import xarray as xr
+import numpy as np
+
+# Create two datasets with different variables
+ds1 = xr.Dataset(
+    data_vars={
+        "temperature": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
+        "pressure": (["time", "lat", "lon"], np.random.rand(3, 2, 2)),
+    },
+    coords={
+        "time": np.array([1, 2, 3]),
+        "lat": np.array([10, 20]),
+        "lon": np.array([100, 110]),
+    },
+)
+
+ds2 = xr.Dataset(
+    data_vars={
+        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
+        "humidity": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Different variable
+    },
+    coords={
+        "time": np.array([4, 5]),
+        "lat": np.array([10, 20]),
+        "lon": np.array([100, 110]),
+    },
+)
+
+print("Dataset 1:")
+print(ds1)
+print("\nDataset 2:")
+print(ds2)
+
+# Test 1: Default behavior (should raise an error)
+print("\nTest 1: Default behavior (should raise an error)")
+try:
+    combined = xr.concat([ds1, ds2], dim="time")
+    print("Unexpected success! This should have failed.")
+except ValueError as e:
+    print(f"Expected error: {e}")
+
+# Test 2: Using join_variables='outer' (should work)
+print("\nTest 2: Using join_variables='outer'")
+try:
+    combined = xr.concat([ds1, ds2], dim="time", join_variables="outer")
+    print("Success! Combined dataset:")
+    print(combined)
+except Exception as e:
+    print(f"Unexpected error: {e}")
+
+# Test 3: Edge case - more than two datasets with different variables
+print("\nTest 3: Edge case - more than two datasets with different variables")
+ds3 = xr.Dataset(
+    data_vars={
+        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
+        "wind_speed": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),  # Another different variable
+    },
+    coords={
+        "time": np.array([6, 7]),
+        "lat": np.array([10, 20]),
+        "lon": np.array([100, 110]),
+    },
+)
+
+try:
+    combined = xr.concat([ds1, ds2, ds3], dim="time", join_variables="outer")
+    print("Success! Combined dataset with three inputs:")
+    print(combined)
+except Exception as e:
+    print(f"Unexpected error: {e}")
+
+# Test 4: Edge case - dataset with a variable that has different dimensions
+print("\nTest 4: Edge case - dataset with a variable that has different dimensions")
+ds4 = xr.Dataset(
+    data_vars={
+        "temperature": (["time", "lat", "lon"], np.random.rand(2, 2, 2)),
+        "altitude": (["lat", "lon"], np.random.rand(2, 2)),  # No time dimension
+    },
+    coords={
+        "time": np.array([8, 9]),
+        "lat": np.array([10, 20]),
+        "lon": np.array([100, 110]),
+    },
+)
+
+try:
+    combined = xr.concat([ds1, ds4], dim="time", join_variables="outer")
+    print("Success! Combined dataset with different dimensions:")
+    print(combined)
+except Exception as e:
+    print(f"Unexpected error: {e}")
\ No newline at end of file
diff --git a/xarray/core/concat.py b/xarray/core/concat.py
index ecae2566..b5358bb5 100644
--- a/xarray/core/concat.py
+++ b/xarray/core/concat.py
@@ -16,6 +16,7 @@ def concat(
     positions=None,
     fill_value=dtypes.NA,
     join="outer",
+    join_variables="error",
 ):
     """Concatenate xarray objects along a new or existing dimension.
 
@@ -90,6 +91,14 @@ def concat(
         - 'override': if indexes are of same size, rewrite indexes to be
           those of the first object with that dimension. Indexes for the same
           dimension must have the same size in all objects.
+    join_variables : {'error', 'outer'}, optional
+        String indicating how to handle variables that are not present in all
+        datasets being concatenated:
+
+        - 'error': raise an error if variables are missing in any datasets (default)
+        - 'outer': create variables in the result dataset for the union of all
+          variables in the input datasets. For datasets in which the variable is
+          not present, the variable will be filled with NaN values.
 
     indexers, mode, concat_over : deprecated
 
@@ -128,7 +137,12 @@ def concat(
             "can only concatenate xarray Dataset and DataArray "
             "objects, got %s" % type(first_obj)
         )
-    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join)
+        
+    if join_variables not in ["error", "outer"]:
+        raise ValueError(
+            "join_variables=%r invalid: must be 'error' or 'outer'" % join_variables
+        )
+    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join, join_variables)
 
 
 def _calc_concat_dim_coord(dim):
@@ -269,11 +283,14 @@ def _dataset_concat(
     positions,
     fill_value=dtypes.NA,
     join="outer",
+    join_variables="error",
 ):
     """
     Concatenate a sequence of datasets along a new or existing dimension
     """
     from .dataset import Dataset
+    from .variable import Variable
+    import numpy as np
 
     dim, coord = _calc_concat_dim_coord(dim)
     # Make sure we're working on a copy (we'll be loading variables)
@@ -313,19 +330,24 @@ def _dataset_concat(
 
         for ds in datasets:
             absent_merge_vars = variables_to_merge - set(ds.variables)
-            if absent_merge_vars:
+            if absent_merge_vars and join_variables != "outer":
                 raise ValueError(
                     "variables %r are present in some datasets but not others. "
                     % absent_merge_vars
                 )
 
             for var in variables_to_merge:
-                to_merge[var].append(ds.variables[var])
+                if var in ds.variables:
+                    to_merge[var].append(ds.variables[var])
+                elif join_variables == "outer":
+                    # Skip variables not in this dataset when using outer join
+                    pass
 
         for var in variables_to_merge:
-            result_vars[var] = unique_variable(
-                var, to_merge[var], compat=compat, equals=equals.get(var, None)
-            )
+            if to_merge[var]:  # Only process if we have at least one variable
+                result_vars[var] = unique_variable(
+                    var, to_merge[var], compat=compat, equals=equals.get(var, None)
+                )
     else:
         result_vars = {}
     result_vars.update(dim_coords)
@@ -356,15 +378,73 @@ def _dataset_concat(
 
     # stack up each variable to fill-out the dataset (in order)
     # n.b. this loop preserves variable order, needed for groupby.
-    for k in datasets[0].variables:
-        if k in concat_over:
-            try:
-                vars = ensure_common_dims([ds.variables[k] for ds in datasets])
-            except KeyError:
-                raise ValueError("%r is not present in all datasets." % k)
+    
+    # Get the union of all variables if using 'outer' join_variables
+    if join_variables == "outer":
+        # Find all variables that need to be concatenated across all datasets
+        all_concat_vars = set()
+        for ds in datasets:
+            all_concat_vars.update(k for k in ds.variables if k in concat_over)
+        
+        # Process each variable
+        for k in all_concat_vars:
+            # Create a list to hold variables from each dataset
+            var_list = []
+            for ds in datasets:
+                if k in ds.variables:
+                    # If the variable exists in this dataset, use it
+                    var_list.append(ds.variables[k])
+                else:
+                    # If the variable doesn't exist, create a placeholder with NaN values
+                    # First, find a dataset that has this variable to use as a template
+                    template_ds = next(ds for ds in datasets if k in ds.variables)
+                    template_var = template_ds.variables[k]
+                    
+                    # Create dimensions for the new variable
+                    # We need to handle the concat dimension specially
+                    dims = list(template_var.dims)
+                    shape = list(template_var.shape)
+                    
+                    # Adjust shape for the concat dimension
+                    if dim in dims:
+                        dim_index = dims.index(dim)
+                        # Use the length of the concat dimension for this dataset
+                        if dim in ds.dims:
+                            shape[dim_index] = ds.dims[dim]
+                        else:
+                            # If the dimension doesn't exist in this dataset, use 1
+                            shape[dim_index] = 1
+                    
+                    # Create the placeholder variable with the same attributes
+                    # Use np.nan as the fill value for floating point data
+                    if np.issubdtype(template_var.dtype, np.floating):
+                        fill_val = np.nan
+                    else:
+                        fill_val = fill_value
+                        
+                    placeholder = Variable(
+                        dims=dims,
+                        data=np.full(shape, fill_val, dtype=template_var.dtype),
+                        attrs=template_var.attrs.copy()
+                    )
+                    var_list.append(placeholder)
+            
+            # Ensure common dimensions and concatenate
+            vars = ensure_common_dims(var_list)
             combined = concat_vars(vars, dim, positions)
             assert isinstance(combined, Variable)
             result_vars[k] = combined
+    else:
+        # Original behavior - error if variable is missing in any dataset
+        for k in datasets[0].variables:
+            if k in concat_over:
+                try:
+                    vars = ensure_common_dims([ds.variables[k] for ds in datasets])
+                except KeyError:
+                    raise ValueError("%r is not present in all datasets." % k)
+                combined = concat_vars(vars, dim, positions)
+                assert isinstance(combined, Variable)
+                result_vars[k] = combined
 
     result = Dataset(result_vars, attrs=result_attrs)
     absent_coord_names = coord_names - set(result.variables)
@@ -394,6 +474,7 @@ def _dataarray_concat(
     positions,
     fill_value=dtypes.NA,
     join="outer",
+    join_variables="error",
 ):
     arrays = list(arrays)
 

</diff>
```

---

## STEP 33

### RESPONSE
```
Let's remove the test scripts:
```

### ACTION
```
rm /testbed/reproduce_issue.py /testbed/test_join_variables.py
```

---

## STEP 34

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/xarray/core/concat.py b/xarray/core/concat.py
index ecae2566..b5358bb5 100644
--- a/xarray/core/concat.py
+++ b/xarray/core/concat.py
@@ -16,6 +16,7 @@ def concat(
     positions=None,
     fill_value=dtypes.NA,
     join="outer",
+    join_variables="error",
 ):
     """Concatenate xarray objects along a new or existing dimension.
 
@@ -90,6 +91,14 @@ def concat(
         - 'override': if indexes are of same size, rewrite indexes to be
           those of the first object with that dimension. Indexes for the same
           dimension must have the same size in all objects.
+    join_variables : {'error', 'outer'}, optional
+        String indicating how to handle variables that are not present in all
+        datasets being concatenated:
+
+        - 'error': raise an error if variables are missing in any datasets (default)
+        - 'outer': create variables in the result dataset for the union of all
+          variables in the input datasets. For datasets in which the variable is
+          not present, the variable will be filled with NaN values.
 
     indexers, mode, concat_over : deprecated
 
@@ -128,7 +137,12 @@ def concat(
             "can only concatenate xarray Dataset and DataArray "
             "objects, got %s" % type(first_obj)
         )
-    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join)
+        
+    if join_variables not in ["error", "outer"]:
+        raise ValueError(
+            "join_variables=%r invalid: must be 'error' or 'outer'" % join_variables
+        )
+    return f(objs, dim, data_vars, coords, compat, positions, fill_value, join, join_variables)
 
 
 def _calc_concat_dim_coord(dim):
@@ -269,11 +283,14 @@ def _dataset_concat(
     positions,
     fill_value=dtypes.NA,
     join="outer",
+    join_variables="error",
 ):
     """
     Concatenate a sequence of datasets along a new or existing dimension
     """
     from .dataset import Dataset
+    from .variable import Variable
+    import numpy as np
 
     dim, coord = _calc_concat_dim_coord(dim)
     # Make sure we're working on a copy (we'll be loading variables)
@@ -313,19 +330,24 @@ def _dataset_concat(
 
         for ds in datasets:
             absent_merge_vars = variables_to_merge - set(ds.variables)
-            if absent_merge_vars:
+            if absent_merge_vars and join_variables != "outer":
                 raise ValueError(
                     "variables %r are present in some datasets but not others. "
                     % absent_merge_vars
                 )
 
             for var in variables_to_merge:
-                to_merge[var].append(ds.variables[var])
+                if var in ds.variables:
+                    to_merge[var].append(ds.variables[var])
+                elif join_variables == "outer":
+                    # Skip variables not in this dataset when using outer join
+                    pass
 
         for var in variables_to_merge:
-            result_vars[var] = unique_variable(
-                var, to_merge[var], compat=compat, equals=equals.get(var, None)
-            )
+            if to_merge[var]:  # Only process if we have at least one variable
+                result_vars[var] = unique_variable(
+                    var, to_merge[var], compat=compat, equals=equals.get(var, None)
+                )
     else:
         result_vars = {}
     result_vars.update(dim_coords)
@@ -356,15 +378,73 @@ def _dataset_concat(
 
     # stack up each variable to fill-out the dataset (in order)
     # n.b. this loop preserves variable order, needed for groupby.
-    for k in datasets[0].variables:
-        if k in concat_over:
-            try:
-                vars = ensure_common_dims([ds.variables[k] for ds in datasets])
-            except KeyError:
-                raise ValueError("%r is not present in all datasets." % k)
+    
+    # Get the union of all variables if using 'outer' join_variables
+    if join_variables == "outer":
+        # Find all variables that need to be concatenated across all datasets
+        all_concat_vars = set()
+        for ds in datasets:
+            all_concat_vars.update(k for k in ds.variables if k in concat_over)
+        
+        # Process each variable
+        for k in all_concat_vars:
+            # Create a list to hold variables from each dataset
+            var_list = []
+            for ds in datasets:
+                if k in ds.variables:
+                    # If the variable exists in this dataset, use it
+                    var_list.append(ds.variables[k])
+                else:
+                    # If the variable doesn't exist, create a placeholder with NaN values
+                    # First, find a dataset that has this variable to use as a template
+                    template_ds = next(ds for ds in datasets if k in ds.variables)
+                    template_var = template_ds.variables[k]
+                    
+                    # Create dimensions for the new variable
+                    # We need to handle the concat dimension specially
+                    dims = list(template_var.dims)
+                    shape = list(template_var.shape)
+                    
+                    # Adjust shape for the concat dimension
+                    if dim in dims:
+                        dim_index = dims.index(dim)
+                        # Use the length of the concat dimension for this dataset
+                        if dim in ds.dims:
+                            shape[dim_index] = ds.dims[dim]
+                        else:
+                            # If the dimension doesn't exist in this dataset, use 1
+                            shape[dim_index] = 1
+                    
+                    # Create the placeholder variable with the same attributes
+                    # Use np.nan as the fill value for floating point data
+                    if np.issubdtype(template_var.dtype, np.floating):
+                        fill_val = np.nan
+                    else:
+                        fill_val = fill_value
+                        
+                    placeholder = Variable(
+                        dims=dims,
+                        data=np.full(shape, fill_val, dtype=template_var.dtype),
+                        attrs=template_var.attrs.copy()
+                    )
+                    var_list.append(placeholder)
+            
+            # Ensure common dimensions and concatenate
+            vars = ensure_common_dims(var_list)
             combined = concat_vars(vars, dim, positions)
             assert isinstance(combined, Variable)
             result_vars[k] = combined
+    else:
+        # Original behavior - error if variable is missing in any dataset
+        for k in datasets[0].variables:
+            if k in concat_over:
+                try:
+                    vars = ensure_common_dims([ds.variables[k] for ds in datasets])
+                except KeyError:
+                    raise ValueError("%r is not present in all datasets." % k)
+                combined = concat_vars(vars, dim, positions)
+                assert isinstance(combined, Variable)
+                result_vars[k] = combined
 
     result = Dataset(result_vars, attrs=result_attrs)
     absent_coord_names = coord_names - set(result.variables)
@@ -394,6 +474,7 @@ def _dataarray_concat(
     positions,
     fill_value=dtypes.NA,
     join="outer",
+    join_variables="error",
 ):
     arrays = list(arrays)
 

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/xarray/core/concat.py b/xarray/core/concat.py
--- a/xarray/core/concat.py
+++ b/xarray/core/concat.py
@@ -312,15 +312,9 @@ def _dataset_concat(
         to_merge = {var: [] for var in variables_to_merge}
 
         for ds in datasets:
-            absent_merge_vars = variables_to_merge - set(ds.variables)
-            if absent_merge_vars:
-                raise ValueError(
-                    "variables %r are present in some datasets but not others. "
-                    % absent_merge_vars
-                )
-
             for var in variables_to_merge:
-                to_merge[var].append(ds.variables[var])
+                if var in ds:
+                    to_merge[var].append(ds.variables[var])
 
         for var in variables_to_merge:
             result_vars[var] = unique_variable(

```

