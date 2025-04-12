# TRAJECTORY ANALYSIS

## Instance ID: mwaskom__seaborn-3010

## Problem Statement
```
PolyFit is not robust to missing data
```python
so.Plot([1, 2, 3, None, 4], [1, 2, 3, 4, 5]).add(so.Line(), so.PolyFit())
```

<details><summary>Traceback</summary>

```python-traceback
---------------------------------------------------------------------------
LinAlgError                               Traceback (most recent call last)
File ~/miniconda3/envs/seaborn-py39-latest/lib/python3.9/site-packages/IPython/core/formatters.py:343, in BaseFormatter.__call__(self, obj)
    341     method = get_real_method(obj, self.print_method)
    342     if method is not None:
--> 343         return method()
    344     return None
    345 else:

File ~/code/seaborn/seaborn/_core/plot.py:265, in Plot._repr_png_(self)
    263 def _repr_png_(self) -> tuple[bytes, dict[str, float]]:
--> 265     return self.plot()._repr_png_()

File ~/code/seaborn/seaborn/_core/plot.py:804, in Plot.plot(self, pyplot)
    800 """
    801 Compile the plot spec and return the Plotter object.
    802 """
    803 with theme_context(self._theme_with_defaults()):
--> 804     return self._plot(pyplot)

File ~/code/seaborn/seaborn/_core/plot.py:822, in Plot._plot(self, pyplot)
    819 plotter._setup_scales(self, common, layers, coord_vars)
    821 # Apply statistical transform(s)
--> 822 plotter._compute_stats(self, layers)
    824 # Process scale spec for semantic variables and coordinates computed by stat
    825 plotter._setup_scales(self, common, layers)

File ~/code/seaborn/seaborn/_core/plot.py:1110, in Plotter._compute_stats(self, spec, layers)
   1108     grouper = grouping_vars
   1109 groupby = GroupBy(grouper)
-> 1110 res = stat(df, groupby, orient, scales)
   1112 if pair_vars:
   1113     data.frames[coord_vars] = res

File ~/code/seaborn/seaborn/_stats/regression.py:41, in PolyFit.__call__(self, data, groupby, orient, scales)
     39 def __call__(self, data, groupby, orient, scales):
---> 41     return groupby.apply(data, self._fit_predict)

File ~/code/seaborn/seaborn/_core/groupby.py:109, in GroupBy.apply(self, data, func, *args, **kwargs)
    106 grouper, groups = self._get_groups(data)
    108 if not grouper:
--> 109     return self._reorder_columns(func(data, *args, **kwargs), data)
    111 parts = {}
    112 for key, part_df in data.groupby(grouper, sort=False):

File ~/code/seaborn/seaborn/_stats/regression.py:30, in PolyFit._fit_predict(self, data)
     28     xx = yy = []
     29 else:
---> 30     p = np.polyfit(x, y, self.order)
     31     xx = np.linspace(x.min(), x.max(), self.gridsize)
     32     yy = np.polyval(p, xx)

File <__array_function__ internals>:180, in polyfit(*args, **kwargs)

File ~/miniconda3/envs/seaborn-py39-latest/lib/python3.9/site-packages/numpy/lib/polynomial.py:668, in polyfit(x, y, deg, rcond, full, w, cov)
    666 scale = NX.sqrt((lhs*lhs).sum(axis=0))
    667 lhs /= scale
--> 668 c, resids, rank, s = lstsq(lhs, rhs, rcond)
    669 c = (c.T/scale).T  # broadcast scale coefficients
    671 # warn on rank reduction, which indicates an ill conditioned matrix

File <__array_function__ internals>:180, in lstsq(*args, **kwargs)

File ~/miniconda3/envs/seaborn-py39-latest/lib/python3.9/site-packages/numpy/linalg/linalg.py:2300, in lstsq(a, b, rcond)
   2297 if n_rhs == 0:
   2298     # lapack can't handle n_rhs = 0 - so allocate the array one larger in that axis
   2299     b = zeros(b.shape[:-2] + (m, n_rhs + 1), dtype=b.dtype)
-> 2300 x, resids, rank, s = gufunc(a, b, rcond, signature=signature, extobj=extobj)
   2301 if m == 0:
   2302     x[...] = 0

File ~/miniconda3/envs/seaborn-py39-latest/lib/python3.9/site-packages/numpy/linalg/linalg.py:101, in _raise_linalgerror_lstsq(err, flag)
    100 def _raise_linalgerror_lstsq(err, flag):
--> 101     raise LinAlgError("SVD did not converge in Linear Least Squares")

LinAlgError: SVD did not converge in Linear Least Squares

```

</details>

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to make PolyFit robust to missing data based on the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let me try a different approach to explore the repository structure:
```

### ACTION
```
str_replace_editor view /testbed
```

### OBSERVATION
```
Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/tests
/testbed/tests/test_categorical.py
/testbed/tests/test_matrix.py
/testbed/tests/test_palettes.py
/testbed/tests/test_statistics.py
/testbed/tests/test_decorators.py
/testbed/tests/conftest.py
/testbed/tests/__init__.py
/testbed/tests/_marks
/testbed/tests/test_distributions.py
/testbed/tests/_core
/testbed/tests/test_utils.py
/testbed/tests/test_axisgrid.py
/testbed/tests/test_rcmod.py
/testbed/tests/test_docstrings.py
/testbed/tests/test_core.py
/testbed/tests/test_relational.py
/testbed/tests/test_algorithms.py
/testbed/tests/_stats
/testbed/tests/test_miscplot.py
/testbed/tests/test_regression.py
/testbed/pyproject.toml
/testbed/setup.cfg
/testbed/examples
/testbed/examples/multiple_regression.py
/testbed/examples/scatter_bubbles.py
/testbed/examples/grouped_barplot.py
/testbed/examples/many_facets.py
/testbed/examples/wide_data_lineplot.py
/testbed/examples/pointplot_anova.py
/testbed/examples/radial_facets.py
/testbed/examples/structured_heatmap.py
/testbed/examples/grouped_violinplots.py
/testbed/examples/palette_choices.py
/testbed/examples/multiple_bivariate_kde.py
/testbed/examples/scatterplot_categorical.py
/testbed/examples/hexbin_marginals.py
/testbed/examples/simple_violinplots.py
/testbed/examples/layered_bivariate_plot.py
/testbed/examples/errorband_lineplots.py
/testbed/examples/multiple_ecdf.py
/testbed/examples/paired_pointplots.py
/testbed/examples/scatterplot_matrix.py
/testbed/examples/faceted_histogram.py
/testbed/examples/jitter_stripplot.py
/testbed/examples/regression_marginals.py
/testbed/examples/heat_scatter.py
/testbed/examples/scatterplot_sizes.py
/testbed/examples/timeseries_facets.py
/testbed/examples/faceted_lineplot.py
/testbed/examples/kde_ridgeplot.py
/testbed/examples/many_pairwise_correlations.py
/testbed/examples/grouped_boxplot.py
/testbed/examples/joint_histogram.py
/testbed/examples/multiple_conditional_kde.py
/testbed/examples/pair_grid_with_kde.py
/testbed/examples/anscombes_quartet.py
/testbed/examples/spreadsheet_heatmap.py
/testbed/examples/strip_regplot.py
/testbed/examples/palette_generation.py
/testbed/examples/three_variable_histogram.py
/testbed/examples/marginal_ticks.py
/testbed/examples/wide_form_violinplot.py
/testbed/examples/pairgrid_dotplot.py
/testbed/examples/horizontal_boxplot.py
/testbed/examples/different_scatter_variables.py
/testbed/examples/joint_kde.py
/testbed/examples/part_whole_bars.py
/testbed/examples/large_distributions.py
/testbed/examples/residplot.py
/testbed/examples/histogram_stacked.py
/testbed/examples/smooth_bivariate_kde.py
/testbed/examples/logistic_regression.py
/testbed/doc
/testbed/doc/tools
/testbed/doc/_templates
/testbed/doc/tutorial.yaml
/testbed/doc/installing.rst
/testbed/doc/_tutorial
/testbed/doc/_static
/testbed/doc/faq.rst
/testbed/doc/whatsnew
/testbed/doc/sphinxext
/testbed/doc/index.rst
/testbed/doc/make.bat
/testbed/doc/Makefile
/testbed/doc/README.md
/testbed/doc/conf.py
/testbed/doc/matplotlibrc
/testbed/doc/citing.rst
/testbed/doc/example_thumbs
/testbed/doc/_docstrings
/testbed/doc/api.rst
/testbed/ci
/testbed/ci/cache_test_datasets.py
/testbed/ci/deps_pinned.txt
/testbed/ci/check_gallery.py
/testbed/ci/getmsfonts.sh
/testbed/CITATION.cff
/testbed/seaborn
/testbed/seaborn/_testing.py
/testbed/seaborn/_compat.py
/testbed/seaborn/palettes.py
/testbed/seaborn/external
/testbed/seaborn/cm.py
/testbed/seaborn/objects.py
/testbed/seaborn/_oldcore.py
/testbed/seaborn/matrix.py
/testbed/seaborn/relational.py
/testbed/seaborn/__init__.py
/testbed/seaborn/_marks
/testbed/seaborn/colors
/testbed/seaborn/_core
/testbed/seaborn/regression.py
/testbed/seaborn/algorithms.py
/testbed/seaborn/_decorators.py
/testbed/seaborn/_docstrings.py
/testbed/seaborn/distributions.py
/testbed/seaborn/categorical.py
/testbed/seaborn/rcmod.py
/testbed/seaborn/widgets.py
/testbed/seaborn/axisgrid.py
/testbed/seaborn/miscplot.py
/testbed/seaborn/_statistics.py
/testbed/seaborn/utils.py
/testbed/seaborn/_stats
/testbed/LICENSE.md
/testbed/Makefile
/testbed/README.md
/testbed/licences
/testbed/licences/HUSL_LICENSE
/testbed/licences/PACKAGING_LICENSE
/testbed/licences/NUMPYDOC_LICENSE
/testbed/licences/SCIPY_LICENSE
/testbed/licences/APPDIRS_LICENSE
```

---

## STEP 3

### RESPONSE
```
Based on the PR description, the issue is with the `PolyFit` class not handling missing data (None values) properly. Let's look at the relevant files. From the error traceback, we can see that the issue is in the `_stats/regression.py` file. Let's examine the relevant files:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/_stats
```

### OBSERVATION
```
Here's the files and directories up to 2 levels deep in /testbed/seaborn/_stats, excluding hidden items:
/testbed/seaborn/_stats
/testbed/seaborn/_stats/__init__.py
/testbed/seaborn/_stats/regression.py
/testbed/seaborn/_stats/base.py
/testbed/seaborn/_stats/aggregation.py
/testbed/seaborn/_stats/histogram.py
```

---

## STEP 4

### RESPONSE
```
Let's look at the regression.py file which should contain the PolyFit class:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/_stats/regression.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/_stats/regression.py:
     1	from __future__ import annotations
     2	from dataclasses import dataclass
     3	
     4	import numpy as np
     5	import pandas as pd
     6	
     7	from seaborn._stats.base import Stat
     8	
     9	
    10	@dataclass
    11	class PolyFit(Stat):
    12	    """
    13	    Fit a polynomial of the given order and resample data onto predicted curve.
    14	    """
    15	    # This is a provisional class that is useful for building out functionality.
    16	    # It may or may not change substantially in form or dissappear as we think
    17	    # through the organization of the stats subpackage.
    18	
    19	    order: int = 2
    20	    gridsize: int = 100
    21	
    22	    def _fit_predict(self, data):
    23	
    24	        x = data["x"]
    25	        y = data["y"]
    26	        if x.nunique() <= self.order:
    27	            # TODO warn?
    28	            xx = yy = []
    29	        else:
    30	            p = np.polyfit(x, y, self.order)
    31	            xx = np.linspace(x.min(), x.max(), self.gridsize)
    32	            yy = np.polyval(p, xx)
    33	
    34	        return pd.DataFrame(dict(x=xx, y=yy))
    35	
    36	    # TODO we should have a way of identifying the method that will be applied
    37	    # and then only define __call__ on a base-class of stats with this pattern
    38	
    39	    def __call__(self, data, groupby, orient, scales):
    40	
    41	        return groupby.apply(data, self._fit_predict)
    42	
    43	
    44	@dataclass
    45	class OLSFit(Stat):
    46	
    47	    ...
    48
```

---

## STEP 5

### RESPONSE
```
Now I understand the issue. The `PolyFit` class is not handling missing data (None values) properly. The error occurs when trying to fit a polynomial to data that contains None values. Let's also check the core plot implementation to understand how the data is processed:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/_core/plot.py --view_range 1100 1120
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/_core/plot.py:
  1100	
  1101	                pairings = "xy", coord_vars
  1102	
  1103	                df = old.copy()
  1104	                scales = self._scales.copy()
  1105	
  1106	                for axis, var in zip(*pairings):
  1107	                    if axis != var:
  1108	                        df = df.rename(columns={var: axis})
  1109	                        drop_cols = [x for x in df if re.match(rf"{axis}\d+", x)]
  1110	                        df = df.drop(drop_cols, axis=1)
  1111	                        scales[axis] = scales[var]
  1112	
  1113	                orient = layer["orient"] or mark._infer_orient(scales)
  1114	
  1115	                if stat.group_by_orient:
  1116	                    grouper = [orient, *grouping_vars]
  1117	                else:
  1118	                    grouper = grouping_vars
  1119	                groupby = GroupBy(grouper)
  1120	                res = stat(df, groupby, orient, scales)
```

---

## STEP 6

### RESPONSE
```
Let's also check the GroupBy implementation:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/_core/groupby.py --view_range 100 120
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/_core/groupby.py:
   100	
   101	    def apply(
   102	        self, data: DataFrame, func: Callable[..., DataFrame],
   103	        *args, **kwargs,
   104	    ) -> DataFrame:
   105	        """Apply a DataFrame -> DataFrame mapping to each group."""
   106	        grouper, groups = self._get_groups(data)
   107	
   108	        if not grouper:
   109	            return self._reorder_columns(func(data, *args, **kwargs), data)
   110	
   111	        parts = {}
   112	        for key, part_df in data.groupby(grouper, sort=False):
   113	            parts[key] = func(part_df, *args, **kwargs)
   114	        stack = []
   115	        for key in groups:
   116	            if key in parts:
   117	                if isinstance(grouper, list):
   118	                    group_ids = dict(zip(grouper, key))
   119	                else:
   120	                    group_ids = {grouper: key}
```

---

## STEP 7

### RESPONSE
```
Based on the code review, I've identified the issue. The problem is in the `PolyFit._fit_predict` method in `/testbed/seaborn/_stats/regression.py`. When there are None values in the data, `np.polyfit` fails because it can't handle missing values.

The fix would need to be implemented in the `_fit_predict` method of the `PolyFit` class to filter out None values before passing the data to `np.polyfit`.

The file that needs to be modified is:
- `/testbed/seaborn/_stats/regression.py`

The change would need to be made in the `_fit_predict` method to handle missing data by filtering out None values before performing the polynomial fit.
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

## STEP 8

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/seaborn/_stats/regression.py b/seaborn/_stats/regression.py
--- a/seaborn/_stats/regression.py
+++ b/seaborn/_stats/regression.py
@@ -38,7 +38,10 @@ def _fit_predict(self, data):
 
     def __call__(self, data, groupby, orient, scales):
 
-        return groupby.apply(data, self._fit_predict)
+        return (
+            groupby
+            .apply(data.dropna(subset=["x", "y"]), self._fit_predict)
+        )
 
 
 @dataclass

```

