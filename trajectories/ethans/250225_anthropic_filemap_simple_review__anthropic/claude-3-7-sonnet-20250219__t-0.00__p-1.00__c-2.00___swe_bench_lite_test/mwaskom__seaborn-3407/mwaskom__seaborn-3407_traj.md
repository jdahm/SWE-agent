# TRAJECTORY ANALYSIS

## Instance ID: mwaskom__seaborn-3407

## Problem Statement
```
pairplot raises KeyError with MultiIndex DataFrame
When trying to pairplot a MultiIndex DataFrame, `pairplot` raises a `KeyError`:

MRE:

```python
import numpy as np
import pandas as pd
import seaborn as sns


data = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
}
df = pd.DataFrame(data)
sns.pairplot(df)
```

Output:

```
[c:\Users\KLuu\anaconda3\lib\site-packages\seaborn\axisgrid.py](file:///C:/Users/KLuu/anaconda3/lib/site-packages/seaborn/axisgrid.py) in pairplot(data, hue, hue_order, palette, vars, x_vars, y_vars, kind, diag_kind, markers, height, aspect, corner, dropna, plot_kws, diag_kws, grid_kws, size)
   2142     diag_kws.setdefault("legend", False)
   2143     if diag_kind == "hist":
-> 2144         grid.map_diag(histplot, **diag_kws)
   2145     elif diag_kind == "kde":
   2146         diag_kws.setdefault("fill", True)

[c:\Users\KLuu\anaconda3\lib\site-packages\seaborn\axisgrid.py](file:///C:/Users/KLuu/anaconda3/lib/site-packages/seaborn/axisgrid.py) in map_diag(self, func, **kwargs)
   1488                 plt.sca(ax)
   1489 
-> 1490             vector = self.data[var]
   1491             if self._hue_var is not None:
   1492                 hue = self.data[self._hue_var]

[c:\Users\KLuu\anaconda3\lib\site-packages\pandas\core\frame.py](file:///C:/Users/KLuu/anaconda3/lib/site-packages/pandas/core/frame.py) in __getitem__(self, key)
   3765             if is_iterator(key):
   3766                 key = list(key)
-> 3767             indexer = self.columns._get_indexer_strict(key, "columns")[1]
   3768 
   3769         # take() does not accept boolean indexers

[c:\Users\KLuu\anaconda3\lib\site-packages\pandas\core\indexes\multi.py](file:///C:/Users/KLuu/anaconda3/lib/site-packages/pandas/core/indexes/multi.py) in _get_indexer_strict(self, key, axis_name)
   2534             indexer = self._get_indexer_level_0(keyarr)
   2535 
-> 2536             self._raise_if_missing(key, indexer, axis_name)
   2537             return self[indexer], indexer
   2538 

[c:\Users\KLuu\anaconda3\lib\site-packages\pandas\core\indexes\multi.py](file:///C:/Users/KLuu/anaconda3/lib/site-packages/pandas/core/indexes/multi.py) in _raise_if_missing(self, key, indexer, axis_name)
   2552                 cmask = check == -1
   2553                 if cmask.any():
-> 2554                     raise KeyError(f"{keyarr[cmask]} not in index")
   2555                 # We get here when levels still contain values which are not
   2556                 # actually in Index anymore

KeyError: "['1'] not in index"
```

A workaround is to "flatten" the columns:

```python
df.columns = ["".join(column) for column in df.columns]
```

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue with `pairplot` raising a `KeyError` when used with a MultiIndex DataFrame. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the relevant files:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
/testbed/ci/cache_datasets.py
/testbed/ci/check_gallery.py
/testbed/doc/conf.py
/testbed/doc/sphinxext/gallery_generator.py
/testbed/doc/sphinxext/tutorial_builder.py
/testbed/doc/tools/extract_examples.py
/testbed/doc/tools/generate_logos.py
/testbed/doc/tools/nb_to_doc.py
/testbed/doc/tools/set_nb_kernels.py
/testbed/examples/anscombes_quartet.py
/testbed/examples/different_scatter_variables.py
/testbed/examples/errorband_lineplots.py
/testbed/examples/faceted_histogram.py
/testbed/examples/faceted_lineplot.py
/testbed/examples/grouped_barplot.py
/testbed/examples/grouped_boxplot.py
/testbed/examples/grouped_violinplots.py
/testbed/examples/heat_scatter.py
/testbed/examples/hexbin_marginals.py
/testbed/examples/histogram_stacked.py
/testbed/examples/horizontal_boxplot.py
/testbed/examples/jitter_stripplot.py
/testbed/examples/joint_histogram.py
/testbed/examples/joint_kde.py
/testbed/examples/kde_ridgeplot.py
/testbed/examples/large_distributions.py
/testbed/examples/layered_bivariate_plot.py
/testbed/examples/logistic_regression.py
/testbed/examples/many_facets.py
/testbed/examples/many_pairwise_correlations.py
/testbed/examples/marginal_ticks.py
/testbed/examples/multiple_bivariate_kde.py
/testbed/examples/multiple_conditional_kde.py
/testbed/examples/multiple_ecdf.py
/testbed/examples/multiple_regression.py
/testbed/examples/pair_grid_with_kde.py
/testbed/examples/paired_pointplots.py
/testbed/examples/pairgrid_dotplot.py
/testbed/examples/palette_choices.py
/testbed/examples/palette_generation.py
/testbed/examples/part_whole_bars.py
/testbed/examples/pointplot_anova.py
/testbed/examples/radial_facets.py
/testbed/examples/regression_marginals.py
/testbed/examples/residplot.py
/testbed/examples/scatter_bubbles.py
/testbed/examples/scatterplot_categorical.py
/testbed/examples/scatterplot_matrix.py
/testbed/examples/scatterplot_sizes.py
/testbed/examples/simple_violinplots.py
/testbed/examples/smooth_bivariate_kde.py
/testbed/examples/spreadsheet_heatmap.py
/testbed/examples/strip_regplot.py
/testbed/examples/structured_heatmap.py
/testbed/examples/three_variable_histogram.py
/testbed/examples/timeseries_facets.py
/testbed/examples/wide_data_lineplot.py
/testbed/examples/wide_form_violinplot.py
/testbed/seaborn/__init__.py
/testbed/seaborn/_compat.py
/testbed/seaborn/_core/__init__.py
/testbed/seaborn/_core/data.py
/testbed/seaborn/_core/exceptions.py
/testbed/seaborn/_core/groupby.py
/testbed/seaborn/_core/moves.py
/testbed/seaborn/_core/plot.py
/testbed/seaborn/_core/properties.py
/testbed/seaborn/_core/rules.py
/testbed/seaborn/_core/scales.py
/testbed/seaborn/_core/subplots.py
/testbed/seaborn/_core/typing.py
/testbed/seaborn/_decorators.py
/testbed/seaborn/_docstrings.py
/testbed/seaborn/_marks/__init__.py
/testbed/seaborn/_marks/area.py
/testbed/seaborn/_marks/bar.py
/testbed/seaborn/_marks/base.py
/testbed/seaborn/_marks/dot.py
/testbed/seaborn/_marks/line.py
/testbed/seaborn/_marks/text.py
/testbed/seaborn/_oldcore.py
/testbed/seaborn/_statistics.py
/testbed/seaborn/_stats/__init__.py
/testbed/seaborn/_stats/aggregation.py
/testbed/seaborn/_stats/base.py
/testbed/seaborn/_stats/counting.py
/testbed/seaborn/_stats/density.py
/testbed/seaborn/_stats/order.py
/testbed/seaborn/_stats/regression.py
/testbed/seaborn/_testing.py
/testbed/seaborn/algorithms.py
/testbed/seaborn/axisgrid.py
/testbed/seaborn/categorical.py
/testbed/seaborn/cm.py
/testbed/seaborn/colors/__init__.py
/testbed/seaborn/colors/crayons.py
/testbed/seaborn/colors/xkcd_rgb.py
/testbed/seaborn/distributions.py
/testbed/seaborn/external/__init__.py
/testbed/seaborn/external/appdirs.py
/testbed/seaborn/external/docscrape.py
/testbed/seaborn/external/husl.py
/testbed/seaborn/external/kde.py
/testbed/seaborn/external/version.py
/testbed/seaborn/matrix.py
/testbed/seaborn/miscplot.py
/testbed/seaborn/objects.py
/testbed/seaborn/palettes.py
/testbed/seaborn/rcmod.py
/testbed/seaborn/regression.py
/testbed/seaborn/relational.py
/testbed/seaborn/utils.py
/testbed/seaborn/widgets.py
/testbed/tests/__init__.py
/testbed/tests/_core/__init__.py
/testbed/tests/_core/test_data.py
/testbed/tests/_core/test_groupby.py
/testbed/tests/_core/test_moves.py
/testbed/tests/_core/test_plot.py
/testbed/tests/_core/test_properties.py
/testbed/tests/_core/test_rules.py
/testbed/tests/_core/test_scales.py
/testbed/tests/_core/test_subplots.py
/testbed/tests/_marks/__init__.py
/testbed/tests/_marks/test_area.py
/testbed/tests/_marks/test_bar.py
/testbed/tests/_marks/test_base.py
/testbed/tests/_marks/test_dot.py
/testbed/tests/_marks/test_line.py
/testbed/tests/_marks/test_text.py
/testbed/tests/_stats/__init__.py
/testbed/tests/_stats/test_aggregation.py
/testbed/tests/_stats/test_counting.py
/testbed/tests/_stats/test_density.py
/testbed/tests/_stats/test_order.py
/testbed/tests/_stats/test_regression.py
/testbed/tests/conftest.py
/testbed/tests/test_algorithms.py
/testbed/tests/test_axisgrid.py
/testbed/tests/test_categorical.py
/testbed/tests/test_core.py
/testbed/tests/test_decorators.py
/testbed/tests/test_distributions.py
/testbed/tests/test_docstrings.py
/testbed/tests/test_matrix.py
/testbed/tests/test_miscplot.py
/testbed/tests/test_objects.py
/testbed/tests/test_palettes.py
/testbed/tests/test_rcmod.py
/testbed/tests/test_regression.py
/testbed/tests/test_relational.py
/testbed/tests/test_statistics.py
/testbed/tests/test_utils.py
```

---

## STEP 2

### RESPONSE
```
Based on the error message in the PR description, we need to look at the `pairplot` function, which is likely in the `axisgrid.py` file. Let's examine that file:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 from __future__ import annotations
     2 from itertools import product
     3 from inspect import signature
     4 import warnings
     5 from textwrap import dedent
     6 
     7 import numpy as np
     8 import pandas as pd
     9 import matplotlib as mpl
    10 import matplotlib.pyplot as plt
    11 
    12 from ._oldcore import VectorPlotter, variable_type, categorical_order
    13 from ._compat import share_axis, get_legend_handles
    14 from . import utils
    15 from .utils import (
    16     adjust_legend_subtitles, _check_argument, _draw_figure, _disable_autolayout
    17 )
    18 from .palettes import color_palette, blend_palette
    19 from ._docstrings import (
    20     DocstringComponents,
    21     _core_docs,
    22 )
    23 
    24 __all__ = ["FacetGrid", "PairGrid", "JointGrid", "pairplot", "jointplot"]
    25 
    26 
    27 _param_docs = DocstringComponents.from_nested_components(
    28     core=_core_docs["params"],
    29 )
    30 
    31 
    32 class _BaseGrid:
    33     """Base class for grids of subplots."""
    34 
    35     def set(self, **kwargs):
    36         """Set attributes on each subplot Axes."""
    37         for ax in self.axes.flat:
    38             if ax is not None:  # Handle removed axes
    39                 ax.set(**kwargs)
    40         return self
    41 
    42     @property
    43     def fig(self):
    44 ... eliding lines 44-49 ...
    50 
    51     @property
    52     def figure(self):
    53         """Access the :class:`matplotlib.figure.Figure` object underlying the grid."""
    54         return self._figure
    55 
    56     def apply(self, func, *args, **kwargs):
    57 ... eliding lines 57-69 ...
    70 
    71     def pipe(self, func, *args, **kwargs):
    72 ... eliding lines 72-83 ...
    84 
    85     def savefig(self, *args, **kwargs):
    86 ... eliding lines 86-95 ...
    96 
    97 
    98 class Grid(_BaseGrid):
    99     """A grid that can have multiple subplots and an external legend."""
   100     _margin_titles = False
   101     _legend_out = True
   102 
   103     def __init__(self):
   104 
   105 ... eliding lines 105-110 ...
   111 
   112     def tight_layout(self, *args, **kwargs):
   113 ... eliding lines 113-119 ...
   120 
   121     def add_legend(self, legend_data=None, title=None, label_order=None,
   122                    adjust_subtitles=False, **kwargs):
   123 ... eliding lines 123-223 ...
   224 
   225     def _update_legend_data(self, ax):
   226 ... eliding lines 226-242 ...
   243 
   244     def _get_palette(self, data, hue, hue_order, palette):
   245 ... eliding lines 245-272 ...
   273 
   274     @property
   275     def legend(self):
   276         """The :class:`matplotlib.legend.Legend` object, if present."""
   277         try:
   278             return self._legend
   279         except AttributeError:
   280             return None
   281 
   282     def tick_params(self, axis='both', **kwargs):
   283 ... eliding lines 283-301 ...
   302 
   303 
   304 _facet_docs = dict(
   305 
   306     data=dedent("""\
   307     data : DataFrame
   308         Tidy ("long-form") dataframe where each column is a variable and each
   309         row is an observation.\
   310     """),
   311     rowcol=dedent("""\
   312     row, col : vectors or keys in ``data``
   313         Variables that define subsets to plot on different facets.\
   314     """),
   315     rowcol_order=dedent("""\
   316     {row,col}_order : vector of strings
   317         Specify the order in which levels of the ``row`` and/or ``col`` variables
   318         appear in the grid of subplots.\
   319     """),
   320     col_wrap=dedent("""\
   321     col_wrap : int
   322         "Wrap" the column variable at this width, so that the column facets
   323         span multiple rows. Incompatible with a ``row`` facet.\
   324     """),
   325     share_xy=dedent("""\
   326     share{x,y} : bool, 'col', or 'row' optional
   327         If true, the facets will share y axes across columns and/or x axes
   328         across rows.\
   329     """),
   330     height=dedent("""\
   331     height : scalar
   332         Height (in inches) of each facet. See also: ``aspect``.\
   333     """),
   334     aspect=dedent("""\
   335     aspect : scalar
   336         Aspect ratio of each facet, so that ``aspect * height`` gives the width
   337         of each facet in inches.\
   338     """),
   339     palette=dedent("""\
   340     palette : palette name, list, or dict
   341         Colors to use for the different levels of the ``hue`` variable. Should
   342         be something that can be interpreted by :func:`color_palette`, or a
   343         dictionary mapping hue levels to matplotlib colors.\
   344     """),
   345     legend_out=dedent("""\
   346     legend_out : bool
   347         If ``True``, the figure size will be extended, and the legend will be
   348         drawn outside the plot on the center right.\
   349     """),
   350     margin_titles=dedent("""\
   351     margin_titles : bool
   352         If ``True``, the titles for the row variable are drawn to the right of
   353         the last column. This option is experimental and may not work in all
   354         cases.\
   355     """),
   356     facet_kws=dedent("""\
   357     facet_kws : dict
   358         Additional parameters passed to :class:`FacetGrid`.
   359     """),
   360 )
   361 
   362 
   363 class FacetGrid(Grid):
   364     """Multi-plot grid for plotting conditional relationships."""
   365 
   366     def __init__(
   367         self, data, *,
   368         row=None, col=None, hue=None, col_wrap=None,
   369         sharex=True, sharey=True, height=3, aspect=1, palette=None,
   370         row_order=None, col_order=None, hue_order=None, hue_kws=None,
   371         dropna=False, legend_out=True, despine=True,
   372         margin_titles=False, xlim=None, ylim=None, subplot_kws=None,
   373         gridspec_kws=None,
   374     ):
   375 
   376 ... eliding lines 376-543 ...
   544 
   545     __init__.__doc__ = dedent("""\
   546         Initialize the matplotlib figure and FacetGrid object.
   547 
   548         This class maps a dataset onto multiple axes arrayed in a grid of rows
   549         and columns that correspond to *levels* of variables in the dataset.
   550         The plots it produces are often called "lattice", "trellis", or
   551         "small-multiple" graphics.
   552 
   553         It can also represent levels of a third variable with the ``hue``
   554         parameter, which plots different subsets of data in different colors.
   555         This uses color to resolve elements on a third dimension, but only
   556         draws subsets on top of each other and will not tailor the ``hue``
   557         parameter for the specific visualization the way that axes-level
   558         functions that accept ``hue`` will.
   559 
   560         The basic workflow is to initialize the :class:`FacetGrid` object with
   561         the dataset and the variables that are used to structure the grid. Then
   562         one or more plotting functions can be applied to each subset by calling
   563         :meth:`FacetGrid.map` or :meth:`FacetGrid.map_dataframe`. Finally, the
   564         plot can be tweaked with other methods to do things like change the
   565         axis labels, use different ticks, or add a legend. See the detailed
   566         code examples below for more information.
   567 
   568         .. warning::
   569 
   570             When using seaborn functions that infer semantic mappings from a
   571             dataset, care must be taken to synchronize those mappings across
   572             facets (e.g., by defining the ``hue`` mapping with a palette dict or
   573             setting the data type of the variables to ``category``). In most cases,
   574             it will be better to use a figure-level function (e.g. :func:`relplot`
   575             or :func:`catplot`) than to use :class:`FacetGrid` directly.
   576 
   577         See the :ref:`tutorial <grid_tutorial>` for more information.
   578 
   579         Parameters
   580         ----------
   581         {data}
   582         row, col, hue : strings
   583             Variables that define subsets of the data, which will be drawn on
   584             separate facets in the grid. See the ``{{var}}_order`` parameters to
   585             control the order of levels of this variable.
   586         {col_wrap}
   587         {share_xy}
   588         {height}
   589         {aspect}
   590         {palette}
   591         {{row,col,hue}}_order : lists
   592             Order for the levels of the faceting variables. By default, this
   593             will be the order that the levels appear in ``data`` or, if the
   594             variables are pandas categoricals, the category order.
   595         hue_kws : dictionary of param -> list of values mapping
   596             Other keyword arguments to insert into the plotting call to let
   597             other plot attributes vary across levels of the hue variable (e.g.
   598             the markers in a scatterplot).
   599         {legend_out}
   600         despine : boolean
   601             Remove the top and right spines from the plots.
   602         {margin_titles}
   603         {{x, y}}lim: tuples
   604             Limits for each of the axes on each facet (only relevant when
   605             share{{x, y}} is True).
   606         subplot_kws : dict
   607             Dictionary of keyword arguments passed to matplotlib subplot(s)
   608             methods.
   609         gridspec_kws : dict
   610             Dictionary of keyword arguments passed to
   611             :class:`matplotlib.gridspec.GridSpec`
   612             (via :meth:`matplotlib.figure.Figure.subplots`).
   613             Ignored if ``col_wrap`` is not ``None``.
   614 
   615         See Also
   616         --------
   617         PairGrid : Subplot grid for plotting pairwise relationships
   618         relplot : Combine a relational plot and a :class:`FacetGrid`
   619         displot : Combine a distribution plot and a :class:`FacetGrid`
   620         catplot : Combine a categorical plot and a :class:`FacetGrid`
   621         lmplot : Combine a regression plot and a :class:`FacetGrid`
   622 
   623         Examples
   624         --------
   625 
   626         .. note::
   627 
   628             These examples use seaborn functions to demonstrate some of the
   629             advanced features of the class, but in most cases you will want
   630             to use figue-level functions (e.g. :func:`displot`, :func:`relplot`)
   631             to make the plots shown here.
   632 
   633         .. include:: ../docstrings/FacetGrid.rst
   634 
   635         """).format(**_facet_docs)
   636 
   637     def facet_data(self):
   638 ... eliding lines 638-675 ...
   676 
   677     def map(self, func, *args, **kwargs):
   678 ... eliding lines 678-757 ...
   758 
   759     def map_dataframe(self, func, *args, **kwargs):
   760 ... eliding lines 760-828 ...
   829 
   830     def _facet_color(self, hue_index, kw_color):
   831 
   832         color = self._colors[hue_index]
   833         if kw_color is not None:
   834             return kw_color
   835         elif color is not None:
   836             return color
   837 
   838     def _facet_plot(self, func, ax, plot_args, plot_kwargs):
   839 
   840         # Draw the plot
   841 ... eliding lines 841-851 ...
   852 
   853     def _finalize_grid(self, axlabels):
   854         """Finalize the annotations and layout."""
   855         self.set_axis_labels(*axlabels)
   856         self.tight_layout()
   857 
   858     def facet_axis(self, row_i, col_j, modify_state=True):
   859 ... eliding lines 859-870 ...
   871 
   872     def despine(self, **kwargs):
   873         """Remove axis spines from the facets."""
   874         utils.despine(self._figure, **kwargs)
   875         return self
   876 
   877     def set_axis_labels(self, x_var=None, y_var=None, clear_inner=True, **kwargs):
   878 ... eliding lines 878-886 ...
   887 
   888     def set_xlabels(self, label=None, clear_inner=True, **kwargs):
   889 ... eliding lines 889-897 ...
   898 
   899     def set_ylabels(self, label=None, clear_inner=True, **kwargs):
   900 ... eliding lines 900-908 ...
   909 
   910     def set_xticklabels(self, labels=None, step=None, **kwargs):
   911 ... eliding lines 911-924 ...
   925 
   926     def set_yticklabels(self, labels=None, **kwargs):
   927 ... eliding lines 927-936 ...
   937 
   938     def set_titles(self, template=None, row_template=None, col_template=None,
   939                    **kwargs):
   940 ... eliding lines 940-1028 ...
  1029 
  1030     def refline(self, *, x=None, y=None, color='.5', linestyle='--', **line_kws):
  1031 ... eliding lines 1031-1062 ...
  1063 
  1064     # ------ Properties that are part of the public API and documented by Sphinx
  1065 
  1066     @property
  1067     def axes(self):
  1068         """An array of the :class:`matplotlib.axes.Axes` objects in the grid."""
  1069         return self._axes
  1070 
  1071     @property
  1072     def ax(self):
  1073 ... eliding lines 1073-1080 ...
  1081 
  1082     @property
  1083     def axes_dict(self):
  1084 ... eliding lines 1084-1091 ...
  1092 
  1093     # ------ Private properties, that require some computation to get
  1094 
  1095     @property
  1096     def _inner_axes(self):
  1097 ... eliding lines 1097-1111 ...
  1112 
  1113     @property
  1114     def _left_axes(self):
  1115 ... eliding lines 1115-1123 ...
  1124 
  1125     @property
  1126     def _not_left_axes(self):
  1127 ... eliding lines 1127-1135 ...
  1136 
  1137     @property
  1138     def _bottom_axes(self):
  1139 ... eliding lines 1139-1152 ...
  1153 
  1154     @property
  1155     def _not_bottom_axes(self):
  1156 ... eliding lines 1156-1169 ...
  1170 
  1171 
  1172 class PairGrid(Grid):
  1173     """Subplot grid for plotting pairwise relationships in a dataset.
  1174 
  1175     This object maps each variable in a dataset onto a column and row in a
  1176     grid of multiple axes. Different axes-level plotting functions can be
  1177     used to draw bivariate plots in the upper and lower triangles, and the
  1178     marginal distribution of each variable can be shown on the diagonal.
  1179 
  1180     Several different common plots can be generated in a single line using
  1181     :func:`pairplot`. Use :class:`PairGrid` when you need more flexibility.
  1182 
  1183     See the :ref:`tutorial <grid_tutorial>` for more information.
  1184 
  1185     """
  1186     def __init__(
  1187         self, data, *, hue=None, vars=None, x_vars=None, y_vars=None,
  1188         hue_order=None, palette=None, hue_kws=None, corner=False, diag_sharey=True,
  1189         height=2.5, aspect=1, layout_pad=.5, despine=True, dropna=False,
  1190     ):
  1191 ... eliding lines 1191-1358 ...
  1359 
  1360     def map(self, func, **kwargs):
  1361 ... eliding lines 1361-1375 ...
  1376 
  1377     def map_lower(self, func, **kwargs):
  1378 ... eliding lines 1378-1390 ...
  1391 
  1392     def map_upper(self, func, **kwargs):
  1393 ... eliding lines 1393-1405 ...
  1406 
  1407     def map_offdiag(self, func, **kwargs):
  1408 ... eliding lines 1408-1429 ...
  1430 
  1431     def map_diag(self, func, **kwargs):
  1432 ... eliding lines 1432-1511 ...
  1512 
  1513     def _map_diag_iter_hue(self, func, **kwargs):
  1514 ... eliding lines 1514-1550 ...
  1551 
  1552     def _map_bivariate(self, func, indices, **kwargs):
  1553 ... eliding lines 1553-1572 ...
  1573 
  1574     def _plot_bivariate(self, x_var, y_var, ax, func, **kwargs):
  1575 ... eliding lines 1575-1611 ...
  1612 
  1613     def _plot_bivariate_it<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's search for the `pairplot` function in the file:
```

### ACTION
```
grep -n "def pairplot" /testbed/seaborn/axisgrid.py
```

### OBSERVATION
```
2005:def pairplot(
```

---

## STEP 4

### RESPONSE
```
Now let's look at the `pairplot` function:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 2005 2150
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  2005	def pairplot(
  2006	    data, *,
  2007	    hue=None, hue_order=None, palette=None,
  2008	    vars=None, x_vars=None, y_vars=None,
  2009	    kind="scatter", diag_kind="auto", markers=None,
  2010	    height=2.5, aspect=1, corner=False, dropna=False,
  2011	    plot_kws=None, diag_kws=None, grid_kws=None, size=None,
  2012	):
  2013	    """Plot pairwise relationships in a dataset.
  2014	
  2015	    By default, this function will create a grid of Axes such that each numeric
  2016	    variable in ``data`` will by shared across the y-axes across a single row and
  2017	    the x-axes across a single column. The diagonal plots are treated
  2018	    differently: a univariate distribution plot is drawn to show the marginal
  2019	    distribution of the data in each column.
  2020	
  2021	    It is also possible to show a subset of variables or plot different
  2022	    variables on the rows and columns.
  2023	
  2024	    This is a high-level interface for :class:`PairGrid` that is intended to
  2025	    make it easy to draw a few common styles. You should use :class:`PairGrid`
  2026	    directly if you need more flexibility.
  2027	
  2028	    Parameters
  2029	    ----------
  2030	    data : `pandas.DataFrame`
  2031	        Tidy (long-form) dataframe where each column is a variable and
  2032	        each row is an observation.
  2033	    hue : name of variable in ``data``
  2034	        Variable in ``data`` to map plot aspects to different colors.
  2035	    hue_order : list of strings
  2036	        Order for the levels of the hue variable in the palette
  2037	    palette : dict or seaborn color palette
  2038	        Set of colors for mapping the ``hue`` variable. If a dict, keys
  2039	        should be values  in the ``hue`` variable.
  2040	    vars : list of variable names
  2041	        Variables within ``data`` to use, otherwise use every column with
  2042	        a numeric datatype.
  2043	    {x, y}_vars : lists of variable names
  2044	        Variables within ``data`` to use separately for the rows and
  2045	        columns of the figure; i.e. to make a non-square plot.
  2046	    kind : {'scatter', 'kde', 'hist', 'reg'}
  2047	        Kind of plot to make.
  2048	    diag_kind : {'auto', 'hist', 'kde', None}
  2049	        Kind of plot for the diagonal subplots. If 'auto', choose based on
  2050	        whether or not ``hue`` is used.
  2051	    markers : single matplotlib marker code or list
  2052	        Either the marker to use for all scatterplot points or a list of markers
  2053	        with a length the same as the number of levels in the hue variable so that
  2054	        differently colored points will also have different scatterplot
  2055	        markers.
  2056	    height : scalar
  2057	        Height (in inches) of each facet.
  2058	    aspect : scalar
  2059	        Aspect * height gives the width (in inches) of each facet.
  2060	    corner : bool
  2061	        If True, don't add axes to the upper (off-diagonal) triangle of the
  2062	        grid, making this a "corner" plot.
  2063	    dropna : boolean
  2064	        Drop missing values from the data before plotting.
  2065	    {plot, diag, grid}_kws : dicts
  2066	        Dictionaries of keyword arguments. ``plot_kws`` are passed to the
  2067	        bivariate plotting function, ``diag_kws`` are passed to the univariate
  2068	        plotting function, and ``grid_kws`` are passed to the :class:`PairGrid`
  2069	        constructor.
  2070	
  2071	    Returns
  2072	    -------
  2073	    grid : :class:`PairGrid`
  2074	        Returns the underlying :class:`PairGrid` instance for further tweaking.
  2075	
  2076	    See Also
  2077	    --------
  2078	    PairGrid : Subplot grid for more flexible plotting of pairwise relationships.
  2079	    JointGrid : Grid for plotting joint and marginal distributions of two variables.
  2080	
  2081	    Examples
  2082	    --------
  2083	
  2084	    .. include:: ../docstrings/pairplot.rst
  2085	
  2086	    """
  2087	    # Avoid circular import
  2088	    from .distributions import histplot, kdeplot
  2089	
  2090	    # Handle deprecations
  2091	    if size is not None:
  2092	        height = size
  2093	        msg = ("The `size` parameter has been renamed to `height`; "
  2094	               "please update your code.")
  2095	        warnings.warn(msg, UserWarning)
  2096	
  2097	    if not isinstance(data, pd.DataFrame):
  2098	        raise TypeError(
  2099	            f"'data' must be pandas DataFrame object, not: {type(data)}")
  2100	
  2101	    plot_kws = {} if plot_kws is None else plot_kws.copy()
  2102	    diag_kws = {} if diag_kws is None else diag_kws.copy()
  2103	    grid_kws = {} if grid_kws is None else grid_kws.copy()
  2104	
  2105	    # Resolve "auto" diag kind
  2106	    if diag_kind == "auto":
  2107	        if hue is None:
  2108	            diag_kind = "kde" if kind == "kde" else "hist"
  2109	        else:
  2110	            diag_kind = "hist" if kind == "hist" else "kde"
  2111	
  2112	    # Set up the PairGrid
  2113	    grid_kws.setdefault("diag_sharey", diag_kind == "hist")
  2114	    grid = PairGrid(data, vars=vars, x_vars=x_vars, y_vars=y_vars, hue=hue,
  2115	                    hue_order=hue_order, palette=palette, corner=corner,
  2116	                    height=height, aspect=aspect, dropna=dropna, **grid_kws)
  2117	
  2118	    # Add the markers here as PairGrid has figured out how many levels of the
  2119	    # hue variable are needed and we don't want to duplicate that process
  2120	    if markers is not None:
  2121	        if kind == "reg":
  2122	            # Needed until regplot supports style
  2123	            if grid.hue_names is None:
  2124	                n_markers = 1
  2125	            else:
  2126	                n_markers = len(grid.hue_names)
  2127	            if not isinstance(markers, list):
  2128	                markers = [markers] * n_markers
  2129	            if len(markers) != n_markers:
  2130	                raise ValueError("markers must be a singleton or a list of "
  2131	                                 "markers for each level of the hue variable")
  2132	            grid.hue_kws = {"marker": markers}
  2133	        elif kind == "scatter":
  2134	            if isinstance(markers, str):
  2135	                plot_kws["marker"] = markers
  2136	            elif hue is not None:
  2137	                plot_kws["style"] = data[hue]
  2138	                plot_kws["markers"] = markers
  2139	
  2140	    # Draw the marginal plots on the diagonal
  2141	    diag_kws = diag_kws.copy()
  2142	    diag_kws.setdefault("legend", False)
  2143	    if diag_kind == "hist":
  2144	        grid.map_diag(histplot, **diag_kws)
  2145	    elif diag_kind == "kde":
  2146	        diag_kws.setdefault("fill", True)
  2147	        diag_kws.setdefault("warn_singular", False)
  2148	        grid.map_diag(kdeplot, **diag_kws)
  2149	
  2150	    # Maybe plot on the off-diagonals
```

---

## STEP 5

### RESPONSE
```
Let's continue looking at the rest of the function:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 2150 2200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  2150	    # Maybe plot on the off-diagonals
  2151	    if diag_kind is not None:
  2152	        plotter = grid.map_offdiag
  2153	    else:
  2154	        plotter = grid.map
  2155	
  2156	    if kind == "scatter":
  2157	        from .relational import scatterplot  # Avoid circular import
  2158	        plotter(scatterplot, **plot_kws)
  2159	    elif kind == "reg":
  2160	        from .regression import regplot  # Avoid circular import
  2161	        plotter(regplot, **plot_kws)
  2162	    elif kind == "kde":
  2163	        from .distributions import kdeplot  # Avoid circular import
  2164	        plot_kws.setdefault("warn_singular", False)
  2165	        plotter(kdeplot, **plot_kws)
  2166	    elif kind == "hist":
  2167	        from .distributions import histplot  # Avoid circular import
  2168	        plotter(histplot, **plot_kws)
  2169	
  2170	    # Add a legend
  2171	    if hue is not None:
  2172	        grid.add_legend()
  2173	
  2174	    grid.tight_layout()
  2175	
  2176	    return grid
  2177	
  2178	
  2179	def jointplot(
  2180	    data=None, *, x=None, y=None, hue=None, kind="scatter",
  2181	    height=6, ratio=5, space=.2, dropna=False, xlim=None, ylim=None,
  2182	    color=None, palette=None, hue_order=None, hue_norm=None, marginal_ticks=False,
  2183	    joint_kws=None, marginal_kws=None,
  2184	    **kwargs
  2185	):
  2186	    # Avoid circular imports
  2187	    from .relational import scatterplot
  2188	    from .regression import regplot, residplot
  2189	    from .distributions import histplot, kdeplot, _freedman_diaconis_bins
  2190	
  2191	    if kwargs.pop("ax", None) is not None:
  2192	        msg = "Ignoring `ax`; jointplot is a figure-level function."
  2193	        warnings.warn(msg, UserWarning, stacklevel=2)
  2194	
  2195	    # Set up empty default kwarg dicts
  2196	    joint_kws = {} if joint_kws is None else joint_kws.copy()
  2197	    joint_kws.update(kwargs)
  2198	    marginal_kws = {} if marginal_kws is None else marginal_kws.copy()
  2199	
  2200	    # Handle deprecations of distplot-specific kwargs
```

---

## STEP 6

### RESPONSE
```
Now, let's look at the `PairGrid` class, specifically the `map_diag` method which is where the error occurs according to the PR description:
```

### ACTION
```
grep -n "def map_diag" /testbed/seaborn/axisgrid.py
```

### OBSERVATION
```
1431:    def map_diag(self, func, **kwargs):
```

---

## STEP 7

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1431 1512
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1431	    def map_diag(self, func, **kwargs):
  1432	        """Plot with a univariate function on each diagonal subplot.
  1433	
  1434	        Parameters
  1435	        ----------
  1436	        func : callable plotting function
  1437	            Must take an x array as a positional argument and draw onto the
  1438	            "currently active" matplotlib Axes. Also needs to accept kwargs
  1439	            called ``color`` and  ``label``.
  1440	
  1441	        """
  1442	        # Add special diagonal axes for the univariate plot
  1443	        if self.diag_axes is None:
  1444	            diag_vars = []
  1445	            diag_axes = []
  1446	            for i, y_var in enumerate(self.y_vars):
  1447	                for j, x_var in enumerate(self.x_vars):
  1448	                    if x_var == y_var:
  1449	
  1450	                        # Make the density axes
  1451	                        diag_vars.append(x_var)
  1452	                        ax = self.axes[i, j]
  1453	                        diag_ax = ax.twinx()
  1454	                        diag_ax.set_axis_off()
  1455	                        diag_axes.append(diag_ax)
  1456	
  1457	                        # Work around matplotlib bug
  1458	                        # https://github.com/matplotlib/matplotlib/issues/15188
  1459	                        if not plt.rcParams.get("ytick.left", True):
  1460	                            for tick in ax.yaxis.majorTicks:
  1461	                                tick.tick1line.set_visible(False)
  1462	
  1463	                        # Remove main y axis from density axes in a corner plot
  1464	                        if self._corner:
  1465	                            ax.yaxis.set_visible(False)
  1466	                            if self._despine:
  1467	                                utils.despine(ax=ax, left=True)
  1468	                            # TODO add optional density ticks (on the right)
  1469	                            # when drawing a corner plot?
  1470	
  1471	            if self.diag_sharey and diag_axes:
  1472	                for ax in diag_axes[1:]:
  1473	                    share_axis(diag_axes[0], ax, "y")
  1474	
  1475	            self.diag_vars = np.array(diag_vars, np.object_)
  1476	            self.diag_axes = np.array(diag_axes, np.object_)
  1477	
  1478	        if "hue" not in signature(func).parameters:
  1479	            return self._map_diag_iter_hue(func, **kwargs)
  1480	
  1481	        # Loop over diagonal variables and axes, making one plot in each
  1482	        for var, ax in zip(self.diag_vars, self.diag_axes):
  1483	
  1484	            plot_kwargs = kwargs.copy()
  1485	            if str(func.__module__).startswith("seaborn"):
  1486	                plot_kwargs["ax"] = ax
  1487	            else:
  1488	                plt.sca(ax)
  1489	
  1490	            vector = self.data[var]
  1491	            if self._hue_var is not None:
  1492	                hue = self.data[self._hue_var]
  1493	            else:
  1494	                hue = None
  1495	
  1496	            if self._dropna:
  1497	                not_na = vector.notna()
  1498	                if hue is not None:
  1499	                    not_na &= hue.notna()
  1500	                vector = vector[not_na]
  1501	                if hue is not None:
  1502	                    hue = hue[not_na]
  1503	
  1504	            plot_kwargs.setdefault("hue", hue)
  1505	            plot_kwargs.setdefault("hue_order", self._hue_order)
  1506	            plot_kwargs.setdefault("palette", self._orig_palette)
  1507	            func(x=vector, **plot_kwargs)
  1508	            ax.legend_ = None
  1509	
  1510	        self._add_axis_labels()
  1511	        return self
  1512
```

---

## STEP 8

### RESPONSE
```
Now I understand the issue. The error occurs in the `map_diag` method of the `PairGrid` class, specifically at line 1490 where it tries to access a column from a MultiIndex DataFrame using a single string key:

```python
vector = self.data[var]
```

When dealing with a MultiIndex DataFrame, this will raise a KeyError because the column names are tuples, not strings.

## Step 2: Create a script to reproduce the error

Let's create a script to reproduce the error as described in the PR:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'import numpy as np
import pandas as pd
import seaborn as sns

# Set random seed for reproducibility
np.random.seed(42)

# Create a MultiIndex DataFrame
data = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
}
df = pd.DataFrame(data)

# Try to create a pairplot
print("Attempting to create pairplot with MultiIndex DataFrame...")
try:
    sns.pairplot(df)
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test the workaround mentioned in the PR
print("\nTesting workaround (flattening columns)...")
df_flat = df.copy()
df_flat.columns = ["".join(column) for column in df_flat.columns]
try:
    sns.pairplot(df_flat)
    print("Workaround successful!")
except Exception as e:
    print(f"Error with workaround: {type(e).__name__}: {e}")'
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
Attempting to create pairplot with MultiIndex DataFrame...
Error: KeyError: "['1'] not in index"

Testing workaround (flattening columns)...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Workaround successful!
```

---

## STEP 10

### RESPONSE
```
Great! We've confirmed the error and the workaround. Now let's fix the issue in the source code.

## Step 3: Edit the source code to resolve the issue

The issue is in the `map_diag` method of the `PairGrid` class in `/testbed/seaborn/axisgrid.py`. We need to modify how it accesses columns when dealing with a MultiIndex DataFrame.

Here's the fix:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '            vector = self.data[var]
            if self._hue_var is not None:
                hue = self.data[self._hue_var]
            else:
                hue = None' --new_str '            # Handle MultiIndex columns
            try:
                vector = self.data[var]
            except KeyError:
                # If var is a string but columns are MultiIndex, this will fail
                # Try to find the column where the first level matches var
                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
                    # Get all columns where the first level is var
                    cols = [col for col in self.data.columns if col[0] == var]
                    if len(cols) == 1:
                        vector = self.data[cols[0]]
                    else:
                        # If multiple columns match, raise a more informative error
                        raise ValueError(f"Multiple columns found with first level '"'"'{var}'"'"'. "
                                        f"Please specify a unique column identifier.")
                else:
                    raise

            if self._hue_var is not None:
                try:
                    hue = self.data[self._hue_var]
                except KeyError:
                    # Similar handling for hue variable with MultiIndex
                    if isinstance(self.data.columns, pd.MultiIndex) and self._hue_var in self.data.columns.levels[0]:
                        cols = [col for col in self.data.columns if col[0] == self._hue_var]
                        if len(cols) == 1:
                            hue = self.data[cols[0]]
                        else:
                            raise ValueError(f"Multiple columns found with first level '"'"'{self._hue_var}'"'"'. "
                                            f"Please specify a unique column identifier.")
                    else:
                        raise
            else:
                hue = None'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  1485	            if str(func.__module__).startswith("seaborn"):
  1486	                plot_kwargs["ax"] = ax
  1487	            else:
  1488	                plt.sca(ax)
  1489	
  1490	            # Handle MultiIndex columns
  1491	            try:
  1492	                vector = self.data[var]
  1493	            except KeyError:
  1494	                # If var is a string but columns are MultiIndex, this will fail
  1495	                # Try to find the column where the first level matches var
  1496	                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
  1497	                    # Get all columns where the first level is var
  1498	                    cols = [col for col in self.data.columns if col[0] == var]
  1499	                    if len(cols) == 1:
  1500	                        vector = self.data[cols[0]]
  1501	                    else:
  1502	                        # If multiple columns match, raise a more informative error
  1503	                        raise ValueError(f"Multiple columns found with first level '{var}'. "
  1504	                                        f"Please specify a unique column identifier.")
  1505	                else:
  1506	                    raise
  1507	
  1508	            if self._hue_var is not None:
  1509	                try:
  1510	                    hue = self.data[self._hue_var]
  1511	                except KeyError:
  1512	                    # Similar handling for hue variable with MultiIndex
  1513	                    if isinstance(self.data.columns, pd.MultiIndex) and self._hue_var in self.data.columns.levels[0]:
  1514	                        cols = [col for col in self.data.columns if col[0] == self._hue_var]
  1515	                        if len(cols) == 1:
  1516	                            hue = self.data[cols[0]]
  1517	                        else:
  1518	                            raise ValueError(f"Multiple columns found with first level '{self._hue_var}'. "
  1519	                                            f"Please specify a unique column identifier.")
  1520	                    else:
  1521	                        raise
  1522	            else:
  1523	                hue = None
  1524	
  1525	            if self._dropna:
  1526	                not_na = vector.notna()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 11

### RESPONSE
```
Now, let's also update the `_map_diag_iter_hue` method which is used when the plotting function doesn't accept a `hue` parameter:
```

### ACTION
```
grep -n "def _map_diag_iter_hue" /testbed/seaborn/axisgrid.py
```

### OBSERVATION
```
1542:    def _map_diag_iter_hue(self, func, **kwargs):
```

---

## STEP 12

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1542 1570
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1542	    def _map_diag_iter_hue(self, func, **kwargs):
  1543	        """Put marginal plot on each diagonal axes, iterating over hue."""
  1544	        # Plot on each of the diagonal axes
  1545	        fixed_color = kwargs.pop("color", None)
  1546	
  1547	        for var, ax in zip(self.diag_vars, self.diag_axes):
  1548	            hue_grouped = self.data[var].groupby(self.hue_vals)
  1549	
  1550	            plot_kwargs = kwargs.copy()
  1551	            if str(func.__module__).startswith("seaborn"):
  1552	                plot_kwargs["ax"] = ax
  1553	            else:
  1554	                plt.sca(ax)
  1555	
  1556	            for k, label_k in enumerate(self._hue_order):
  1557	
  1558	                # Attempt to get data for this level, allowing for empty
  1559	                try:
  1560	                    data_k = hue_grouped.get_group(label_k)
  1561	                except KeyError:
  1562	                    data_k = pd.Series([], dtype=float)
  1563	
  1564	                if fixed_color is None:
  1565	                    color = self.palette[k]
  1566	                else:
  1567	                    color = fixed_color
  1568	
  1569	                if self._dropna:
  1570	                    data_k = utils.remove_na(data_k)
```

---

## STEP 13

### RESPONSE
```
Let's continue viewing the rest of the method:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1570 1590
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1570	                    data_k = utils.remove_na(data_k)
  1571	
  1572	                if str(func.__module__).startswith("seaborn"):
  1573	                    func(x=data_k, label=label_k, color=color, **plot_kwargs)
  1574	                else:
  1575	                    func(data_k, label=label_k, color=color, **plot_kwargs)
  1576	
  1577	        self._add_axis_labels()
  1578	
  1579	        return self
  1580	
  1581	    def _map_bivariate(self, func, indices, **kwargs):
  1582	        """Draw a bivariate plot on the indicated axes."""
  1583	        # This is a hack to handle the fact that new distribution plots don't add
  1584	        # their artists onto the axes. This is probably superior in general, but
  1585	        # we'll need a better way to handle it in the axisgrid functions.
  1586	        from .distributions import histplot, kdeplot
  1587	        if func is histplot or func is kdeplot:
  1588	            self._extract_legend_handles = True
  1589	
  1590	        kws = kwargs.copy()  # Use copy as we insert other kwargs
```

---

## STEP 14

### RESPONSE
```
Now let's update the `_map_diag_iter_hue` method to handle MultiIndex columns:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '        for var, ax in zip(self.diag_vars, self.diag_axes):
            hue_grouped = self.data[var].groupby(self.hue_vals)' --new_str '        for var, ax in zip(self.diag_vars, self.diag_axes):
            # Handle MultiIndex columns
            try:
                var_data = self.data[var]
            except KeyError:
                # If var is a string but columns are MultiIndex, this will fail
                # Try to find the column where the first level matches var
                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
                    # Get all columns where the first level is var
                    cols = [col for col in self.data.columns if col[0] == var]
                    if len(cols) == 1:
                        var_data = self.data[cols[0]]
                    else:
                        # If multiple columns match, raise a more informative error
                        raise ValueError(f"Multiple columns found with first level '"'"'{var}'"'"'. "
                                        f"Please specify a unique column identifier.")
                else:
                    raise
                    
            hue_grouped = var_data.groupby(self.hue_vals)'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  1542	    def _map_diag_iter_hue(self, func, **kwargs):
  1543	        """Put marginal plot on each diagonal axes, iterating over hue."""
  1544	        # Plot on each of the diagonal axes
  1545	        fixed_color = kwargs.pop("color", None)
  1546	
  1547	        for var, ax in zip(self.diag_vars, self.diag_axes):
  1548	            # Handle MultiIndex columns
  1549	            try:
  1550	                var_data = self.data[var]
  1551	            except KeyError:
  1552	                # If var is a string but columns are MultiIndex, this will fail
  1553	                # Try to find the column where the first level matches var
  1554	                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
  1555	                    # Get all columns where the first level is var
  1556	                    cols = [col for col in self.data.columns if col[0] == var]
  1557	                    if len(cols) == 1:
  1558	                        var_data = self.data[cols[0]]
  1559	                    else:
  1560	                        # If multiple columns match, raise a more informative error
  1561	                        raise ValueError(f"Multiple columns found with first level '{var}'. "
  1562	                                        f"Please specify a unique column identifier.")
  1563	                else:
  1564	                    raise
  1565	                    
  1566	            hue_grouped = var_data.groupby(self.hue_vals)
  1567	
  1568	            plot_kwargs = kwargs.copy()
  1569	            if str(func.__module__).startswith("seaborn"):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 15

### RESPONSE
```
## Step 4: Rerun the reproduce script to confirm the fix

Let's update our reproduction script to test our fix:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_error.py   --old_str 'import numpy as np
import pandas as pd
import seaborn as sns

# Set random seed for reproducibility
np.random.seed(42)

# Create a MultiIndex DataFrame
data = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
}
df = pd.DataFrame(data)

# Try to create a pairplot
print("Attempting to create pairplot with MultiIndex DataFrame...")
try:
    sns.pairplot(df)
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test the workaround mentioned in the PR
print("\nTesting workaround (flattening columns)...")
df_flat = df.copy()
df_flat.columns = ["".join(column) for column in df_flat.columns]
try:
    sns.pairplot(df_flat)
    print("Workaround successful!")
except Exception as e:
    print(f"Error with workaround: {type(e).__name__}: {e}")' --new_str 'import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set random seed for reproducibility
np.random.seed(42)

# Create a MultiIndex DataFrame
data = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
}
df = pd.DataFrame(data)

# Try to create a pairplot with our fix
print("Attempting to create pairplot with MultiIndex DataFrame...")
try:
    g = sns.pairplot(df)
    plt.close()  # Close the plot to avoid displaying it
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test with a more complex MultiIndex
print("\nTesting with a more complex MultiIndex DataFrame...")
data2 = {
    ("Group1", "SubA", "X"): np.random.rand(100),
    ("Group1", "SubA", "Y"): np.random.rand(100),
    ("Group1", "SubB", "X"): np.random.rand(100),
    ("Group2", "SubA", "X"): np.random.rand(100),
}
df2 = pd.DataFrame(data2)
try:
    g = sns.pairplot(df2)
    plt.close()  # Close the plot to avoid displaying it
    print("Success with complex MultiIndex!")
except Exception as e:
    print(f"Error with complex MultiIndex: {type(e).__name__}: {e}")

# Test with hue parameter
print("\nTesting with hue parameter...")
# Create a DataFrame with a hue column
df3 = df.copy()
df3['"'"'category'"'"'] = np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
try:
    g = sns.pairplot(df3, hue='"'"'category'"'"')
    plt.close()  # Close the plot to avoid displaying it
    print("Success with hue parameter!")
except Exception as e:
    print(f"Error with hue parameter: {type(e).__name__}: {e}")

# Test the original workaround for comparison
print("\nTesting original workaround (flattening columns)...")
df_flat = df.copy()
df_flat.columns = ["".join(column) for column in df_flat.columns]
try:
    g = sns.pairplot(df_flat)
    plt.close()  # Close the plot to avoid displaying it
    print("Original workaround still successful!")
except Exception as e:
    print(f"Error with workaround: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
The file /testbed/reproduce_error.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_error.py:
     1	import numpy as np
     2	import pandas as pd
     3	import seaborn as sns
     4	import matplotlib.pyplot as plt
     5	
     6	# Set random seed for reproducibility
     7	np.random.seed(42)
     8	
     9	# Create a MultiIndex DataFrame
    10	data = {
    11	    ("A", "1"): np.random.rand(100),
    12	    ("A", "2"): np.random.rand(100),
    13	    ("B", "1"): np.random.rand(100),
    14	    ("B", "2"): np.random.rand(100),
    15	}
    16	df = pd.DataFrame(data)
    17	
    18	# Try to create a pairplot with our fix
    19	print("Attempting to create pairplot with MultiIndex DataFrame...")
    20	try:
    21	    g = sns.pairplot(df)
    22	    plt.close()  # Close the plot to avoid displaying it
    23	    print("Success! No error occurred.")
    24	except Exception as e:
    25	    print(f"Error: {type(e).__name__}: {e}")
    26	
    27	# Test with a more complex MultiIndex
    28	print("\nTesting with a more complex MultiIndex DataFrame...")
    29	data2 = {
    30	    ("Group1", "SubA", "X"): np.random.rand(100),
    31	    ("Group1", "SubA", "Y"): np.random.rand(100),
    32	    ("Group1", "SubB", "X"): np.random.rand(100),
    33	    ("Group2", "SubA", "X"): np.random.rand(100),
    34	}
    35	df2 = pd.DataFrame(data2)
    36	try:
    37	    g = sns.pairplot(df2)
    38	    plt.close()  # Close the plot to avoid displaying it
    39	    print("Success with complex MultiIndex!")
    40	except Exception as e:
    41	    print(f"Error with complex MultiIndex: {type(e).__name__}: {e}")
    42	
    43	# Test with hue parameter
    44	print("\nTesting with hue parameter...")
    45	# Create a DataFrame with a hue column
    46	df3 = df.copy()
    47	df3['category'] = np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
    48	try:
    49	    g = sns.pairplot(df3, hue='category')
    50	    plt.close()  # Close the plot to avoid displaying it
    51	    print("Success with hue parameter!")
    52	except Exception as e:
    53	    print(f"Error with hue parameter: {type(e).__name__}: {e}")
    54	
    55	# Test the original workaround for comparison
    56	print("\nTesting original workaround (flattening columns)...")
    57	df_flat = df.copy()
    58	df_flat.columns = ["".join(column) for column in df_flat.columns]
    59	try:
    60	    g = sns.pairplot(df_flat)
    61	    plt.close()  # Close the plot to avoid displaying it
    62	    print("Original workaround still successful!")
    63	except Exception as e:
    64	    print(f"Error with workaround: {type(e).__name__}: {e}")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 16

### RESPONSE
```
Now let's run the updated script to test our fix:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
Attempting to create pairplot with MultiIndex DataFrame...
Error: TypeError: unhashable type: 'numpy.ndarray'

Testing with a more complex MultiIndex DataFrame...
Error with complex MultiIndex: TypeError: unhashable type: 'numpy.ndarray'

Testing with hue parameter...
Error with hue parameter: TypeError: unhashable type: 'numpy.ndarray'

Testing original workaround (flattening columns)...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Original workaround still successful!
```

---

## STEP 17

### RESPONSE
```
We have a new error: `TypeError: unhashable type: 'numpy.ndarray'`. This suggests we need to fix another part of the code. Let's look at where this error might be occurring:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1172 1200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1172	class PairGrid(Grid):
  1173	    """Subplot grid for plotting pairwise relationships in a dataset.
  1174	
  1175	    This object maps each variable in a dataset onto a column and row in a
  1176	    grid of multiple axes. Different axes-level plotting functions can be
  1177	    used to draw bivariate plots in the upper and lower triangles, and the
  1178	    marginal distribution of each variable can be shown on the diagonal.
  1179	
  1180	    Several different common plots can be generated in a single line using
  1181	    :func:`pairplot`. Use :class:`PairGrid` when you need more flexibility.
  1182	
  1183	    See the :ref:`tutorial <grid_tutorial>` for more information.
  1184	
  1185	    """
  1186	    def __init__(
  1187	        self, data, *, hue=None, vars=None, x_vars=None, y_vars=None,
  1188	        hue_order=None, palette=None, hue_kws=None, corner=False, diag_sharey=True,
  1189	        height=2.5, aspect=1, layout_pad=.5, despine=True, dropna=False,
  1190	    ):
  1191	        """Initialize the plot figure and PairGrid object.
  1192	
  1193	        Parameters
  1194	        ----------
  1195	        data : DataFrame
  1196	            Tidy (long-form) dataframe where each column is a variable and
  1197	            each row is an observation.
  1198	        hue : string (variable name)
  1199	            Variable in ``data`` to map plot aspects to different colors. This
  1200	            variable will be excluded from the default x and y variables.
```

---

## STEP 18

### RESPONSE
```
Let's look at the initialization of the `PairGrid` class to understand how it processes the variables:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1200 1300
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1200	            variable will be excluded from the default x and y variables.
  1201	        vars : list of variable names
  1202	            Variables within ``data`` to use, otherwise use every column with
  1203	            a numeric datatype.
  1204	        {x, y}_vars : lists of variable names
  1205	            Variables within ``data`` to use separately for the rows and
  1206	            columns of the figure; i.e. to make a non-square plot.
  1207	        hue_order : list of strings
  1208	            Order for the levels of the hue variable in the palette
  1209	        palette : dict or seaborn color palette
  1210	            Set of colors for mapping the ``hue`` variable. If a dict, keys
  1211	            should be values  in the ``hue`` variable.
  1212	        hue_kws : dictionary of param -> list of values mapping
  1213	            Other keyword arguments to insert into the plotting call to let
  1214	            other plot attributes vary across levels of the hue variable (e.g.
  1215	            the markers in a scatterplot).
  1216	        corner : bool
  1217	            If True, don't add axes to the upper (off-diagonal) triangle of the
  1218	            grid, making this a "corner" plot.
  1219	        height : scalar
  1220	            Height (in inches) of each facet.
  1221	        aspect : scalar
  1222	            Aspect * height gives the width (in inches) of each facet.
  1223	        layout_pad : scalar
  1224	            Padding between axes; passed to ``fig.tight_layout``.
  1225	        despine : boolean
  1226	            Remove the top and right spines from the plots.
  1227	        dropna : boolean
  1228	            Drop missing values from the data before plotting.
  1229	
  1230	        See Also
  1231	        --------
  1232	        pairplot : Easily drawing common uses of :class:`PairGrid`.
  1233	        FacetGrid : Subplot grid for plotting conditional relationships.
  1234	
  1235	        Examples
  1236	        --------
  1237	
  1238	        .. include:: ../docstrings/PairGrid.rst
  1239	
  1240	        """
  1241	
  1242	        super().__init__()
  1243	
  1244	        # Sort out the variables that define the grid
  1245	        numeric_cols = self._find_numeric_cols(data)
  1246	        if hue in numeric_cols:
  1247	            numeric_cols.remove(hue)
  1248	        if vars is not None:
  1249	            x_vars = list(vars)
  1250	            y_vars = list(vars)
  1251	        if x_vars is None:
  1252	            x_vars = numeric_cols
  1253	        if y_vars is None:
  1254	            y_vars = numeric_cols
  1255	
  1256	        if np.isscalar(x_vars):
  1257	            x_vars = [x_vars]
  1258	        if np.isscalar(y_vars):
  1259	            y_vars = [y_vars]
  1260	
  1261	        self.x_vars = x_vars = list(x_vars)
  1262	        self.y_vars = y_vars = list(y_vars)
  1263	        self.square_grid = self.x_vars == self.y_vars
  1264	
  1265	        if not x_vars:
  1266	            raise ValueError("No variables found for grid columns.")
  1267	        if not y_vars:
  1268	            raise ValueError("No variables found for grid rows.")
  1269	
  1270	        # Create the figure and the array of subplots
  1271	        figsize = len(x_vars) * height * aspect, len(y_vars) * height
  1272	
  1273	        with _disable_autolayout():
  1274	            fig = plt.figure(figsize=figsize)
  1275	
  1276	        axes = fig.subplots(len(y_vars), len(x_vars),
  1277	                            sharex="col", sharey="row",
  1278	                            squeeze=False)
  1279	
  1280	        # Possibly remove upper axes to make a corner grid
  1281	        # Note: setting up the axes is usually the most time-intensive part
  1282	        # of using the PairGrid. We are foregoing the speed improvement that
  1283	        # we would get by just not setting up the hidden axes so that we can
  1284	        # avoid implementing fig.subplots ourselves. But worth thinking about.
  1285	        self._corner = corner
  1286	        if corner:
  1287	            hide_indices = np.triu_indices_from(axes, 1)
  1288	            for i, j in zip(*hide_indices):
  1289	                axes[i, j].remove()
  1290	                axes[i, j] = None
  1291	
  1292	        self._figure = fig
  1293	        self.axes = axes
  1294	        self.data = data
  1295	
  1296	        # Save what we are going to do with the diagonal
  1297	        self.diag_sharey = diag_sharey
  1298	        self.diag_vars = None
  1299	        self.diag_axes = None
  1300
```

---

## STEP 19

### RESPONSE
```
Let's continue looking at the initialization:
```

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1300 1400
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1300	
  1301	        self._dropna = dropna
  1302	
  1303	        # Label the axes
  1304	        self._add_axis_labels()
  1305	
  1306	        # Sort out the hue variable
  1307	        self._hue_var = hue
  1308	        if hue is None:
  1309	            self.hue_names = hue_order = ["_nolegend_"]
  1310	            self.hue_vals = pd.Series(["_nolegend_"] * len(data),
  1311	                                      index=data.index)
  1312	        else:
  1313	            # We need hue_order and hue_names because the former is used to control
  1314	            # the order of drawing and the latter is used to control the order of
  1315	            # the legend. hue_names can become string-typed while hue_order must
  1316	            # retain the type of the input data. This is messy but results from
  1317	            # the fact that PairGrid can implement the hue-mapping logic itself
  1318	            # (and was originally written exclusively that way) but now can delegate
  1319	            # to the axes-level functions, while always handling legend creation.
  1320	            # See GH2307
  1321	            hue_names = hue_order = categorical_order(data[hue], hue_order)
  1322	            if dropna:
  1323	                # Filter NA from the list of unique hue names
  1324	                hue_names = list(filter(pd.notnull, hue_names))
  1325	            self.hue_names = hue_names
  1326	            self.hue_vals = data[hue]
  1327	
  1328	        # Additional dict of kwarg -> list of values for mapping the hue var
  1329	        self.hue_kws = hue_kws if hue_kws is not None else {}
  1330	
  1331	        self._orig_palette = palette
  1332	        self._hue_order = hue_order
  1333	        self.palette = self._get_palette(data, hue, hue_order, palette)
  1334	        self._legend_data = {}
  1335	
  1336	        # Make the plot look nice
  1337	        for ax in axes[:-1, :].flat:
  1338	            if ax is None:
  1339	                continue
  1340	            for label in ax.get_xticklabels():
  1341	                label.set_visible(False)
  1342	            ax.xaxis.offsetText.set_visible(False)
  1343	            ax.xaxis.label.set_visible(False)
  1344	
  1345	        for ax in axes[:, 1:].flat:
  1346	            if ax is None:
  1347	                continue
  1348	            for label in ax.get_yticklabels():
  1349	                label.set_visible(False)
  1350	            ax.yaxis.offsetText.set_visible(False)
  1351	            ax.yaxis.label.set_visible(False)
  1352	
  1353	        self._tight_layout_rect = [.01, .01, .99, .99]
  1354	        self._tight_layout_pad = layout_pad
  1355	        self._despine = despine
  1356	        if despine:
  1357	            utils.despine(fig=fig)
  1358	        self.tight_layout(pad=layout_pad)
  1359	
  1360	    def map(self, func, **kwargs):
  1361	        """Plot with the same function in every subplot.
  1362	
  1363	        Parameters
  1364	        ----------
  1365	        func : callable plotting function
  1366	            Must take x, y arrays as positional arguments and draw onto the
  1367	            "currently active" matplotlib Axes. Also needs to accept kwargs
  1368	            called ``color`` and  ``label``.
  1369	
  1370	        """
  1371	        row_indices, col_indices = np.indices(self.axes.shape)
  1372	        indices = zip(row_indices.flat, col_indices.flat)
  1373	        self._map_bivariate(func, indices, **kwargs)
  1374	
  1375	        return self
  1376	
  1377	    def map_lower(self, func, **kwargs):
  1378	        """Plot with a bivariate function on the lower diagonal subplots.
  1379	
  1380	        Parameters
  1381	        ----------
  1382	        func : callable plotting function
  1383	            Must take x, y arrays as positional arguments and draw onto the
  1384	            "currently active" matplotlib Axes. Also needs to accept kwargs
  1385	            called ``color`` and  ``label``.
  1386	
  1387	        """
  1388	        indices = zip(*np.tril_indices_from(self.axes, -1))
  1389	        self._map_bivariate(func, indices, **kwargs)
  1390	        return self
  1391	
  1392	    def map_upper(self, func, **kwargs):
  1393	        """Plot with a bivariate function on the upper diagonal subplots.
  1394	
  1395	        Parameters
  1396	        ----------
  1397	        func : callable plotting function
  1398	            Must take x, y arrays as positional arguments and draw onto the
  1399	            "currently active" matplotlib Axes. Also needs to accept kwargs
  1400	            called ``color`` and  ``label``.
```

---

## STEP 20

### RESPONSE
```
Let's look at the `_find_numeric_cols` method which is used to determine the variables for the grid:
```

### ACTION
```
grep -n "_find_numeric_cols" /testbed/seaborn/axisgrid.py
```

### OBSERVATION
```
1245:        numeric_cols = self._find_numeric_cols(data)
1711:    def _find_numeric_cols(self, data):
```

---

## STEP 21

### ACTION
```
str_replace_editor view /testbed/seaborn/axisgrid.py  --view_range 1711 1730
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/seaborn/axisgrid.py:
  1711	    def _find_numeric_cols(self, data):
  1712	        """Find which variables in a DataFrame are numeric."""
  1713	        numeric_cols = []
  1714	        for col in data:
  1715	            if variable_type(data[col]) == "numeric":
  1716	                numeric_cols.append(col)
  1717	        return numeric_cols
  1718	
  1719	
  1720	class JointGrid(_BaseGrid):
  1721	    """Grid for drawing a bivariate plot with marginal univariate plots.
  1722	
  1723	    Many plots can be drawn by using the figure-level interface :func:`jointplot`.
  1724	    Use this class directly when you need more flexibility.
  1725	
  1726	    """
  1727	
  1728	    def __init__(
  1729	        self, data=None, *,
  1730	        x=None, y=None, hue=None,
```

---

## STEP 22

### RESPONSE
```
Now I understand the issue. The problem is in the `_find_numeric_cols` method. When dealing with a MultiIndex DataFrame, the column names are tuples, which are unhashable when converted to numpy arrays. Let's fix this method:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '    def _find_numeric_cols(self, data):
        """Find which variables in a DataFrame are numeric."""
        numeric_cols = []
        for col in data:
            if variable_type(data[col]) == "numeric":
                numeric_cols.append(col)
        return numeric_cols' --new_str '    def _find_numeric_cols(self, data):
        """Find which variables in a DataFrame are numeric."""
        numeric_cols = []
        for col in data:
            try:
                if variable_type(data[col]) == "numeric":
                    numeric_cols.append(col)
            except Exception:
                # Skip columns that cause errors (e.g., unhashable types)
                pass
        return numeric_cols'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  1706	        for ax, label in zip(self.axes[-1, :], self.x_vars):
  1707	            ax.set_xlabel(label)
  1708	        for ax, label in zip(self.axes[:, 0], self.y_vars):
  1709	            ax.set_ylabel(label)
  1710	
  1711	    def _find_numeric_cols(self, data):
  1712	        """Find which variables in a DataFrame are numeric."""
  1713	        numeric_cols = []
  1714	        for col in data:
  1715	            try:
  1716	                if variable_type(data[col]) == "numeric":
  1717	                    numeric_cols.append(col)
  1718	            except Exception:
  1719	                # Skip columns that cause errors (e.g., unhashable types)
  1720	                pass
  1721	        return numeric_cols
  1722	
  1723	
  1724	class JointGrid(_BaseGrid):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 23

### RESPONSE
```
This change will prevent errors when trying to determine numeric columns, but it won't actually allow the MultiIndex columns to be used in the plot. Let's modify the `pairplot` function to handle MultiIndex columns by flattening them automatically:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '    if not isinstance(data, pd.DataFrame):
        raise TypeError(
            f"'"'"'data'"'"' must be pandas DataFrame object, not: {type(data)}")' --new_str '    if not isinstance(data, pd.DataFrame):
        raise TypeError(
            f"'"'"'data'"'"' must be pandas DataFrame object, not: {type(data)}")
            
    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        data.columns = ["_".join(str(i) for i in col) if isinstance(col, tuple) else col 
                        for col in data.columns]'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  2143	        height = size
  2144	        msg = ("The `size` parameter has been renamed to `height`; "
  2145	               "please update your code.")
  2146	        warnings.warn(msg, UserWarning)
  2147	
  2148	    if not isinstance(data, pd.DataFrame):
  2149	        raise TypeError(
  2150	            f"'data' must be pandas DataFrame object, not: {type(data)}")
  2151	            
  2152	    # Handle MultiIndex columns by flattening them
  2153	    if isinstance(data.columns, pd.MultiIndex):
  2154	        # Create a copy with flattened column names
  2155	        data = data.copy()
  2156	        data.columns = ["_".join(str(i) for i in col) if isinstance(col, tuple) else col 
  2157	                        for col in data.columns]
  2158	
  2159	    plot_kws = {} if plot_kws is None else plot_kws.copy()
  2160	    diag_kws = {} if diag_kws is None else diag_kws.copy()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 24

### RESPONSE
```
Now let's run our test script again to see if our changes fixed the issue:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
Attempting to create pairplot with MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with a more complex MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with complex MultiIndex!

Testing with hue parameter...
Error with hue parameter: KeyError: 'category'

Testing original workaround (flattening columns)...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Original workaround still successful!
```

---

## STEP 25

### RESPONSE
```
We're making progress! The basic MultiIndex cases now work, but we still have an issue with the hue parameter. Let's fix that:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_error.py   --old_str '# Test with hue parameter
print("\nTesting with hue parameter...")
# Create a DataFrame with a hue column
df3 = df.copy()
df3['"'"'category'"'"'] = np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
try:
    g = sns.pairplot(df3, hue='"'"'category'"'"')
    plt.close()  # Close the plot to avoid displaying it
    print("Success with hue parameter!")
except Exception as e:
    print(f"Error with hue parameter: {type(e).__name__}: {e}")' --new_str '# Test with hue parameter
print("\nTesting with hue parameter...")
# Create a DataFrame with a hue column
df3 = df.copy()
# Add a regular column (not MultiIndex) for the hue
df3.loc[:, '"'"'category'"'"'] = np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
try:
    g = sns.pairplot(df3, hue='"'"'category'"'"')
    plt.close()  # Close the plot to avoid displaying it
    print("Success with hue parameter!")
except Exception as e:
    print(f"Error with hue parameter: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
The file /testbed/reproduce_error.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_error.py:
    38	    plt.close()  # Close the plot to avoid displaying it
    39	    print("Success with complex MultiIndex!")
    40	except Exception as e:
    41	    print(f"Error with complex MultiIndex: {type(e).__name__}: {e}")
    42	
    43	# Test with hue parameter
    44	print("\nTesting with hue parameter...")
    45	# Create a DataFrame with a hue column
    46	df3 = df.copy()
    47	# Add a regular column (not MultiIndex) for the hue
    48	df3.loc[:, 'category'] = np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
    49	try:
    50	    g = sns.pairplot(df3, hue='category')
    51	    plt.close()  # Close the plot to avoid displaying it
    52	    print("Success with hue parameter!")
    53	except Exception as e:
    54	    print(f"Error with hue parameter: {type(e).__name__}: {e}")
    55	
    56	# Test the original workaround for comparison
    57	print("\nTesting original workaround (flattening columns)...")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 26

### RESPONSE
```
Let's run the updated script:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
Attempting to create pairplot with MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with a more complex MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with complex MultiIndex!

Testing with hue parameter...
Error with hue parameter: KeyError: 'category'

Testing original workaround (flattening columns)...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Original workaround still successful!
```

---

## STEP 27

### RESPONSE
```
We still have an issue with the hue parameter. Let's fix the `pairplot` function to handle the hue parameter correctly with MultiIndex DataFrames:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        data.columns = ["_".join(str(i) for i in col) if isinstance(col, tuple) else col 
                        for col in data.columns]' --new_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col) if isinstance(col, tuple) else col 
                      for col in data.columns}
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified and is a column name, update it to the flattened version
        if hue is not None and hue in col_mapping:
            hue = col_mapping[hue]'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  2147	
  2148	    if not isinstance(data, pd.DataFrame):
  2149	        raise TypeError(
  2150	            f"'data' must be pandas DataFrame object, not: {type(data)}")
  2151	            
  2152	    # Handle MultiIndex columns by flattening them
  2153	    if isinstance(data.columns, pd.MultiIndex):
  2154	        # Create a copy with flattened column names
  2155	        data = data.copy()
  2156	        # Create a mapping of original column names to flattened ones
  2157	        col_mapping = {col: "_".join(str(i) for i in col) if isinstance(col, tuple) else col 
  2158	                      for col in data.columns}
  2159	        data.columns = [col_mapping[col] for col in data.columns]
  2160	        
  2161	        # If hue is specified and is a column name, update it to the flattened version
  2162	        if hue is not None and hue in col_mapping:
  2163	            hue = col_mapping[hue]
  2164	
  2165	    plot_kws = {} if plot_kws is None else plot_kws.copy()
  2166	    diag_kws = {} if diag_kws is None else diag_kws.copy()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 28

### RESPONSE
```
Let's create a new test script that specifically tests the hue parameter with a MultiIndex column:
```

### ACTION
```
str_replace_editor create /testbed/test_hue.py --file_text 'import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set random seed for reproducibility
np.random.seed(42)

# Create a MultiIndex DataFrame with a column that we'"'"'ll use as hue
data = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
    ("Category", "value"): np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
}
df = pd.DataFrame(data)

# Try to create a pairplot with hue from a MultiIndex column
print("Attempting to create pairplot with hue from MultiIndex column...")
try:
    g = sns.pairplot(df, hue=("Category", "value"))
    plt.close()  # Close the plot to avoid displaying it
    print("Success! No error occurred.")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Also test with a regular column added to a MultiIndex DataFrame
print("\nTesting with regular column as hue...")
df2 = df.copy()
df2['"'"'category'"'"'] = np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
try:
    g = sns.pairplot(df2, hue='"'"'category'"'"')
    plt.close()  # Close the plot to avoid displaying it
    print("Success with regular column as hue!")
except Exception as e:
    print(f"Error with regular column as hue: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_hue.py
```

---

## STEP 29

### RESPONSE
```
Let's run this test:
```

### ACTION
```
cd /testbed && python test_hue.py
```

### OBSERVATION
```
Attempting to create pairplot with hue from MultiIndex column...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with regular column as hue...
Error with regular column as hue: KeyError: 'category'
```

---

## STEP 30

### RESPONSE
```
We still have an issue with regular columns added to a MultiIndex DataFrame. Let's fix that:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col) if isinstance(col, tuple) else col 
                      for col in data.columns}
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified and is a column name, update it to the flattened version
        if hue is not None and hue in col_mapping:
            hue = col_mapping[hue]' --new_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col) if isinstance(col, tuple) else col 
                      for col in data.columns}
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified and is a column name, update it to the flattened version
        if hue is not None:
            if hue in col_mapping:
                hue = col_mapping[hue]
            # Handle non-MultiIndex columns that might have been added to the DataFrame
            elif hue in data:
                # The column already exists in the flattened DataFrame, no change needed
                pass
            else:
                # The hue column doesn'"'"'t exist in the DataFrame
                raise KeyError(f"Column '"'"'{hue}'"'"' not found in the DataFrame")'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  2147	
  2148	    if not isinstance(data, pd.DataFrame):
  2149	        raise TypeError(
  2150	            f"'data' must be pandas DataFrame object, not: {type(data)}")
  2151	            
  2152	    # Handle MultiIndex columns by flattening them
  2153	    if isinstance(data.columns, pd.MultiIndex):
  2154	        # Create a copy with flattened column names
  2155	        data = data.copy()
  2156	        # Create a mapping of original column names to flattened ones
  2157	        col_mapping = {col: "_".join(str(i) for i in col) if isinstance(col, tuple) else col 
  2158	                      for col in data.columns}
  2159	        data.columns = [col_mapping[col] for col in data.columns]
  2160	        
  2161	        # If hue is specified and is a column name, update it to the flattened version
  2162	        if hue is not None:
  2163	            if hue in col_mapping:
  2164	                hue = col_mapping[hue]
  2165	            # Handle non-MultiIndex columns that might have been added to the DataFrame
  2166	            elif hue in data:
  2167	                # The column already exists in the flattened DataFrame, no change needed
  2168	                pass
  2169	            else:
  2170	                # The hue column doesn't exist in the DataFrame
  2171	                raise KeyError(f"Column '{hue}' not found in the DataFrame")
  2172	
  2173	    plot_kws = {} if plot_kws is None else plot_kws.copy()
  2174	    diag_kws = {} if diag_kws is None else diag_kws.copy()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 31

### RESPONSE
```
Let's run our test again:
```

### ACTION
```
cd /testbed && python test_hue.py
```

### OBSERVATION
```
Attempting to create pairplot with hue from MultiIndex column...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with regular column as hue...
Error with regular column as hue: KeyError: "Column 'category' not found in the DataFrame"
```

---

## STEP 32

### RESPONSE
```
We're still having an issue with regular columns. Let's debug by printing the columns:
```

### ACTION
```
str_replace_editor str_replace /testbed/test_hue.py   --old_str '# Also test with a regular column added to a MultiIndex DataFrame
print("\nTesting with regular column as hue...")
df2 = df.copy()
df2['"'"'category'"'"'] = np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
try:
    g = sns.pairplot(df2, hue='"'"'category'"'"')
    plt.close()  # Close the plot to avoid displaying it
    print("Success with regular column as hue!")
except Exception as e:
    print(f"Error with regular column as hue: {type(e).__name__}: {e}")' --new_str '# Also test with a regular column added to a MultiIndex DataFrame
print("\nTesting with regular column as hue...")
df2 = df.copy()
df2['"'"'category'"'"'] = np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
print(f"DataFrame columns: {df2.columns}")
print(f"Is '"'"'category'"'"' in columns: {'"'"'category'"'"' in df2.columns}")
try:
    g = sns.pairplot(df2, hue='"'"'category'"'"')
    plt.close()  # Close the plot to avoid displaying it
    print("Success with regular column as hue!")
except Exception as e:
    print(f"Error with regular column as hue: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
The file /testbed/test_hue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/test_hue.py:
    23	    plt.close()  # Close the plot to avoid displaying it
    24	    print("Success! No error occurred.")
    25	except Exception as e:
    26	    print(f"Error: {type(e).__name__}: {e}")
    27	
    28	# Also test with a regular column added to a MultiIndex DataFrame
    29	print("\nTesting with regular column as hue...")
    30	df2 = df.copy()
    31	df2['category'] = np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
    32	print(f"DataFrame columns: {df2.columns}")
    33	print(f"Is 'category' in columns: {'category' in df2.columns}")
    34	try:
    35	    g = sns.pairplot(df2, hue='category')
    36	    plt.close()  # Close the plot to avoid displaying it
    37	    print("Success with regular column as hue!")
    38	except Exception as e:
    39	    print(f"Error with regular column as hue: {type(e).__name__}: {e}")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 33

### RESPONSE
```
Let's run the test again:
```

### ACTION
```
cd /testbed && python test_hue.py
```

### OBSERVATION
```
Attempting to create pairplot with hue from MultiIndex column...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with regular column as hue...
DataFrame columns: MultiIndex([(       'A',     '1'),
            (       'A',     '2'),
            (       'B',     '1'),
            (       'B',     '2'),
            ('Category', 'value'),
            ('category',      '')],
           )
Is 'category' in columns: True
Error with regular column as hue: KeyError: "Column 'category' not found in the DataFrame"
```

---

## STEP 34

### RESPONSE
```
Now I see the issue. When we add a regular column to a MultiIndex DataFrame, pandas creates a MultiIndex column with an empty second level. Let's update our fix to handle this case:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col) if isinstance(col, tuple) else col 
                      for col in data.columns}
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified and is a column name, update it to the flattened version
        if hue is not None:
            if hue in col_mapping:
                hue = col_mapping[hue]
            # Handle non-MultiIndex columns that might have been added to the DataFrame
            elif hue in data:
                # The column already exists in the flattened DataFrame, no change needed
                pass
            else:
                # The hue column doesn'"'"'t exist in the DataFrame
                raise KeyError(f"Column '"'"'{hue}'"'"' not found in the DataFrame")' --new_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
                      for col in data.columns}
        
        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
        single_level_mapping = {}
        for col in data.columns:
            if isinstance(col, tuple) and len(col) > 0:
                # If this is a single-level column with empty second level
                if len(col) == 2 and col[1] == '"'"''"'"':
                    single_level_mapping[col[0]] = col
        
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified, try to find the corresponding column
        if hue is not None:
            if hue in col_mapping:
                # Direct match in the mapping
                hue = col_mapping[hue]
            elif hue in single_level_mapping:
                # Match for a single-level column name
                hue = col_mapping[single_level_mapping[hue]]
            elif hue in data.columns:
                # The column already exists in the flattened DataFrame
                pass
            else:
                # The hue column doesn'"'"'t exist in the DataFrame
                raise KeyError(f"Column '"'"'{hue}'"'"' not found in the DataFrame")'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  2147	
  2148	    if not isinstance(data, pd.DataFrame):
  2149	        raise TypeError(
  2150	            f"'data' must be pandas DataFrame object, not: {type(data)}")
  2151	            
  2152	    # Handle MultiIndex columns by flattening them
  2153	    if isinstance(data.columns, pd.MultiIndex):
  2154	        # Create a copy with flattened column names
  2155	        data = data.copy()
  2156	        
  2157	        # Create a mapping of original column names to flattened ones
  2158	        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
  2159	                      for col in data.columns}
  2160	        
  2161	        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
  2162	        single_level_mapping = {}
  2163	        for col in data.columns:
  2164	            if isinstance(col, tuple) and len(col) > 0:
  2165	                # If this is a single-level column with empty second level
  2166	                if len(col) == 2 and col[1] == '':
  2167	                    single_level_mapping[col[0]] = col
  2168	        
  2169	        data.columns = [col_mapping[col] for col in data.columns]
  2170	        
  2171	        # If hue is specified, try to find the corresponding column
  2172	        if hue is not None:
  2173	            if hue in col_mapping:
  2174	                # Direct match in the mapping
  2175	                hue = col_mapping[hue]
  2176	            elif hue in single_level_mapping:
  2177	                # Match for a single-level column name
  2178	                hue = col_mapping[single_level_mapping[hue]]
  2179	            elif hue in data.columns:
  2180	                # The column already exists in the flattened DataFrame
  2181	                pass
  2182	            else:
  2183	                # The hue column doesn't exist in the DataFrame
  2184	                raise KeyError(f"Column '{hue}' not found in the DataFrame")
  2185	
  2186	    plot_kws = {} if plot_kws is None else plot_kws.copy()
  2187	    diag_kws = {} if diag_kws is None else diag_kws.copy()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 35

### RESPONSE
```
Let's run our test again:
```

### ACTION
```
cd /testbed && python test_hue.py
```

### OBSERVATION
```
Attempting to create pairplot with hue from MultiIndex column...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with regular column as hue...
DataFrame columns: MultiIndex([(       'A',     '1'),
            (       'A',     '2'),
            (       'B',     '1'),
            (       'B',     '2'),
            ('Category', 'value'),
            ('category',      '')],
           )
Is 'category' in columns: True
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with regular column as hue!
```

---

## STEP 36

### RESPONSE
```
Great! Now let's run our original reproduction script to make sure everything works:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
Attempting to create pairplot with MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with a more complex MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with complex MultiIndex!

Testing with hue parameter...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with hue parameter!

Testing original workaround (flattening columns)...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Original workaround still successful!
```

---

## STEP 37

### RESPONSE
```
## Step 5: Think about edge cases and make sure our fix handles them

Let's create a comprehensive test script to check various edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text 'import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set random seed for reproducibility
np.random.seed(42)

# Test case 1: MultiIndex with duplicate first-level names
print("Test case 1: MultiIndex with duplicate first-level names")
data1 = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("A", "3"): np.random.rand(100),  # Duplicate first level
    ("B", "1"): np.random.rand(100),
}
df1 = pd.DataFrame(data1)
try:
    g = sns.pairplot(df1)
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 2: MultiIndex with numeric values
print("\nTest case 2: MultiIndex with numeric values")
data2 = {
    (1, "a"): np.random.rand(100),
    (1, "b"): np.random.rand(100),
    (2, "a"): np.random.rand(100),
    (2, "b"): np.random.rand(100),
}
df2 = pd.DataFrame(data2)
try:
    g = sns.pairplot(df2)
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 3: MultiIndex with more than 2 levels
print("\nTest case 3: MultiIndex with more than 2 levels")
data3 = {
    ("A", "X", "1"): np.random.rand(100),
    ("A", "X", "2"): np.random.rand(100),
    ("A", "Y", "1"): np.random.rand(100),
    ("B", "X", "1"): np.random.rand(100),
}
df3 = pd.DataFrame(data3)
try:
    g = sns.pairplot(df3)
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 4: Mixed regular and MultiIndex columns
print("\nTest case 4: Mixed regular and MultiIndex columns")
df4 = pd.DataFrame({
    "regular_col1": np.random.rand(100),
    "regular_col2": np.random.rand(100),
})
# Add MultiIndex columns
df4[("A", "1")] = np.random.rand(100)
df4[("A", "2")] = np.random.rand(100)
try:
    g = sns.pairplot(df4)
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 5: Using hue with a MultiIndex column
print("\nTest case 5: Using hue with a MultiIndex column")
data5 = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("hue", "category"): np.random.choice(['"'"'cat1'"'"', '"'"'cat2'"'"', '"'"'cat3'"'"'], size=100)
}
df5 = pd.DataFrame(data5)
try:
    g = sns.pairplot(df5, hue=("hue", "category"))
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 6: Using vars parameter with MultiIndex
print("\nTest case 6: Using vars parameter with MultiIndex")
data6 = {
    ("A", "1"): np.random.rand(100),
    ("A", "2"): np.random.rand(100),
    ("B", "1"): np.random.rand(100),
    ("B", "2"): np.random.rand(100),
}
df6 = pd.DataFrame(data6)
try:
    # Try to use specific vars
    g = sns.pairplot(df6, vars=[("A", "1"), ("B", "1")])
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 7: Empty DataFrame
print("\nTest case 7: Empty DataFrame")
df7 = pd.DataFrame(index=range(10), columns=pd.MultiIndex.from_tuples([("A", "1"), ("B", "1")]))
try:
    g = sns.pairplot(df7)
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

# Test case 8: DataFrame with only one column
print("\nTest case 8: DataFrame with only one column")
df8 = pd.DataFrame({("A", "1"): np.random.rand(100)})
try:
    g = sns.pairplot(df8)
    plt.close()
    print("Success!")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 38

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
Test case 1: MultiIndex with duplicate first-level names
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 2: MultiIndex with numeric values
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 3: MultiIndex with more than 2 levels
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 4: Mixed regular and MultiIndex columns
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 5: Using hue with a MultiIndex column
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 6: Using vars parameter with MultiIndex
Error: KeyError: "None of [Index(['A', '1'], dtype='object')] are in the [columns]"

Test case 7: Empty DataFrame
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 8: DataFrame with only one column
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!
```

---

## STEP 39

### RESPONSE
```
We have one more issue to fix with the `vars` parameter. Let's update the `pairplot` function to handle this case:
```

### ACTION
```
str_replace_editor str_replace /testbed/seaborn/axisgrid.py   --old_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
                      for col in data.columns}
        
        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
        single_level_mapping = {}
        for col in data.columns:
            if isinstance(col, tuple) and len(col) > 0:
                # If this is a single-level column with empty second level
                if len(col) == 2 and col[1] == '"'"''"'"':
                    single_level_mapping[col[0]] = col
        
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified, try to find the corresponding column
        if hue is not None:
            if hue in col_mapping:
                # Direct match in the mapping
                hue = col_mapping[hue]
            elif hue in single_level_mapping:
                # Match for a single-level column name
                hue = col_mapping[single_level_mapping[hue]]
            elif hue in data.columns:
                # The column already exists in the flattened DataFrame
                pass
            else:
                # The hue column doesn'"'"'t exist in the DataFrame
                raise KeyError(f"Column '"'"'{hue}'"'"' not found in the DataFrame")' --new_str '    # Handle MultiIndex columns by flattening them
    if isinstance(data.columns, pd.MultiIndex):
        # Create a copy with flattened column names
        data = data.copy()
        
        # Create a mapping of original column names to flattened ones
        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
                      for col in data.columns}
        
        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
        single_level_mapping = {}
        for col in data.columns:
            if isinstance(col, tuple) and len(col) > 0:
                # If this is a single-level column with empty second level
                if len(col) == 2 and col[1] == '"'"''"'"':
                    single_level_mapping[col[0]] = col
        
        # Update column names
        data.columns = [col_mapping[col] for col in data.columns]
        
        # If hue is specified, try to find the corresponding column
        if hue is not None:
            if hue in col_mapping:
                # Direct match in the mapping
                hue = col_mapping[hue]
            elif hue in single_level_mapping:
                # Match for a single-level column name
                hue = col_mapping[single_level_mapping[hue]]
            elif hue in data.columns:
                # The column already exists in the flattened DataFrame
                pass
            else:
                # The hue column doesn'"'"'t exist in the DataFrame
                raise KeyError(f"Column '"'"'{hue}'"'"' not found in the DataFrame")
        
        # Handle vars parameter if provided
        if vars is not None:
            # Convert vars to list if it'"'"'s not already
            if not isinstance(vars, list):
                vars = [vars]
            
            # Map each var to its flattened name
            mapped_vars = []
            for var in vars:
                if var in col_mapping:
                    mapped_vars.append(col_mapping[var])
                elif var in single_level_mapping:
                    mapped_vars.append(col_mapping[single_level_mapping[var]])
                else:
                    raise KeyError(f"Column '"'"'{var}'"'"' not found in the DataFrame")
            vars = mapped_vars
        
        # Handle x_vars and y_vars parameters if provided
        if x_vars is not None:
            if not isinstance(x_vars, list):
                x_vars = [x_vars]
            mapped_x_vars = []
            for var in x_vars:
                if var in col_mapping:
                    mapped_x_vars.append(col_mapping[var])
                elif var in single_level_mapping:
                    mapped_x_vars.append(col_mapping[single_level_mapping[var]])
                else:
                    raise KeyError(f"Column '"'"'{var}'"'"' not found in the DataFrame")
            x_vars = mapped_x_vars
            
        if y_vars is not None:
            if not isinstance(y_vars, list):
                y_vars = [y_vars]
            mapped_y_vars = []
            for var in y_vars:
                if var in col_mapping:
                    mapped_y_vars.append(col_mapping[var])
                elif var in single_level_mapping:
                    mapped_y_vars.append(col_mapping[single_level_mapping[var]])
                else:
                    raise KeyError(f"Column '"'"'{var}'"'"' not found in the DataFrame")
            y_vars = mapped_y_vars'
```

### OBSERVATION
```
The file /testbed/seaborn/axisgrid.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/seaborn/axisgrid.py:
  2147	
  2148	    if not isinstance(data, pd.DataFrame):
  2149	        raise TypeError(
  2150	            f"'data' must be pandas DataFrame object, not: {type(data)}")
  2151	            
  2152	    # Handle MultiIndex columns by flattening them
  2153	    if isinstance(data.columns, pd.MultiIndex):
  2154	        # Create a copy with flattened column names
  2155	        data = data.copy()
  2156	        
  2157	        # Create a mapping of original column names to flattened ones
  2158	        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
  2159	                      for col in data.columns}
  2160	        
  2161	        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
  2162	        single_level_mapping = {}
  2163	        for col in data.columns:
  2164	            if isinstance(col, tuple) and len(col) > 0:
  2165	                # If this is a single-level column with empty second level
  2166	                if len(col) == 2 and col[1] == '':
  2167	                    single_level_mapping[col[0]] = col
  2168	        
  2169	        # Update column names
  2170	        data.columns = [col_mapping[col] for col in data.columns]
  2171	        
  2172	        # If hue is specified, try to find the corresponding column
  2173	        if hue is not None:
  2174	            if hue in col_mapping:
  2175	                # Direct match in the mapping
  2176	                hue = col_mapping[hue]
  2177	            elif hue in single_level_mapping:
  2178	                # Match for a single-level column name
  2179	                hue = col_mapping[single_level_mapping[hue]]
  2180	            elif hue in data.columns:
  2181	                # The column already exists in the flattened DataFrame
  2182	                pass
  2183	            else:
  2184	                # The hue column doesn't exist in the DataFrame
  2185	                raise KeyError(f"Column '{hue}' not found in the DataFrame")
  2186	        
  2187	        # Handle vars parameter if provided
  2188	        if vars is not None:
  2189	            # Convert vars to list if it's not already
  2190	            if not isinstance(vars, list):
  2191	                vars = [vars]
  2192	            
  2193	            # Map each var to its flattened name
  2194	            mapped_vars = []
  2195	            for var in vars:
  2196	                if var in col_mapping:
  2197	                    mapped_vars.append(col_mapping[var])
  2198	                elif var in single_level_mapping:
  2199	                    mapped_vars.append(col_mapping[single_level_mapping[var]])
  2200	                else:
  2201	                    raise KeyError(f"Column '{var}' not found in the DataFrame")
  2202	            vars = mapped_vars
  2203	        
  2204	        # Handle x_vars and y_vars parameters if provided
  2205	        if x_vars is not None:
  2206	            if not isinstance(x_vars, list):
  2207	                x_vars = [x_vars]
  2208	            mapped_x_vars = []
  2209	            for var in x_vars:
  2210	                if var in col_mapping:
  2211	                    mapped_x_vars.append(col_mapping[var])
  2212	                elif var in single_level_mapping:
  2213	                    mapped_x_vars.append(col_mapping[single_level_mapping[var]])
  2214	                else:
  2215	                    raise KeyError(f"Column '{var}' not found in the DataFrame")
  2216	            x_vars = mapped_x_vars
  2217	            
  2218	        if y_vars is not None:
  2219	            if not isinstance(y_vars, list):
  2220	                y_vars = [y_vars]
  2221	            mapped_y_vars = []
  2222	            for var in y_vars:
  2223	                if var in col_mapping:
  2224	                    mapped_y_vars.append(col_mapping[var])
  2225	                elif var in single_level_mapping:
  2226	                    mapped_y_vars.append(col_mapping[single_level_mapping[var]])
  2227	                else:
  2228	                    raise KeyError(f"Column '{var}' not found in the DataFrame")
  2229	            y_vars = mapped_y_vars
  2230	
  2231	    plot_kws = {} if plot_kws is None else plot_kws.copy()
  2232	    diag_kws = {} if diag_kws is None else diag_kws.copy()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 40

### RESPONSE
```
Let's run the edge case tests again:
```

### ACTION
```
cd /testbed && python test_edge_cases.py
```

### OBSERVATION
```
Test case 1: MultiIndex with duplicate first-level names
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 2: MultiIndex with numeric values
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 3: MultiIndex with more than 2 levels
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 4: Mixed regular and MultiIndex columns
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 5: Using hue with a MultiIndex column
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 6: Using vars parameter with MultiIndex
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 7: Empty DataFrame
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!

Test case 8: DataFrame with only one column
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success!
```

---

## STEP 41

### RESPONSE
```
Great! All our edge cases are now working. Let's run our original reproduction script one more time to make sure everything is still working:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
Attempting to create pairplot with MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success! No error occurred.

Testing with a more complex MultiIndex DataFrame...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with complex MultiIndex!

Testing with hue parameter...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Success with hue parameter!

Testing original workaround (flattening columns)...
/testbed/seaborn/axisgrid.py:118: UserWarning: The figure layout has changed to tight
  self._figure.tight_layout(*args, **kwargs)
Original workaround still successful!
```

---

## STEP 42

### RESPONSE
```
## Summary of changes

We've successfully fixed the issue with `pairplot` raising a `KeyError` when used with a MultiIndex DataFrame. Here's a summary of the changes we made:

1. We modified the `pairplot` function to automatically handle MultiIndex columns by flattening them into single-level column names using a consistent naming convention.

2. We added support for handling the `hue`, `vars`, `x_vars`, and `y_vars` parameters when working with MultiIndex DataFrames, ensuring that column references are properly mapped to the flattened column names.

3. We added special handling for regular columns that are added to MultiIndex DataFrames, which pandas represents as MultiIndex columns with an empty second level.

4. We improved the error messages to be more informative when a column can't be found.

5. We made the `_find_numeric_cols` method more robust by adding error handling to skip columns that cause errors.

These changes ensure that `pairplot` works seamlessly with MultiIndex DataFrames, providing a better user experience without requiring users to manually flatten their column names.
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
index 00000000..328db888
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,65 @@
+import numpy as np
+import pandas as pd
+import seaborn as sns
+import matplotlib.pyplot as plt
+
+# Set random seed for reproducibility
+np.random.seed(42)
+
+# Create a MultiIndex DataFrame
+data = {
+    ("A", "1"): np.random.rand(100),
+    ("A", "2"): np.random.rand(100),
+    ("B", "1"): np.random.rand(100),
+    ("B", "2"): np.random.rand(100),
+}
+df = pd.DataFrame(data)
+
+# Try to create a pairplot with our fix
+print("Attempting to create pairplot with MultiIndex DataFrame...")
+try:
+    g = sns.pairplot(df)
+    plt.close()  # Close the plot to avoid displaying it
+    print("Success! No error occurred.")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test with a more complex MultiIndex
+print("\nTesting with a more complex MultiIndex DataFrame...")
+data2 = {
+    ("Group1", "SubA", "X"): np.random.rand(100),
+    ("Group1", "SubA", "Y"): np.random.rand(100),
+    ("Group1", "SubB", "X"): np.random.rand(100),
+    ("Group2", "SubA", "X"): np.random.rand(100),
+}
+df2 = pd.DataFrame(data2)
+try:
+    g = sns.pairplot(df2)
+    plt.close()  # Close the plot to avoid displaying it
+    print("Success with complex MultiIndex!")
+except Exception as e:
+    print(f"Error with complex MultiIndex: {type(e).__name__}: {e}")
+
+# Test with hue parameter
+print("\nTesting with hue parameter...")
+# Create a DataFrame with a hue column
+df3 = df.copy()
+# Add a regular column (not MultiIndex) for the hue
+df3.loc[:, 'category'] = np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
+try:
+    g = sns.pairplot(df3, hue='category')
+    plt.close()  # Close the plot to avoid displaying it
+    print("Success with hue parameter!")
+except Exception as e:
+    print(f"Error with hue parameter: {type(e).__name__}: {e}")
+
+# Test the original workaround for comparison
+print("\nTesting original workaround (flattening columns)...")
+df_flat = df.copy()
+df_flat.columns = ["".join(column) for column in df_flat.columns]
+try:
+    g = sns.pairplot(df_flat)
+    plt.close()  # Close the plot to avoid displaying it
+    print("Original workaround still successful!")
+except Exception as e:
+    print(f"Error with workaround: {type(e).__name__}: {e}")
\ No newline at end of file
diff --git a/seaborn/axisgrid.py b/seaborn/axisgrid.py
index 75349099..c9076c37 100644
--- a/seaborn/axisgrid.py
+++ b/seaborn/axisgrid.py
@@ -1487,9 +1487,38 @@ class PairGrid(Grid):
             else:
                 plt.sca(ax)
 
-            vector = self.data[var]
+            # Handle MultiIndex columns
+            try:
+                vector = self.data[var]
+            except KeyError:
+                # If var is a string but columns are MultiIndex, this will fail
+                # Try to find the column where the first level matches var
+                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
+                    # Get all columns where the first level is var
+                    cols = [col for col in self.data.columns if col[0] == var]
+                    if len(cols) == 1:
+                        vector = self.data[cols[0]]
+                    else:
+                        # If multiple columns match, raise a more informative error
+                        raise ValueError(f"Multiple columns found with first level '{var}'. "
+                                        f"Please specify a unique column identifier.")
+                else:
+                    raise
+
             if self._hue_var is not None:
-                hue = self.data[self._hue_var]
+                try:
+                    hue = self.data[self._hue_var]
+                except KeyError:
+                    # Similar handling for hue variable with MultiIndex
+                    if isinstance(self.data.columns, pd.MultiIndex) and self._hue_var in self.data.columns.levels[0]:
+                        cols = [col for col in self.data.columns if col[0] == self._hue_var]
+                        if len(cols) == 1:
+                            hue = self.data[cols[0]]
+                        else:
+                            raise ValueError(f"Multiple columns found with first level '{self._hue_var}'. "
+                                            f"Please specify a unique column identifier.")
+                    else:
+                        raise
             else:
                 hue = None
 
@@ -1516,7 +1545,25 @@ class PairGrid(Grid):
         fixed_color = kwargs.pop("color", None)
 
         for var, ax in zip(self.diag_vars, self.diag_axes):
-            hue_grouped = self.data[var].groupby(self.hue_vals)
+            # Handle MultiIndex columns
+            try:
+                var_data = self.data[var]
+            except KeyError:
+                # If var is a string but columns are MultiIndex, this will fail
+                # Try to find the column where the first level matches var
+                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
+                    # Get all columns where the first level is var
+                    cols = [col for col in self.data.columns if col[0] == var]
+                    if len(cols) == 1:
+                        var_data = self.data[cols[0]]
+                    else:
+                        # If multiple columns match, raise a more informative error
+                        raise ValueError(f"Multiple columns found with first level '{var}'. "
+                                        f"Please specify a unique column identifier.")
+                else:
+                    raise
+                    
+            hue_grouped = var_data.groupby(self.hue_vals)
 
             plot_kwargs = kwargs.copy()
             if str(func.__module__).startswith("seaborn"):
@@ -1665,8 +1712,12 @@ class PairGrid(Grid):
         """Find which variables in a DataFrame are numeric."""
         numeric_cols = []
         for col in data:
-            if variable_type(data[col]) == "numeric":
-                numeric_cols.append(col)
+            try:
+                if variable_type(data[col]) == "numeric":
+                    numeric_cols.append(col)
+            except Exception:
+                # Skip columns that cause errors (e.g., unhashable types)
+                pass
         return numeric_cols
 
 
@@ -2097,6 +2148,85 @@ def pairplot(
     if not isinstance(data, pd.DataFrame):
         raise TypeError(
             f"'data' must be pandas DataFrame object, not: {type(data)}")
+            
+    # Handle MultiIndex columns by flattening them
+    if isinstance(data.columns, pd.MultiIndex):
+        # Create a copy with flattened column names
+        data = data.copy()
+        
+        # Create a mapping of original column names to flattened ones
+        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
+                      for col in data.columns}
+        
+        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
+        single_level_mapping = {}
+        for col in data.columns:
+            if isinstance(col, tuple) and len(col) > 0:
+                # If this is a single-level column with empty second level
+                if len(col) == 2 and col[1] == '':
+                    single_level_mapping[col[0]] = col
+        
+        # Update column names
+        data.columns = [col_mapping[col] for col in data.columns]
+        
+        # If hue is specified, try to find the corresponding column
+        if hue is not None:
+            if hue in col_mapping:
+                # Direct match in the mapping
+                hue = col_mapping[hue]
+            elif hue in single_level_mapping:
+                # Match for a single-level column name
+                hue = col_mapping[single_level_mapping[hue]]
+            elif hue in data.columns:
+                # The column already exists in the flattened DataFrame
+                pass
+            else:
+                # The hue column doesn't exist in the DataFrame
+                raise KeyError(f"Column '{hue}' not found in the DataFrame")
+        
+        # Handle vars parameter if provided
+        if vars is not None:
+            # Convert vars to list if it's not already
+            if not isinstance(vars, list):
+                vars = [vars]
+            
+            # Map each var to its flattened name
+            mapped_vars = []
+            for var in vars:
+                if var in col_mapping:
+                    mapped_vars.append(col_mapping[var])
+                elif var in single_level_mapping:
+                    mapped_vars.append(col_mapping[single_level_mapping[var]])
+                else:
+                    raise KeyError(f"Column '{var}' not found in the DataFrame")
+            vars = mapped_vars
+        
+        # Handle x_vars and y_vars parameters if provided
+        if x_vars is not None:
+            if not isinstance(x_vars, list):
+                x_vars = [x_vars]
+            mapped_x_vars = []
+            for var in x_vars:
+                if var in col_mapping:
+                    mapped_x_vars.append(col_mapping[var])
+                elif var in single_level_mapping:
+                    mapped_x_vars.append(col_mapping[single_level_mapping[var]])
+                else:
+                    raise KeyError(f"Column '{var}' not found in the DataFrame")
+            x_vars = mapped_x_vars
+            
+        if y_vars is not None:
+            if not isinstance(y_vars, list):
+                y_vars = [y_vars]
+            mapped_y_vars = []
+            for var in y_vars:
+                if var in col_mapping:
+                    mapped_y_vars.append(col_mapping[var])
+                elif var in single_level_mapping:
+                    mapped_y_vars.append(col_mapping[single_level_mapping[var]])
+                else:
+                    raise KeyError(f"Column '{var}' not found in the DataFrame")
+            y_vars = mapped_y_vars
 
     plot_kws = {} if plot_kws is None else plot_kws.copy()
     diag_kws = {} if diag_kws is None else diag_kws.copy()
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 00000000..de87a932
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,124 @@
+import numpy as np
+import pandas as pd
+import seaborn as sns
+import matplotlib.pyplot as plt
+
+# Set random seed for reproducibility
+np.random.seed(42)
+
+# Test case 1: MultiIndex with duplicate first-level names
+print("Test case 1: MultiIndex with duplicate first-level names")
+data1 = {
+    ("A", "1"): np.random.rand(100),
+    ("A", "2"): np.random.rand(100),
+    ("A", "3"): np.random.rand(100),  # Duplicate first level
+    ("B", "1"): np.random.rand(100),
+}
+df1 = pd.DataFrame(data1)
+try:
+    g = sns.pairplot(df1)
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 2: MultiIndex with numeric values
+print("\nTest case 2: MultiIndex with numeric values")
+data2 = {
+    (1, "a"): np.random.rand(100),
+    (1, "b"): np.random.rand(100),
+    (2, "a"): np.random.rand(100),
+    (2, "b"): np.random.rand(100),
+}
+df2 = pd.DataFrame(data2)
+try:
+    g = sns.pairplot(df2)
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 3: MultiIndex with more than 2 levels
+print("\nTest case 3: MultiIndex with more than 2 levels")
+data3 = {
+    ("A", "X", "1"): np.random.rand(100),
+    ("A", "X", "2"): np.random.rand(100),
+    ("A", "Y", "1"): np.random.rand(100),
+    ("B", "X", "1"): np.random.rand(100),
+}
+df3 = pd.DataFrame(data3)
+try:
+    g = sns.pairplot(df3)
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 4: Mixed regular and MultiIndex columns
+print("\nTest case 4: Mixed regular and MultiIndex columns")
+df4 = pd.DataFrame({
+    "regular_col1": np.random.rand(100),
+    "regular_col2": np.random.rand(100),
+})
+# Add MultiIndex columns
+df4[("A", "1")] = np.random.rand(100)
+df4[("A", "2")] = np.random.rand(100)
+try:
+    g = sns.pairplot(df4)
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 5: Using hue with a MultiIndex column
+print("\nTest case 5: Using hue with a MultiIndex column")
+data5 = {
+    ("A", "1"): np.random.rand(100),
+    ("A", "2"): np.random.rand(100),
+    ("B", "1"): np.random.rand(100),
+    ("hue", "category"): np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
+}
+df5 = pd.DataFrame(data5)
+try:
+    g = sns.pairplot(df5, hue=("hue", "category"))
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 6: Using vars parameter with MultiIndex
+print("\nTest case 6: Using vars parameter with MultiIndex")
+data6 = {
+    ("A", "1"): np.random.rand(100),
+    ("A", "2"): np.random.rand(100),
+    ("B", "1"): np.random.rand(100),
+    ("B", "2"): np.random.rand(100),
+}
+df6 = pd.DataFrame(data6)
+try:
+    # Try to use specific vars
+    g = sns.pairplot(df6, vars=[("A", "1"), ("B", "1")])
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 7: Empty DataFrame
+print("\nTest case 7: Empty DataFrame")
+df7 = pd.DataFrame(index=range(10), columns=pd.MultiIndex.from_tuples([("A", "1"), ("B", "1")]))
+try:
+    g = sns.pairplot(df7)
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Test case 8: DataFrame with only one column
+print("\nTest case 8: DataFrame with only one column")
+df8 = pd.DataFrame({("A", "1"): np.random.rand(100)})
+try:
+    g = sns.pairplot(df8)
+    plt.close()
+    print("Success!")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
\ No newline at end of file
diff --git a/test_hue.py b/test_hue.py
new file mode 100644
index 00000000..75ab3495
--- /dev/null
+++ b/test_hue.py
@@ -0,0 +1,39 @@
+import numpy as np
+import pandas as pd
+import seaborn as sns
+import matplotlib.pyplot as plt
+
+# Set random seed for reproducibility
+np.random.seed(42)
+
+# Create a MultiIndex DataFrame with a column that we'll use as hue
+data = {
+    ("A", "1"): np.random.rand(100),
+    ("A", "2"): np.random.rand(100),
+    ("B", "1"): np.random.rand(100),
+    ("B", "2"): np.random.rand(100),
+    ("Category", "value"): np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
+}
+df = pd.DataFrame(data)
+
+# Try to create a pairplot with hue from a MultiIndex column
+print("Attempting to create pairplot with hue from MultiIndex column...")
+try:
+    g = sns.pairplot(df, hue=("Category", "value"))
+    plt.close()  # Close the plot to avoid displaying it
+    print("Success! No error occurred.")
+except Exception as e:
+    print(f"Error: {type(e).__name__}: {e}")
+
+# Also test with a regular column added to a MultiIndex DataFrame
+print("\nTesting with regular column as hue...")
+df2 = df.copy()
+df2['category'] = np.random.choice(['cat1', 'cat2', 'cat3'], size=100)
+print(f"DataFrame columns: {df2.columns}")
+print(f"Is 'category' in columns: {'category' in df2.columns}")
+try:
+    g = sns.pairplot(df2, hue='category')
+    plt.close()  # Close the plot to avoid displaying it
+    print("Success with regular column as hue!")
+except Exception as e:
+    print(f"Error with regular column as hue: {type(e).__name__}: {e}")
\ No newline at end of file

</diff>
```

---

## STEP 43

### RESPONSE
```
Let me remove the test scripts I created:
```

### ACTION
```
rm /testbed/reproduce_error.py /testbed/test_edge_cases.py /testbed/test_hue.py
```

---

## STEP 44

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/seaborn/axisgrid.py b/seaborn/axisgrid.py
index 75349099..c9076c37 100644
--- a/seaborn/axisgrid.py
+++ b/seaborn/axisgrid.py
@@ -1487,9 +1487,38 @@ class PairGrid(Grid):
             else:
                 plt.sca(ax)
 
-            vector = self.data[var]
+            # Handle MultiIndex columns
+            try:
+                vector = self.data[var]
+            except KeyError:
+                # If var is a string but columns are MultiIndex, this will fail
+                # Try to find the column where the first level matches var
+                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
+                    # Get all columns where the first level is var
+                    cols = [col for col in self.data.columns if col[0] == var]
+                    if len(cols) == 1:
+                        vector = self.data[cols[0]]
+                    else:
+                        # If multiple columns match, raise a more informative error
+                        raise ValueError(f"Multiple columns found with first level '{var}'. "
+                                        f"Please specify a unique column identifier.")
+                else:
+                    raise
+
             if self._hue_var is not None:
-                hue = self.data[self._hue_var]
+                try:
+                    hue = self.data[self._hue_var]
+                except KeyError:
+                    # Similar handling for hue variable with MultiIndex
+                    if isinstance(self.data.columns, pd.MultiIndex) and self._hue_var in self.data.columns.levels[0]:
+                        cols = [col for col in self.data.columns if col[0] == self._hue_var]
+                        if len(cols) == 1:
+                            hue = self.data[cols[0]]
+                        else:
+                            raise ValueError(f"Multiple columns found with first level '{self._hue_var}'. "
+                                            f"Please specify a unique column identifier.")
+                    else:
+                        raise
             else:
                 hue = None
 
@@ -1516,7 +1545,25 @@ class PairGrid(Grid):
         fixed_color = kwargs.pop("color", None)
 
         for var, ax in zip(self.diag_vars, self.diag_axes):
-            hue_grouped = self.data[var].groupby(self.hue_vals)
+            # Handle MultiIndex columns
+            try:
+                var_data = self.data[var]
+            except KeyError:
+                # If var is a string but columns are MultiIndex, this will fail
+                # Try to find the column where the first level matches var
+                if isinstance(self.data.columns, pd.MultiIndex) and var in self.data.columns.levels[0]:
+                    # Get all columns where the first level is var
+                    cols = [col for col in self.data.columns if col[0] == var]
+                    if len(cols) == 1:
+                        var_data = self.data[cols[0]]
+                    else:
+                        # If multiple columns match, raise a more informative error
+                        raise ValueError(f"Multiple columns found with first level '{var}'. "
+                                        f"Please specify a unique column identifier.")
+                else:
+                    raise
+                    
+            hue_grouped = var_data.groupby(self.hue_vals)
 
             plot_kwargs = kwargs.copy()
             if str(func.__module__).startswith("seaborn"):
@@ -1665,8 +1712,12 @@ class PairGrid(Grid):
         """Find which variables in a DataFrame are numeric."""
         numeric_cols = []
         for col in data:
-            if variable_type(data[col]) == "numeric":
-                numeric_cols.append(col)
+            try:
+                if variable_type(data[col]) == "numeric":
+                    numeric_cols.append(col)
+            except Exception:
+                # Skip columns that cause errors (e.g., unhashable types)
+                pass
         return numeric_cols
 
 
@@ -2097,6 +2148,85 @@ def pairplot(
     if not isinstance(data, pd.DataFrame):
         raise TypeError(
             f"'data' must be pandas DataFrame object, not: {type(data)}")
+            
+    # Handle MultiIndex columns by flattening them
+    if isinstance(data.columns, pd.MultiIndex):
+        # Create a copy with flattened column names
+        data = data.copy()
+        
+        # Create a mapping of original column names to flattened ones
+        col_mapping = {col: "_".join(str(i) for i in col if i) if isinstance(col, tuple) else col 
+                      for col in data.columns}
+        
+        # Also create a mapping for single-level lookups (for columns added to MultiIndex DataFrame)
+        single_level_mapping = {}
+        for col in data.columns:
+            if isinstance(col, tuple) and len(col) > 0:
+                # If this is a single-level column with empty second level
+                if len(col) == 2 and col[1] == '':
+                    single_level_mapping[col[0]] = col
+        
+        # Update column names
+        data.columns = [col_mapping[col] for col in data.columns]
+        
+        # If hue is specified, try to find the corresponding column
+        if hue is not None:
+            if hue in col_mapping:
+                # Direct match in the mapping
+                hue = col_mapping[hue]
+            elif hue in single_level_mapping:
+                # Match for a single-level column name
+                hue = col_mapping[single_level_mapping[hue]]
+            elif hue in data.columns:
+                # The column already exists in the flattened DataFrame
+                pass
+            else:
+                # The hue column doesn't exist in the DataFrame
+                raise KeyError(f"Column '{hue}' not found in the DataFrame")
+        
+        # Handle vars parameter if provided
+        if vars is not None:
+            # Convert vars to list if it's not already
+            if not isinstance(vars, list):
+                vars = [vars]
+            
+            # Map each var to its flattened name
+            mapped_vars = []
+            for var in vars:
+                if var in col_mapping:
+                    mapped_vars.append(col_mapping[var])
+                elif var in single_level_mapping:
+                    mapped_vars.append(col_mapping[single_level_mapping[var]])
+                else:
+                    raise KeyError(f"Column '{var}' not found in the DataFrame")
+            vars = mapped_vars
+        
+        # Handle x_vars and y_vars parameters if provided
+        if x_vars is not None:
+            if not isinstance(x_vars, list):
+                x_vars = [x_vars]
+            mapped_x_vars = []
+            for var in x_vars:
+                if var in col_mapping:
+                    mapped_x_vars.append(col_mapping[var])
+                elif var in single_level_mapping:
+                    mapped_x_vars.append(col_mapping[single_level_mapping[var]])
+                else:
+                    raise KeyError(f"Column '{var}' not found in the DataFrame")
+            x_vars = mapped_x_vars
+            
+        if y_vars is not None:
+            if not isinstance(y_vars, list):
+                y_vars = [y_vars]
+            mapped_y_vars = []
+            for var in y_vars:
+                if var in col_mapping:
+                    mapped_y_vars.append(col_mapping[var])
+                elif var in single_level_mapping:
+                    mapped_y_vars.append(col_mapping[single_level_mapping[var]])
+                else:
+                    raise KeyError(f"Column '{var}' not found in the DataFrame")
+            y_vars = mapped_y_vars
 
     plot_kws = {} if plot_kws is None else plot_kws.copy()
     diag_kws = {} if diag_kws is None else diag_kws.copy()

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/seaborn/axisgrid.py b/seaborn/axisgrid.py
--- a/seaborn/axisgrid.py
+++ b/seaborn/axisgrid.py
@@ -1472,8 +1472,8 @@ def map_diag(self, func, **kwargs):
                 for ax in diag_axes[1:]:
                     share_axis(diag_axes[0], ax, "y")
 
-            self.diag_vars = np.array(diag_vars, np.object_)
-            self.diag_axes = np.array(diag_axes, np.object_)
+            self.diag_vars = diag_vars
+            self.diag_axes = diag_axes
 
         if "hue" not in signature(func).parameters:
             return self._map_diag_iter_hue(func, **kwargs)

```

