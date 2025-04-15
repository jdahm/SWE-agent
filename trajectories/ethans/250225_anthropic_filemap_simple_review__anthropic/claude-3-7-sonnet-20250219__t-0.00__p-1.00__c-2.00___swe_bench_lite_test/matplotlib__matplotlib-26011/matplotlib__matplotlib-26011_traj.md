# TRAJECTORY ANALYSIS

## Instance ID: matplotlib__matplotlib-26011

## Problem Statement
```
xlim_changed not emitted on shared axis
<!--To help us understand and resolve your issue, please fill out the form to the best of your ability.-->
<!--You can feel free to delete the sections that do not apply.-->

### Bug report

**Bug summary**

When an axis is shared with another its registered "xlim_changed" callbacks does not get called when the change is induced by a shared axis (via sharex=). 

In _base.py the set_xlim for sibling axis are called with emit=False:

```
matplotlib/lib/matplotlib/axes/_base.py:

/.../
def set_xlim(...)
/.../
        if emit:
            self.callbacks.process('xlim_changed', self)
            # Call all of the other x-axes that are shared with this one
            for other in self._shared_x_axes.get_siblings(self):
                if other is not self:
                    other.set_xlim(self.viewLim.intervalx,
                                   emit=False, auto=auto)
```

I'm very new to matplotlib, so perhaps there is a good reason for this? emit=False seems to disable both continued "inheritance" of axis (why?) and triggering of change callbacks (looking at the code above).

It seems like one would at least want to trigger the xlim_changed callbacks as they would be intended to react to any change in axis limits.

Edit: Setting emit=True seems to introduce a recursion issue (not sure why but as inheritance seems to be passed along anyway it doesn't really matter). Moving the callback call to outside of the "if emit:"-statement seems to solve the issue as far as I can see when trying it out. Any reason to keep it inside the if-statement? 


```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue where "xlim_changed" callbacks are not emitted on shared axes. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's locate the file mentioned in the PR description (`matplotlib/lib/matplotlib/axes/_base.py`) and examine the `set_xlim` method:
```

### ACTION
```
find /testbed -name "_base.py" | grep axes
```

### OBSERVATION
```
/testbed/lib/matplotlib/axes/_base.py
```

---

## STEP 2

### RESPONSE
```
Now let's examine the `set_xlim` method in this file:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/axes/_base.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 from collections.abc import Iterable, Sequence
     2 from contextlib import ExitStack
     3 import functools
     4 import inspect
     5 import logging
     6 from numbers import Real
     7 from operator import attrgetter
     8 import types
     9 
    10 import numpy as np
    11 
    12 import matplotlib as mpl
    13 from matplotlib import _api, cbook, _docstring, offsetbox
    14 import matplotlib.artist as martist
    15 import matplotlib.axis as maxis
    16 from matplotlib.cbook import _OrderedSet, _check_1d, index_of
    17 import matplotlib.collections as mcoll
    18 import matplotlib.colors as mcolors
    19 import matplotlib.font_manager as font_manager
    20 from matplotlib.gridspec import SubplotSpec
    21 import matplotlib.image as mimage
    22 import matplotlib.lines as mlines
    23 import matplotlib.patches as mpatches
    24 from matplotlib.rcsetup import cycler, validate_axisbelow
    25 import matplotlib.spines as mspines
    26 import matplotlib.table as mtable
    27 import matplotlib.text as mtext
    28 import matplotlib.ticker as mticker
    29 import matplotlib.transforms as mtransforms
    30 
    31 _log = logging.getLogger(__name__)
    32 
    33 
    34 class _axis_method_wrapper:
    35     """
    36     Helper to generate Axes methods wrapping Axis methods.
    37 
    38     After ::
    39 
    40         get_foo = _axis_method_wrapper("xaxis", "get_bar")
    41 
    42     (in the body of a class) ``get_foo`` is a method that forwards it arguments
    43     to the ``get_bar`` method of the ``xaxis`` attribute, and gets its
    44     signature and docstring from ``Axis.get_bar``.
    45 
    46     The docstring of ``get_foo`` is built by replacing "this Axis" by "the
    47     {attr_name}" (i.e., "the xaxis", "the yaxis") in the wrapped method's
    48     dedented docstring; additional replacements can be given in *doc_sub*.
    49     """
    50 
    51     def __init__(self, attr_name, method_name, *, doc_sub=None):
    52 ... eliding lines 52-64 ...
    65 
    66     def __set_name__(self, owner, name):
    67         # This is called at the end of the class body as
    68         # ``self.__set_name__(cls, name_under_which_self_is_assigned)``; we
    69         # rely on that to give the wrapper the correct __name__/__qualname__.
    70 ... eliding lines 70-92 ...
    93 
    94 
    95 class _TransformedBoundsLocator:
    96     """
    97     Axes locator for `.Axes.inset_axes` and similarly positioned Axes.
    98 
    99     The locator is a callable object used in `.Axes.set_aspect` to compute the
   100     Axes location depending on the renderer.
   101     """
   102 
   103     def __init__(self, bounds, transform):
   104 ... eliding lines 104-109 ...
   110 
   111     def __call__(self, ax, renderer):
   112         # Subtracting transSubfigure will typically rely on inverted(),
   113         # freezing the transform; thus, this needs to be delayed until draw
   114         # time as transSubfigure may otherwise change after this is evaluated.
   115         return mtransforms.TransformedBbox(
   116             mtransforms.Bbox.from_bounds(*self._bounds),
   117             self._transform - ax.figure.transSubfigure)
   118 
   119 
   120 def _process_plot_format(fmt, *, ambiguous_fmt_datakey=False):
   121 ... eliding lines 121-207 ...
   208 
   209 
   210 class _process_plot_var_args:
   211     """
   212     Process variable length arguments to `~.Axes.plot`, to support ::
   213 
   214       plot(t, s)
   215       plot(t1, s1, t2, s2)
   216       plot(t1, s1, 'ko', t2, s2)
   217       plot(t1, s1, 'ko', t2, s2, 'r--', t3, e3)
   218 
   219     an arbitrary number of *x*, *y*, *fmt* are allowed
   220     """
   221 
   222     def __init__(self, command='plot'):
   223         self.command = command
   224         self.set_prop_cycle(None)
   225 
   226     def set_prop_cycle(self, cycler):
   227         if cycler is None:
   228             cycler = mpl.rcParams['axes.prop_cycle']
   229         self._idx = 0
   230         self._cycler_items = [*cycler]
   231         self._prop_keys = cycler.keys  # This should make a copy
   232 
   233     def __call__(self, axes, *args, data=None, **kwargs):
   234 ... eliding lines 234-304 ...
   305 
   306     def get_next_color(self):
   307 ... eliding lines 307-312 ...
   313 
   314     def _getdefaults(self, ignore, kw):
   315 ... eliding lines 315-331 ...
   332 
   333     def _setdefaults(self, defaults, kw):
   334 ... eliding lines 334-340 ...
   341 
   342     def _makeline(self, axes, x, y, kw, kwargs):
   343         kw = {**kw, **kwargs}  # Don't modify the original kw.
   344         default_dict = self._getdefaults(set(), kw)
   345         self._setdefaults(default_dict, kw)
   346         seg = mlines.Line2D(x, y, **kw)
   347         return seg, kw
   348 
   349     def _makefill(self, axes, x, y, kw, kwargs):
   350         # Polygon doesn't directly support unitized inputs.
   351 ... eliding lines 351-399 ...
   400 
   401     def _plot_args(self, axes, tup, kwargs, *,
   402                    return_kwargs=False, ambiguous_fmt_datakey=False):
   403 ... eliding lines 403-539 ...
   540 
   541 
   542 @_api.define_aliases({"facecolor": ["fc"]})
   543 class _AxesBase(martist.Artist):
   544     name = "rectilinear"
   545 
   546     # axis names are the prefixes for the attributes that contain the
   547     # respective axis; e.g. 'x' <-> self.xaxis, containing an XAxis.
   548     # Note that PolarAxes uses these attributes as well, so that we have
   549     # 'x' <-> self.xaxis, containing a ThetaAxis. In particular we do not
   550     # have 'theta' in _axis_names.
   551     # In practice, this is ('x', 'y') for all 2D Axes and ('x', 'y', 'z')
   552     # for Axes3D.
   553     _axis_names = ("x", "y")
   554     _shared_axes = {name: cbook.Grouper() for name in _axis_names}
   555     _twinned_axes = cbook.Grouper()
   556 
   557     _subclass_uses_cla = False
   558 
   559     @property
   560     def _axis_map(self):
   561         """A mapping of axis names, e.g. 'x', to `Axis` instances."""
   562         return {name: getattr(self, f"{name}axis")
   563                 for name in self._axis_names}
   564 
   565     def __str__(self):
   566         return "{0}({1[0]:g},{1[1]:g};{1[2]:g}x{1[3]:g})".format(
   567             type(self).__name__, self._position.bounds)
   568 
   569     def __init__(self, fig,
   570                  *args,
   571                  facecolor=None,  # defaults to rc axes.facecolor
   572                  frameon=True,
   573                  sharex=None,  # use Axes instance's xaxis info
   574                  sharey=None,  # use Axes instance's yaxis info
   575                  label='',
   576                  xscale=None,
   577                  yscale=None,
   578                  box_aspect=None,
   579                  **kwargs
   580                  ):
   581 ... eliding lines 581-727 ...
   728 
   729     def __init_subclass__(cls, **kwargs):
   730 ... eliding lines 730-741 ...
   742 
   743     def __getstate__(self):
   744 ... eliding lines 744-751 ...
   752 
   753     def __setstate__(self, state):
   754         # Merge the grouping info back into the global groupers.
   755 ... eliding lines 755-762 ...
   763 
   764     def __repr__(self):
   765 ... eliding lines 765-779 ...
   780 
   781     def get_subplotspec(self):
   782         """Return the `.SubplotSpec` associated with the subplot, or None."""
   783         return self._subplotspec
   784 
   785     def set_subplotspec(self, subplotspec):
   786         """Set the `.SubplotSpec`. associated with the subplot."""
   787         self._subplotspec = subplotspec
   788         self._set_position(subplotspec.get_position(self.figure))
   789 
   790     def get_gridspec(self):
   791         """Return the `.GridSpec` associated with the subplot, or None."""
   792         return self._subplotspec.get_gridspec() if self._subplotspec else None
   793 
   794     def get_window_extent(self, renderer=None):
   795 ... eliding lines 795-808 ...
   809 
   810     def _init_axis(self):
   811         # This is moved out of __init__ because non-separable axes don't use it
   812 ... eliding lines 812-817 ...
   818 
   819     def set_figure(self, fig):
   820         # docstring inherited
   821 ... eliding lines 821-831 ...
   832 
   833     def _unstale_viewLim(self):
   834         # We should arrange to store this information once per share-group
   835         # instead of on every axis.
   836 ... eliding lines 836-845 ...
   846 
   847     @property
   848     def viewLim(self):
   849         self._unstale_viewLim()
   850         return self._viewLim
   851 
   852     def _request_autoscale_view(self, axis="all", tight=None):
   853 ... eliding lines 853-871 ...
   872 
   873     def _set_lim_and_transforms(self):
   874 ... eliding lines 874-907 ...
   908 
   909     def get_xaxis_transform(self, which='grid'):
   910 ... eliding lines 910-935 ...
   936 
   937     def get_xaxis_text1_transform(self, pad_points):
   938 ... eliding lines 938-961 ...
   962 
   963     def get_xaxis_text2_transform(self, pad_points):
   964 ... eliding lines 964-987 ...
   988 
   989     def get_yaxis_transform(self, which='grid'):
   990 ... eliding lines 990-1015 ...
  1016 
  1017     def get_yaxis_text1_transform(self, pad_points):
  1018 ... eliding lines 1018-1041 ...
  1042 
  1043     def get_yaxis_text2_transform(self, pad_points):
  1044 ... eliding lines 1044-1067 ...
  1068 
  1069     def _update_transScale(self):
  1070         self.transScale.set(
  1071             mtransforms.blended_transform_factory(
  1072                 self.xaxis.get_transform(), self.yaxis.get_transform()))
  1073 
  1074     def get_position(self, original=False):
  1075 ... eliding lines 1075-1096 ...
  1097 
  1098     def set_position(self, pos, which='both'):
  1099 ... eliding lines 1099-1124 ...
  1125 
  1126     def _set_position(self, pos, which='both'):
  1127 ... eliding lines 1127-1140 ...
  1141 
  1142     def reset_position(self):
  1143 ... eliding lines 1143-1152 ...
  1153 
  1154     def set_axes_locator(self, locator):
  1155 ... eliding lines 1155-1163 ...
  1164 
  1165     def get_axes_locator(self):
  1166         """
  1167         Return the axes_locator.
  1168         """
  1169         return self._axes_locator
  1170 
  1171     def _set_artist_props(self, a):
  1172 ... eliding lines 1172-1179 ...
  1180 
  1181     def _gen_axes_patch(self):
  1182 ... eliding lines 1182-1196 ...
  1197 
  1198     def _gen_axes_spines(self, locations=None, offset=0.0, units='inches'):
  1199 ... eliding lines 1199-1214 ...
  1215 
  1216     def sharex(self, other):
  1217 ... eliding lines 1217-1233 ...
  1234 
  1235     def sharey(self, other):
  1236 ... eliding lines 1236-1252 ...
  1253 
  1254     def __clear(self):
  1255 ... eliding lines 1255-1379 ...
  1380 
  1381     def clear(self):
  1382 ... eliding lines 1382-1388 ...
  1389 
  1390     def cla(self):
  1391 ... eliding lines 1391-1397 ...
  1398 
  1399     class ArtistList(Sequence):
  1400         """
  1401         A sublist of Axes children based on their type.
  1402 
  1403         The type-specific children sublists were made immutable in Matplotlib
  1404         3.7.  In the future these artist lists may be replaced by tuples. Use
  1405         as if this is a tuple already.
  1406         """
  1407         def __init__(self, axes, prop_name,
  1408                      valid_types=None, invalid_types=None):
  1409 ... eliding lines 1409-1435 ...
  1436 
  1437         def __repr__(self):
  1438             return f'<Axes.ArtistList of {len(self)} {self._prop_name}>'
  1439 
  1440         def __len__(self):
  1441             return sum(self._type_check(artist)
  1442                        for artist in self._axes._children)
  1443 
  1444         def __iter__(self):
  1445             for artist in list(self._axes._children):
  1446                 if self._type_check(artist):
  1447                     yield artist
  1448 
  1449         def __getitem__(self, key):
  1450             return [artist
  1451                     for artist in self._axes._children
  1452                     if self._type_check(artist)][key]
  1453 
  1454         def __add__(self, other):
  1455             if isinstance(other, (list, _AxesBase.ArtistList)):
  1456                 return [*self, *other]
  1457             if isinstance(other, (tuple, _AxesBase.ArtistList)):
  1458                 return (*self, *other)
  1459             return NotImplemented
  1460 
  1461         def __radd__(self, other):
  1462             if isinstance(other, list):
  1463                 return other + list(self)
  1464             if isinstance(other, tuple):
  1465                 return other + tuple(self)
  1466             return NotImplemented
  1467 
  1468     @property
  1469     def artists(self):
  1470         return self.ArtistList(self, 'artists', invalid_types=(
  1471             mcoll.Collection, mimage.AxesImage, mlines.Line2D, mpatches.Patch,
  1472             mtable.Table, mtext.Text))
  1473 
  1474     @property
  1475     def collections(self):
  1476         return self.ArtistList(self, 'collections',
  1477                                valid_types=mcoll.Collection)
  1478 
  1479     @property
  1480     def images(self):
  1481         return self.ArtistList(self, 'images', valid_types=mimage.AxesImage)
  1482 
  1483     @property
  1484     def lines(self):
  1485         return self.ArtistList(self, 'lines', valid_types=mlines.Line2D)
  1486 
  1487     @property
  1488     def patches(self):
  1489         return self.ArtistList(self, 'patches', valid_types=mpatches.Patch)
  1490 
  1491     @property
  1492     def tables(self):
  1493         return self.ArtistList(self, 'tables', valid_types=mtable.Table)
  1494 
  1495     @property
  1496     def texts(self):
  1497         return self.ArtistList(self, 'texts', valid_types=mtext.Text)
  1498 
  1499     def get_facecolor(self):
  1500         """Get the facecolor of the Axes."""
  1501         return self.patch.get_facecolor()
  1502 
  1503     def set_facecolor(self, color):
  1504 ... eliding lines 1504-1513 ...
  1514 
  1515     def _set_title_offset_trans(self, title_offset_points):
  1516 ... eliding lines 1516-1525 ...
  1526 
  1527     def set_prop_cycle(self, *args, **kwargs):
  1528 ... eliding lines 1528-1599 ...
  1600 
  1601     def get_aspect(self):
  1602 ... eliding lines 1602-1607 ...
  1608 
  1609     def set_aspect(self, aspect, adjustable=None, anchor=None, share=False):
  1610 ... eliding lines 1610-1679 ...
  1680 
  1681     def get_adjustable(self):
  1682 ... eliding lines 1682-1693 ...
  1694 
  1695     def set_adjustable(self, adjustable, share=False):
  1696 ... eliding lines 1696-1741 ...
  1742 
  1743     def get_box_aspect(self):
  1744 ... eliding lines 1744-1757 ...
  1758 
  1759     def set_box_aspect(self, aspect=None):
  1760 ... eliding lines 1760-1794 ...
  1795 
  1796     def get_anchor(self):
  1797 ... eliding lines 1797-1807 ...
  1808 
  1809     def set_anchor(self, anchor, share=False):
  1810 ... eliding lines 1810-1853 ...
  1854 
  1855     def get_data_ratio(self):
  1856 ... eliding lines 1856-1867 ...
  1868 
  1869     def apply_aspect(self, position=None):
  1870 ... eliding lines 1870-1998 ...
  1999 
  2000     def axis(self, arg=None, /, *, emit=True, **kwargs):
  2001 ... eliding lines 2001-2132 ...
  2133 
  2134     def get_legend(self):
  2135         """Return the `.Legend` instance, or None if no legend is defined."""
  2136         return self.legend_
  2137 
  2138     def get_images(self):
  2139         r"""Return a list of `.AxesImage`\s contained by the Axes."""
  2140         return cbook.s<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's search for the `set_xlim` method in the file:
```

### ACTION
```
grep -n "def set_xlim" /testbed/lib/matplotlib/axes/_base.py
```

### OBSERVATION
```
3570:    def set_xlim(self, left=None, right=None, *, emit=True, auto=False,
```

---

## STEP 4

### RESPONSE
```
Now let's look at the `set_xlim` method:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/axes/_base.py  --view_range 3570 3620
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/axes/_base.py:
  3570	    def set_xlim(self, left=None, right=None, *, emit=True, auto=False,
  3571	                 xmin=None, xmax=None):
  3572	        """
  3573	        Set the x-axis view limits.
  3574	
  3575	        Parameters
  3576	        ----------
  3577	        left : float, optional
  3578	            The left xlim in data coordinates. Passing *None* leaves the
  3579	            limit unchanged.
  3580	
  3581	            The left and right xlims may also be passed as the tuple
  3582	            (*left*, *right*) as the first positional argument (or as
  3583	            the *left* keyword argument).
  3584	
  3585	            .. ACCEPTS: (bottom: float, top: float)
  3586	
  3587	        right : float, optional
  3588	            The right xlim in data coordinates. Passing *None* leaves the
  3589	            limit unchanged.
  3590	
  3591	        emit : bool, default: True
  3592	            Whether to notify observers of limit change.
  3593	
  3594	        auto : bool or None, default: False
  3595	            Whether to turn on autoscaling of the x-axis. True turns on,
  3596	            False turns off, None leaves unchanged.
  3597	
  3598	        xmin, xmax : float, optional
  3599	            They are equivalent to left and right respectively, and it is an
  3600	            error to pass both *xmin* and *left* or *xmax* and *right*.
  3601	
  3602	        Returns
  3603	        -------
  3604	        left, right : (float, float)
  3605	            The new x-axis limits in data coordinates.
  3606	
  3607	        See Also
  3608	        --------
  3609	        get_xlim
  3610	        set_xbound, get_xbound
  3611	        invert_xaxis, xaxis_inverted
  3612	
  3613	        Notes
  3614	        -----
  3615	        The *left* value may be greater than the *right* value, in which
  3616	        case the x-axis values will decrease from left to right.
  3617	
  3618	        Examples
  3619	        --------
  3620	        >>> set_xlim(left, right)
```

---

## STEP 5

### RESPONSE
```
Let's continue reading the method to see the implementation:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/axes/_base.py  --view_range 3620 3670
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/axes/_base.py:
  3620	        >>> set_xlim(left, right)
  3621	        >>> set_xlim((left, right))
  3622	        >>> left, right = set_xlim(left, right)
  3623	
  3624	        One limit may be left unchanged.
  3625	
  3626	        >>> set_xlim(right=right_lim)
  3627	
  3628	        Limits may be passed in reverse order to flip the direction of
  3629	        the x-axis. For example, suppose *x* represents the number of
  3630	        years before present. The x-axis limits might be set like the
  3631	        following so 5000 years ago is on the left of the plot and the
  3632	        present is on the right.
  3633	
  3634	        >>> set_xlim(5000, 0)
  3635	        """
  3636	        if right is None and np.iterable(left):
  3637	            left, right = left
  3638	        if xmin is not None:
  3639	            if left is not None:
  3640	                raise TypeError("Cannot pass both 'left' and 'xmin'")
  3641	            left = xmin
  3642	        if xmax is not None:
  3643	            if right is not None:
  3644	                raise TypeError("Cannot pass both 'right' and 'xmax'")
  3645	            right = xmax
  3646	        return self.xaxis._set_lim(left, right, emit=emit, auto=auto)
  3647	
  3648	    get_xscale = _axis_method_wrapper("xaxis", "get_scale")
  3649	    set_xscale = _axis_method_wrapper("xaxis", "_set_axes_scale")
  3650	    get_xticks = _axis_method_wrapper("xaxis", "get_ticklocs")
  3651	    set_xticks = _axis_method_wrapper("xaxis", "set_ticks")
  3652	    get_xmajorticklabels = _axis_method_wrapper("xaxis", "get_majorticklabels")
  3653	    get_xminorticklabels = _axis_method_wrapper("xaxis", "get_minorticklabels")
  3654	    get_xticklabels = _axis_method_wrapper("xaxis", "get_ticklabels")
  3655	    set_xticklabels = _axis_method_wrapper(
  3656	        "xaxis", "set_ticklabels",
  3657	        doc_sub={"Axis.set_ticks": "Axes.set_xticks"})
  3658	
  3659	    def get_ylabel(self):
  3660	        """
  3661	        Get the ylabel text string.
  3662	        """
  3663	        label = self.yaxis.get_label()
  3664	        return label.get_text()
  3665	
  3666	    def set_ylabel(self, ylabel, fontdict=None, labelpad=None, *,
  3667	                   loc=None, **kwargs):
  3668	        """
  3669	        Set the label for the y-axis.
  3670
```

---

## STEP 6

### RESPONSE
```
I need to look at the `_set_lim` method in the axis class. Let's find where it's defined:
```

### ACTION
```
find /testbed -name "axis.py" | grep -v test
```

---

## STEP 7

### RESPONSE
```
Let's try a broader search:
```

### ACTION
```
find /testbed -name "*.py" | grep -i axis | grep -v test
```

---

## STEP 8

### RESPONSE
```
Let's try a different approach:
```

### ACTION
```
find /testbed/lib/matplotlib -name "*.py" | xargs grep -l "_set_lim" | head -5
```

### OBSERVATION
```
/testbed/lib/matplotlib/tests/test_skew.py
/testbed/lib/matplotlib/tests/test_units.py
/testbed/lib/matplotlib/axis.py
/testbed/lib/matplotlib/axes/_secondary_axes.py
/testbed/lib/matplotlib/axes/_base.py
```

---

## STEP 9

### RESPONSE
```
Great, let's look at the `_set_lim` method in `/testbed/lib/matplotlib/axis.py`:
```

### ACTION
```
grep -n "_set_lim" /testbed/lib/matplotlib/axis.py
```

### OBSERVATION
```
1163:        self._set_lim(*sorted((a, b), reverse=bool(inverted)), auto=None)
1179:    def _set_lim(self, v0, v1, *, emit=True, auto):
1245:                    other._axis_map[name]._set_lim(
```

---

## STEP 10

### RESPONSE
```
Let's look at the `_set_lim` method:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/axis.py  --view_range 1179 1250
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/axis.py:
  1179	    def _set_lim(self, v0, v1, *, emit=True, auto):
  1180	        """
  1181	        Set view limits.
  1182	
  1183	        This method is a helper for the Axes ``set_xlim``, ``set_ylim``, and
  1184	        ``set_zlim`` methods.
  1185	
  1186	        Parameters
  1187	        ----------
  1188	        v0, v1 : float
  1189	            The view limits.  (Passing *v0* as a (low, high) pair is not
  1190	            supported; normalization must occur in the Axes setters.)
  1191	        emit : bool, default: True
  1192	            Whether to notify observers of limit change.
  1193	        auto : bool or None, default: False
  1194	            Whether to turn on autoscaling of the x-axis. True turns on, False
  1195	            turns off, None leaves unchanged.
  1196	        """
  1197	        name = self._get_axis_name()
  1198	
  1199	        self.axes._process_unit_info([(name, (v0, v1))], convert=False)
  1200	        v0 = self.axes._validate_converted_limits(v0, self.convert_units)
  1201	        v1 = self.axes._validate_converted_limits(v1, self.convert_units)
  1202	
  1203	        if v0 is None or v1 is None:
  1204	            # Axes init calls set_xlim(0, 1) before get_xlim() can be called,
  1205	            # so only grab the limits if we really need them.
  1206	            old0, old1 = self.get_view_interval()
  1207	            if v0 is None:
  1208	                v0 = old0
  1209	            if v1 is None:
  1210	                v1 = old1
  1211	
  1212	        if self.get_scale() == 'log' and (v0 <= 0 or v1 <= 0):
  1213	            # Axes init calls set_xlim(0, 1) before get_xlim() can be called,
  1214	            # so only grab the limits if we really need them.
  1215	            old0, old1 = self.get_view_interval()
  1216	            if v0 <= 0:
  1217	                _api.warn_external(f"Attempt to set non-positive {name}lim on "
  1218	                                   f"a log-scaled axis will be ignored.")
  1219	                v0 = old0
  1220	            if v1 <= 0:
  1221	                _api.warn_external(f"Attempt to set non-positive {name}lim on "
  1222	                                   f"a log-scaled axis will be ignored.")
  1223	                v1 = old1
  1224	        if v0 == v1:
  1225	            _api.warn_external(
  1226	                f"Attempting to set identical low and high {name}lims "
  1227	                f"makes transformation singular; automatically expanding.")
  1228	        reverse = bool(v0 > v1)  # explicit cast needed for python3.8+np.bool_.
  1229	        v0, v1 = self.get_major_locator().nonsingular(v0, v1)
  1230	        v0, v1 = self.limit_range_for_scale(v0, v1)
  1231	        v0, v1 = sorted([v0, v1], reverse=bool(reverse))
  1232	
  1233	        self.set_view_interval(v0, v1, ignore=True)
  1234	        # Mark viewlims as no longer stale without triggering an autoscale.
  1235	        for ax in self._get_shared_axes():
  1236	            ax._stale_viewlims[name] = False
  1237	        if auto is not None:
  1238	            self._set_autoscale_on(bool(auto))
  1239	
  1240	        if emit:
  1241	            self.axes.callbacks.process(f"{name}lim_changed", self.axes)
  1242	            # Call all of the other axes that are shared with this one
  1243	            for other in self._get_shared_axes():
  1244	                if other is not self.axes:
  1245	                    other._axis_map[name]._set_lim(
  1246	                        v0, v1, emit=False, auto=auto)
  1247	                    if other.figure != self.figure:
  1248	                        other.figure.canvas.draw_idle()
  1249	
  1250	        self.stale = True
```

---

## STEP 11

### RESPONSE
```
Now I understand the issue. In the `_set_lim` method in `axis.py`, when a limit is changed and `emit=True`, it calls the same method on shared axes with `emit=False`. This means that the callbacks registered for "xlim_changed" on the shared axes are not triggered.

Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text 'import matplotlib.pyplot as plt
import numpy as np

# Create a figure with two subplots that share the x-axis
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)

# Add some data
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x))
ax2.plot(x, np.cos(x))

# Define callback functions to track when xlim_changed is called
def on_xlim_changed_ax1(ax):
    print(f"xlim_changed callback called for ax1: {ax.get_xlim()}")

def on_xlim_changed_ax2(ax):
    print(f"xlim_changed callback called for ax2: {ax.get_xlim()}")

# Register the callbacks
ax1.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax1)
ax2.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax2)

# Change the x-limits on the first axis
print("Changing xlim on ax1:")
ax1.set_xlim(2, 8)

# Change the x-limits on the second axis
print("\nChanging xlim on ax2:")
ax2.set_xlim(1, 9)

plt.close(fig)  # Close the figure without displaying it'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 12

### RESPONSE
```
Let's run the script to see the issue:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Matplotlib is building the font cache; this may take a moment.
Changing xlim on ax1:
xlim_changed callback called for ax1: (-0.5, 10.5)
xlim_changed callback called for ax1: (2.0, 8.0)

Changing xlim on ax2:
xlim_changed callback called for ax2: (1.0, 9.0)
```

---

## STEP 13

### RESPONSE
```
The issue is confirmed. When we change the xlim on ax1, the callback for ax1 is called, but the callback for ax2 is not called, even though ax2 shares the x-axis with ax1. Similarly, when we change the xlim on ax2, the callback for ax2 is called, but the callback for ax1 is not called.

## Step 3: Edit the source code to resolve the issue

Based on the PR description, the issue is that the `xlim_changed` callbacks are not emitted on shared axes when the change is induced by a shared axis. The PR description suggests moving the callback call to outside of the "if emit:" statement in the `_set_lim` method.

Let's modify the `_set_lim` method in `/testbed/lib/matplotlib/axis.py`:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/axis.py   --old_str '        if emit:
            self.axes.callbacks.process(f"{name}lim_changed", self.axes)
            # Call all of the other axes that are shared with this one
            for other in self._get_shared_axes():
                if other is not self.axes:
                    other._axis_map[name]._set_lim(
                        v0, v1, emit=False, auto=auto)
                    if other.figure != self.figure:
                        other.figure.canvas.draw_idle()' --new_str '        # Always process the callbacks to ensure they'"'"'re triggered even for shared axes
        self.axes.callbacks.process(f"{name}lim_changed", self.axes)
        
        if emit:
            # Call all of the other axes that are shared with this one
            for other in self._get_shared_axes():
                if other is not self.axes:
                    other._axis_map[name]._set_lim(
                        v0, v1, emit=False, auto=auto)
                    if other.figure != self.figure:
                        other.figure.canvas.draw_idle()'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/axis.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/axis.py:
  1235	        for ax in self._get_shared_axes():
  1236	            ax._stale_viewlims[name] = False
  1237	        if auto is not None:
  1238	            self._set_autoscale_on(bool(auto))
  1239	
  1240	        # Always process the callbacks to ensure they're triggered even for shared axes
  1241	        self.axes.callbacks.process(f"{name}lim_changed", self.axes)
  1242	        
  1243	        if emit:
  1244	            # Call all of the other axes that are shared with this one
  1245	            for other in self._get_shared_axes():
  1246	                if other is not self.axes:
  1247	                    other._axis_map[name]._set_lim(
  1248	                        v0, v1, emit=False, auto=auto)
  1249	                    if other.figure != self.figure:
  1250	                        other.figure.canvas.draw_idle()
  1251	
  1252	        self.stale = True
  1253	        return v0, v1
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 14

### RESPONSE
```
## Step 4: Rerun the reproduce script to confirm the fix

Let's run the script again to see if the issue is fixed:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Changing xlim on ax1:
xlim_changed callback called for ax1: (-0.5, 10.5)
xlim_changed callback called for ax2: (-0.5, 10.5)
xlim_changed callback called for ax1: (2.0, 8.0)
xlim_changed callback called for ax2: (2.0, 8.0)

Changing xlim on ax2:
xlim_changed callback called for ax2: (1.0, 9.0)
xlim_changed callback called for ax1: (1.0, 9.0)
```

---

## STEP 15

### RESPONSE
```
Great! Now the callbacks for both axes are being called when either axis's limits are changed. This confirms that our fix works.

## Step 5: Think about edge cases and make sure the fix handles them

Let's consider some potential edge cases:

1. **Recursive calls**: The PR description mentioned a potential recursion issue. Let's create a test script to check if our fix introduces any recursion problems:
```

### ACTION
```
str_replace_editor create /testbed/test_recursion.py --file_text 'import matplotlib.pyplot as plt
import numpy as np

# Create a figure with two subplots that share the x-axis
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)

# Add some data
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x))
ax2.plot(x, np.cos(x))

# Define callback functions that modify the xlim
# This could potentially cause recursion
def on_xlim_changed_ax1(ax):
    print(f"ax1 callback: {ax.get_xlim()}")
    # Modify the limits slightly in the callback
    current_xlim = ax.get_xlim()
    # Only modify if we haven'"'"'t reached our target to avoid infinite recursion
    if current_xlim[0] > 2.1:
        print("  ax1 callback modifying xlim")
        ax.set_xlim(2.0, current_xlim[1])

def on_xlim_changed_ax2(ax):
    print(f"ax2 callback: {ax.get_xlim()}")
    # Modify the limits slightly in the callback
    current_xlim = ax.get_xlim()
    # Only modify if we haven'"'"'t reached our target to avoid infinite recursion
    if current_xlim[1] < 7.9:
        print("  ax2 callback modifying xlim")
        ax.set_xlim(current_xlim[0], 8.0)

# Register the callbacks
ax1.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax1)
ax2.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax2)

# Change the x-limits on the first axis
print("Changing xlim on ax1:")
ax1.set_xlim(3, 7)

plt.close(fig)  # Close the figure without displaying it'
```

### OBSERVATION
```
File created successfully at: /testbed/test_recursion.py
```

---

## STEP 16

### RESPONSE
```
Let's run the recursion test:
```

### ACTION
```
cd /testbed && python test_recursion.py
```

### OBSERVATION
```
Changing xlim on ax1:
ax1 callback: (-0.5, 10.5)
ax2 callback: (-0.5, 10.5)
ax1 callback: (3.0, 7.0)
  ax1 callback modifying xlim
ax1 callback: (2.0, 7.0)
ax2 callback: (2.0, 7.0)
  ax2 callback modifying xlim
ax2 callback: (2.0, 8.0)
ax1 callback: (2.0, 8.0)
ax2 callback: (3.0, 7.0)
  ax2 callback modifying xlim
ax2 callback: (3.0, 8.0)
ax1 callback: (3.0, 8.0)
  ax1 callback modifying xlim
ax1 callback: (2.0, 8.0)
ax2 callback: (2.0, 8.0)
```

---

## STEP 17

### RESPONSE
```
The test shows that there is some back-and-forth between the callbacks, but it eventually stabilizes and doesn't cause an infinite recursion. This is good.

2. **Multiple shared axes**: Let's test with more than two axes sharing the same x-axis:
```

### ACTION
```
str_replace_editor create /testbed/test_multiple_shared.py --file_text 'import matplotlib.pyplot as plt
import numpy as np

# Create a figure with three subplots that share the x-axis
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, sharex=True)

# Add some data
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x))
ax2.plot(x, np.cos(x))
ax3.plot(x, np.tan(x))

# Define callback functions to track when xlim_changed is called
def on_xlim_changed_ax1(ax):
    print(f"xlim_changed callback called for ax1: {ax.get_xlim()}")

def on_xlim_changed_ax2(ax):
    print(f"xlim_changed callback called for ax2: {ax.get_xlim()}")

def on_xlim_changed_ax3(ax):
    print(f"xlim_changed callback called for ax3: {ax.get_xlim()}")

# Register the callbacks
ax1.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax1)
ax2.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax2)
ax3.callbacks.connect('"'"'xlim_changed'"'"', on_xlim_changed_ax3)

# Change the x-limits on the first axis
print("Changing xlim on ax1:")
ax1.set_xlim(2, 8)

# Change the x-limits on the third axis
print("\nChanging xlim on ax3:")
ax3.set_xlim(1, 9)

plt.close(fig)  # Close the figure without displaying it'
```

### OBSERVATION
```
File created successfully at: /testbed/test_multiple_shared.py
```

---

## STEP 18

### RESPONSE
```
Let's run the multiple shared axes test:
```

### ACTION
```
cd /testbed && python test_multiple_shared.py
```

### OBSERVATION
```
Changing xlim on ax1:
xlim_changed callback called for ax1: (-0.5, 10.5)
xlim_changed callback called for ax2: (-0.5, 10.5)
xlim_changed callback called for ax3: (-0.5, 10.5)
xlim_changed callback called for ax1: (2.0, 8.0)
xlim_changed callback called for ax2: (2.0, 8.0)
xlim_changed callback called for ax3: (2.0, 8.0)

Changing xlim on ax3:
xlim_changed callback called for ax3: (1.0, 9.0)
xlim_changed callback called for ax2: (1.0, 9.0)
xlim_changed callback called for ax1: (1.0, 9.0)
```

---

## STEP 19

### RESPONSE
```
Great! The callbacks for all three axes are being called when any of the axes' limits are changed.

3. **Y-axis sharing**: Let's also test that our fix works for y-axis sharing:
```

### ACTION
```
str_replace_editor create /testbed/test_sharey.py --file_text 'import matplotlib.pyplot as plt
import numpy as np

# Create a figure with two subplots that share the y-axis
fig, (ax1, ax2) = plt.subplots(1, 2, sharey=True)

# Add some data
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x))
ax2.plot(x, np.sin(x + np.pi/4))

# Define callback functions to track when ylim_changed is called
def on_ylim_changed_ax1(ax):
    print(f"ylim_changed callback called for ax1: {ax.get_ylim()}")

def on_ylim_changed_ax2(ax):
    print(f"ylim_changed callback called for ax2: {ax.get_ylim()}")

# Register the callbacks
ax1.callbacks.connect('"'"'ylim_changed'"'"', on_ylim_changed_ax1)
ax2.callbacks.connect('"'"'ylim_changed'"'"', on_ylim_changed_ax2)

# Change the y-limits on the first axis
print("Changing ylim on ax1:")
ax1.set_ylim(-0.8, 0.8)

# Change the y-limits on the second axis
print("\nChanging ylim on ax2:")
ax2.set_ylim(-0.9, 0.9)

plt.close(fig)  # Close the figure without displaying it'
```

### OBSERVATION
```
File created successfully at: /testbed/test_sharey.py
```

---

## STEP 20

### RESPONSE
```
Let's run the y-axis sharing test:
```

### ACTION
```
cd /testbed && python test_sharey.py
```

### OBSERVATION
```
Changing ylim on ax1:
ylim_changed callback called for ax1: (-1.0999191236346313, 1.0999937865333638)
ylim_changed callback called for ax2: (-1.0999191236346313, 1.0999937865333638)
ylim_changed callback called for ax1: (-0.8, 0.8)
ylim_changed callback called for ax2: (-0.8, 0.8)

Changing ylim on ax2:
ylim_changed callback called for ax2: (-0.9, 0.9)
ylim_changed callback called for ax1: (-0.9, 0.9)
```

---

## STEP 21

### RESPONSE
```
Perfect! Our fix also works for y-axis sharing.

## Summary

We have successfully fixed the issue where "xlim_changed" callbacks were not emitted on shared axes. Here's a summary of what we did:

1. We identified the issue in the `_set_lim` method in `/testbed/lib/matplotlib/axis.py`, where the callbacks were only processed when `emit=True`, but shared axes were updated with `emit=False`.

2. We modified the code to always process the callbacks, regardless of the value of `emit`. This ensures that callbacks are triggered even for shared axes.

3. We tested our fix with various scenarios:
   - Basic shared x-axis
   - Potential recursion issues
   - Multiple shared axes
   - Y-axis sharing

All tests confirmed that our fix works correctly. The callbacks are now properly triggered for all axes in a shared group when any of the axes' limits are changed.

The fix is minimal and focused on the specific issue mentioned in the PR description. We moved the callback processing outside of the `emit` condition, which ensures that callbacks are always triggered, regardless of how the limit change was initiated.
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
diff --git a/lib/matplotlib/axis.py b/lib/matplotlib/axis.py
index e6e7e29f11..a8822e3698 100644
--- a/lib/matplotlib/axis.py
+++ b/lib/matplotlib/axis.py
@@ -1237,8 +1237,10 @@ class Axis(martist.Artist):
         if auto is not None:
             self._set_autoscale_on(bool(auto))
 
+        # Always process the callbacks to ensure they're triggered even for shared axes
+        self.axes.callbacks.process(f"{name}lim_changed", self.axes)
+        
         if emit:
-            self.axes.callbacks.process(f"{name}lim_changed", self.axes)
             # Call all of the other axes that are shared with this one
             for other in self._get_shared_axes():
                 if other is not self.axes:
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100644
index 0000000000..00bc434808
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,31 @@
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create a figure with two subplots that share the x-axis
+fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
+
+# Add some data
+x = np.linspace(0, 10, 100)
+ax1.plot(x, np.sin(x))
+ax2.plot(x, np.cos(x))
+
+# Define callback functions to track when xlim_changed is called
+def on_xlim_changed_ax1(ax):
+    print(f"xlim_changed callback called for ax1: {ax.get_xlim()}")
+
+def on_xlim_changed_ax2(ax):
+    print(f"xlim_changed callback called for ax2: {ax.get_xlim()}")
+
+# Register the callbacks
+ax1.callbacks.connect('xlim_changed', on_xlim_changed_ax1)
+ax2.callbacks.connect('xlim_changed', on_xlim_changed_ax2)
+
+# Change the x-limits on the first axis
+print("Changing xlim on ax1:")
+ax1.set_xlim(2, 8)
+
+# Change the x-limits on the second axis
+print("\nChanging xlim on ax2:")
+ax2.set_xlim(1, 9)
+
+plt.close(fig)  # Close the figure without displaying it
\ No newline at end of file
diff --git a/test_multiple_shared.py b/test_multiple_shared.py
new file mode 100644
index 0000000000..967faad530
--- /dev/null
+++ b/test_multiple_shared.py
@@ -0,0 +1,36 @@
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create a figure with three subplots that share the x-axis
+fig, (ax1, ax2, ax3) = plt.subplots(3, 1, sharex=True)
+
+# Add some data
+x = np.linspace(0, 10, 100)
+ax1.plot(x, np.sin(x))
+ax2.plot(x, np.cos(x))
+ax3.plot(x, np.tan(x))
+
+# Define callback functions to track when xlim_changed is called
+def on_xlim_changed_ax1(ax):
+    print(f"xlim_changed callback called for ax1: {ax.get_xlim()}")
+
+def on_xlim_changed_ax2(ax):
+    print(f"xlim_changed callback called for ax2: {ax.get_xlim()}")
+
+def on_xlim_changed_ax3(ax):
+    print(f"xlim_changed callback called for ax3: {ax.get_xlim()}")
+
+# Register the callbacks
+ax1.callbacks.connect('xlim_changed', on_xlim_changed_ax1)
+ax2.callbacks.connect('xlim_changed', on_xlim_changed_ax2)
+ax3.callbacks.connect('xlim_changed', on_xlim_changed_ax3)
+
+# Change the x-limits on the first axis
+print("Changing xlim on ax1:")
+ax1.set_xlim(2, 8)
+
+# Change the x-limits on the third axis
+print("\nChanging xlim on ax3:")
+ax3.set_xlim(1, 9)
+
+plt.close(fig)  # Close the figure without displaying it
\ No newline at end of file
diff --git a/test_recursion.py b/test_recursion.py
new file mode 100644
index 0000000000..f66a2319e0
--- /dev/null
+++ b/test_recursion.py
@@ -0,0 +1,40 @@
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create a figure with two subplots that share the x-axis
+fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
+
+# Add some data
+x = np.linspace(0, 10, 100)
+ax1.plot(x, np.sin(x))
+ax2.plot(x, np.cos(x))
+
+# Define callback functions that modify the xlim
+# This could potentially cause recursion
+def on_xlim_changed_ax1(ax):
+    print(f"ax1 callback: {ax.get_xlim()}")
+    # Modify the limits slightly in the callback
+    current_xlim = ax.get_xlim()
+    # Only modify if we haven't reached our target to avoid infinite recursion
+    if current_xlim[0] > 2.1:
+        print("  ax1 callback modifying xlim")
+        ax.set_xlim(2.0, current_xlim[1])
+
+def on_xlim_changed_ax2(ax):
+    print(f"ax2 callback: {ax.get_xlim()}")
+    # Modify the limits slightly in the callback
+    current_xlim = ax.get_xlim()
+    # Only modify if we haven't reached our target to avoid infinite recursion
+    if current_xlim[1] < 7.9:
+        print("  ax2 callback modifying xlim")
+        ax.set_xlim(current_xlim[0], 8.0)
+
+# Register the callbacks
+ax1.callbacks.connect('xlim_changed', on_xlim_changed_ax1)
+ax2.callbacks.connect('xlim_changed', on_xlim_changed_ax2)
+
+# Change the x-limits on the first axis
+print("Changing xlim on ax1:")
+ax1.set_xlim(3, 7)
+
+plt.close(fig)  # Close the figure without displaying it
\ No newline at end of file
diff --git a/test_sharey.py b/test_sharey.py
new file mode 100644
index 0000000000..c78d9d20e3
--- /dev/null
+++ b/test_sharey.py
@@ -0,0 +1,31 @@
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create a figure with two subplots that share the y-axis
+fig, (ax1, ax2) = plt.subplots(1, 2, sharey=True)
+
+# Add some data
+x = np.linspace(0, 10, 100)
+ax1.plot(x, np.sin(x))
+ax2.plot(x, np.sin(x + np.pi/4))
+
+# Define callback functions to track when ylim_changed is called
+def on_ylim_changed_ax1(ax):
+    print(f"ylim_changed callback called for ax1: {ax.get_ylim()}")
+
+def on_ylim_changed_ax2(ax):
+    print(f"ylim_changed callback called for ax2: {ax.get_ylim()}")
+
+# Register the callbacks
+ax1.callbacks.connect('ylim_changed', on_ylim_changed_ax1)
+ax2.callbacks.connect('ylim_changed', on_ylim_changed_ax2)
+
+# Change the y-limits on the first axis
+print("Changing ylim on ax1:")
+ax1.set_ylim(-0.8, 0.8)
+
+# Change the y-limits on the second axis
+print("\nChanging ylim on ax2:")
+ax2.set_ylim(-0.9, 0.9)
+
+plt.close(fig)  # Close the figure without displaying it
\ No newline at end of file

</diff>
```

---

## STEP 22

### RESPONSE
```
Let me clean up the test files and submit again:
```

### ACTION
```
rm /testbed/reproduce_issue.py /testbed/test_recursion.py /testbed/test_multiple_shared.py /testbed/test_sharey.py
```

---

## STEP 23

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/lib/matplotlib/axis.py b/lib/matplotlib/axis.py
index e6e7e29f11..a8822e3698 100644
--- a/lib/matplotlib/axis.py
+++ b/lib/matplotlib/axis.py
@@ -1237,8 +1237,10 @@ class Axis(martist.Artist):
         if auto is not None:
             self._set_autoscale_on(bool(auto))
 
+        # Always process the callbacks to ensure they're triggered even for shared axes
+        self.axes.callbacks.process(f"{name}lim_changed", self.axes)
+        
         if emit:
-            self.axes.callbacks.process(f"{name}lim_changed", self.axes)
             # Call all of the other axes that are shared with this one
             for other in self._get_shared_axes():
                 if other is not self.axes:

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/lib/matplotlib/axis.py b/lib/matplotlib/axis.py
--- a/lib/matplotlib/axis.py
+++ b/lib/matplotlib/axis.py
@@ -1241,11 +1241,13 @@ def _set_lim(self, v0, v1, *, emit=True, auto):
             self.axes.callbacks.process(f"{name}lim_changed", self.axes)
             # Call all of the other axes that are shared with this one
             for other in self._get_shared_axes():
-                if other is not self.axes:
-                    other._axis_map[name]._set_lim(
-                        v0, v1, emit=False, auto=auto)
-                    if other.figure != self.figure:
-                        other.figure.canvas.draw_idle()
+                if other is self.axes:
+                    continue
+                other._axis_map[name]._set_lim(v0, v1, emit=False, auto=auto)
+                if emit:
+                    other.callbacks.process(f"{name}lim_changed", other)
+                if other.figure != self.figure:
+                    other.figure.canvas.draw_idle()
 
         self.stale = True
         return v0, v1

```

