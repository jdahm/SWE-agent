# TRAJECTORY ANALYSIS

## Instance ID: matplotlib__matplotlib-23913

## Problem Statement
```
legend draggable as keyword
<!--To help us understand and resolve your issue, please fill out the form to the best of your ability.-->
<!--You can feel free to delete the sections that do not apply.-->

### Feature request

**There is not keyword to make legend draggable at creation**

<!--A short 1-2 sentences that succinctly describes the bug-->

Is there a code reason why one can not add a "draggable=True" keyword to the __init__ function for Legend?  This would be more handy than having to call it after legend creation.  And, naively, it would seem simple to do.  But maybe there is a reason why it would not work?

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to add a `draggable` keyword parameter to the `Legend` class's `__init__` function. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the Legend class and understand how it's currently implemented.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -i legend
```

### OBSERVATION
```
/testbed/examples/userdemo/simple_legend02.py
/testbed/examples/userdemo/simple_legend01.py
/testbed/examples/event_handling/legend_picking.py
/testbed/examples/text_labels_and_annotations/legend.py
/testbed/examples/text_labels_and_annotations/custom_legends.py
/testbed/examples/text_labels_and_annotations/figlegend_demo.py
/testbed/examples/text_labels_and_annotations/legend_demo.py
/testbed/examples/lines_bars_and_markers/scatter_with_legend.py
/testbed/examples/pie_and_polar_charts/polar_legend.py
/testbed/lib/matplotlib/tests/test_legend.py
/testbed/lib/matplotlib/legend.py
/testbed/lib/matplotlib/legend_handler.py
/testbed/tutorials/intermediate/legend_guide.py
```

---

## STEP 2

### RESPONSE
```
Great! I found the main legend module at `/testbed/lib/matplotlib/legend.py`. Let's examine this file to understand how the Legend class is implemented and how the draggable functionality currently works.
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 The legend module defines the Legend class, which is responsible for
     3 drawing legends associated with axes and/or figures.
     4 
     5 .. important::
     6 
     7     It is unlikely that you would ever create a Legend instance manually.
     8     Most users would normally create a legend via the `~.Axes.legend`
     9     function. For more details on legends there is also a :doc:`legend guide
    10     </tutorials/intermediate/legend_guide>`.
    11 
    12 The `Legend` class is a container of legend handles and legend texts.
    13 
    14 The legend handler map specifies how to create legend handles from artists
    15 (lines, patches, etc.) in the axes or figures. Default legend handlers are
    16 defined in the :mod:`~matplotlib.legend_handler` module. While not all artist
    17 types are covered by the default legend handlers, custom legend handlers can be
    18 defined to support arbitrary objects.
    19 
    20 See the :doc:`legend guide </tutorials/intermediate/legend_guide>` for more
    21 information.
    22 """
    23 
    24 import itertools
    25 import logging
    26 import time
    27 
    28 import numpy as np
    29 
    30 import matplotlib as mpl
    31 from matplotlib import _api, _docstring, colors, offsetbox
    32 from matplotlib.artist import Artist, allow_rasterization
    33 from matplotlib.cbook import silent_list
    34 from matplotlib.font_manager import FontProperties
    35 from matplotlib.lines import Line2D
    36 from matplotlib.patches import (Patch, Rectangle, Shadow, FancyBboxPatch,
    37                                 StepPatch)
    38 from matplotlib.collections import (
    39     Collection, CircleCollection, LineCollection, PathCollection,
    40     PolyCollection, RegularPolyCollection)
    41 from matplotlib.text import Text
    42 from matplotlib.transforms import Bbox, BboxBase, TransformedBbox
    43 from matplotlib.transforms import BboxTransformTo, BboxTransformFrom
    44 from matplotlib.offsetbox import (
    45     AnchoredOffsetbox, DraggableOffsetBox,
    46     HPacker, VPacker,
    47     DrawingArea, TextArea,
    48 )
    49 from matplotlib.container import ErrorbarContainer, BarContainer, StemContainer
    50 from . import legend_handler
    51 
    52 
    53 class DraggableLegend(DraggableOffsetBox):
    54     def __init__(self, legend, use_blit=False, update="loc"):
    55 ... eliding lines 55-74 ...
    75 
    76     def finalize_offset(self):
    77         if self._update == "loc":
    78             self._update_loc(self.get_loc_in_canvas())
    79         elif self._update == "bbox":
    80             self._bbox_to_anchor(self.get_loc_in_canvas())
    81 
    82     def _update_loc(self, loc_in_canvas):
    83 ... eliding lines 83-90 ...
    91 
    92     def _update_bbox_to_anchor(self, loc_in_canvas):
    93         loc_in_bbox = self.legend.axes.transAxes.transform(loc_in_canvas)
    94         self.legend.set_bbox_to_anchor(loc_in_bbox)
    95 
    96 
    97 _docstring.interpd.update(_legend_kw_doc="""
    98 loc : str or pair of floats, default: :rc:`legend.loc` ('best' for axes, \
    99 'upper right' for figures)
   100     The location of the legend.
   101 
   102     The strings
   103     ``'upper left', 'upper right', 'lower left', 'lower right'``
   104     place the legend at the corresponding corner of the axes/figure.
   105 
   106     The strings
   107     ``'upper center', 'lower center', 'center left', 'center right'``
   108     place the legend at the center of the corresponding edge of the
   109     axes/figure.
   110 
   111     The string ``'center'`` places the legend at the center of the axes/figure.
   112 
   113     The string ``'best'`` places the legend at the location, among the nine
   114     locations defined so far, with the minimum overlap with other drawn
   115     artists.  This option can be quite slow for plots with large amounts of
   116     data; your plotting speed may benefit from providing a specific location.
   117 
   118     The location can also be a 2-tuple giving the coordinates of the lower-left
   119     corner of the legend in axes coordinates (in which case *bbox_to_anchor*
   120     will be ignored).
   121 
   122     For back-compatibility, ``'center right'`` (but no other location) can also
   123     be spelled ``'right'``, and each "string" locations can also be given as a
   124     numeric value:
   125 
   126         ===============   =============
   127         Location String   Location Code
   128         ===============   =============
   129         'best'            0
   130         'upper right'     1
   131         'upper left'      2
   132         'lower left'      3
   133         'lower right'     4
   134         'right'           5
   135         'center left'     6
   136         'center right'    7
   137         'lower center'    8
   138         'upper center'    9
   139         'center'          10
   140         ===============   =============
   141 
   142 bbox_to_anchor : `.BboxBase`, 2-tuple, or 4-tuple of floats
   143     Box that is used to position the legend in conjunction with *loc*.
   144     Defaults to `axes.bbox` (if called as a method to `.Axes.legend`) or
   145     `figure.bbox` (if `.Figure.legend`).  This argument allows arbitrary
   146     placement of the legend.
   147 
   148     Bbox coordinates are interpreted in the coordinate system given by
   149     *bbox_transform*, with the default transform
   150     Axes or Figure coordinates, depending on which ``legend`` is called.
   151 
   152     If a 4-tuple or `.BboxBase` is given, then it specifies the bbox
   153     ``(x, y, width, height)`` that the legend is placed in.
   154     To put the legend in the best location in the bottom right
   155     quadrant of the axes (or figure)::
   156 
   157         loc='best', bbox_to_anchor=(0.5, 0., 0.5, 0.5)
   158 
   159     A 2-tuple ``(x, y)`` places the corner of the legend specified by *loc* at
   160     x, y.  For example, to put the legend's upper right-hand corner in the
   161     center of the axes (or figure) the following keywords can be used::
   162 
   163         loc='upper right', bbox_to_anchor=(0.5, 0.5)
   164 
   165 ncols : int, default: 1
   166     The number of columns that the legend has.
   167 
   168     For backward compatibility, the spelling *ncol* is also supported
   169     but it is discouraged. If both are given, *ncols* takes precedence.
   170 
   171 prop : None or `matplotlib.font_manager.FontProperties` or dict
   172     The font properties of the legend. If None (default), the current
   173     :data:`matplotlib.rcParams` will be used.
   174 
   175 fontsize : int or {'xx-small', 'x-small', 'small', 'medium', 'large', \
   176 'x-large', 'xx-large'}
   177     The font size of the legend. If the value is numeric the size will be the
   178     absolute font size in points. String values are relative to the current
   179     default font size. This argument is only used if *prop* is not specified.
   180 
   181 labelcolor : str or list, default: :rc:`legend.labelcolor`
   182     The color of the text in the legend. Either a valid color string
   183     (for example, 'red'), or a list of color strings. The labelcolor can
   184     also be made to match the color of the line or marker using 'linecolor',
   185     'markerfacecolor' (or 'mfc'), or 'markeredgecolor' (or 'mec').
   186 
   187     Labelcolor can be set globally using :rc:`legend.labelcolor`. If None,
   188     use :rc:`text.color`.
   189 
   190 numpoints : int, default: :rc:`legend.numpoints`
   191     The number of marker points in the legend when creating a legend
   192     entry for a `.Line2D` (line).
   193 
   194 scatterpoints : int, default: :rc:`legend.scatterpoints`
   195     The number of marker points in the legend when creating
   196     a legend entry for a `.PathCollection` (scatter plot).
   197 
   198 scatteryoffsets : iterable of floats, default: ``[0.375, 0.5, 0.3125]``
   199     The vertical offset (relative to the font size) for the markers
   200     created for a scatter plot legend entry. 0.0 is at the base the
   201     legend text, and 1.0 is at the top. To draw all markers at the
   202     same height, set to ``[0.5]``.
   203 
   204 markerscale : float, default: :rc:`legend.markerscale`
   205     The relative size of legend markers compared with the originally
   206     drawn ones.
   207 
   208 markerfirst : bool, default: True
   209     If *True*, legend marker is placed to the left of the legend label.
   210     If *False*, legend marker is placed to the right of the legend label.
   211 
   212 frameon : bool, default: :rc:`legend.frameon`
   213     Whether the legend should be drawn on a patch (frame).
   214 
   215 fancybox : bool, default: :rc:`legend.fancybox`
   216     Whether round edges should be enabled around the `.FancyBboxPatch` which
   217     makes up the legend's background.
   218 
   219 shadow : bool, default: :rc:`legend.shadow`
   220     Whether to draw a shadow behind the legend.
   221 
   222 framealpha : float, default: :rc:`legend.framealpha`
   223     The alpha transparency of the legend's background.
   224     If *shadow* is activated and *framealpha* is ``None``, the default value is
   225     ignored.
   226 
   227 facecolor : "inherit" or color, default: :rc:`legend.facecolor`
   228     The legend's background color.
   229     If ``"inherit"``, use :rc:`axes.facecolor`.
   230 
   231 edgecolor : "inherit" or color, default: :rc:`legend.edgecolor`
   232     The legend's background patch edge color.
   233     If ``"inherit"``, use take :rc:`axes.edgecolor`.
   234 
   235 mode : {"expand", None}
   236     If *mode* is set to ``"expand"`` the legend will be horizontally
   237     expanded to fill the axes area (or *bbox_to_anchor* if defines
   238     the legend's size).
   239 
   240 bbox_transform : None or `matplotlib.transforms.Transform`
   241     The transform for the bounding box (*bbox_to_anchor*). For a value
   242     of ``None`` (default) the Axes'
   243     :data:`~matplotlib.axes.Axes.transAxes` transform will be used.
   244 
   245 title : str or None
   246     The legend's title. Default is no title (``None``).
   247 
   248 title_fontproperties : None or `matplotlib.font_manager.FontProperties` or dict
   249     The font properties of the legend's title. If None (default), the
   250     *title_fontsize* argument will be used if present; if *title_fontsize* is
   251     also None, the current :rc:`legend.title_fontsize` will be used.
   252 
   253 title_fontsize : int or {'xx-small', 'x-small', 'small', 'medium', 'large', \
   254 'x-large', 'xx-large'}, default: :rc:`legend.title_fontsize`
   255     The font size of the legend's title.
   256     Note: This cannot be combined with *title_fontproperties*. If you want
   257     to set the fontsize alongside other font properties, use the *size*
   258     parameter in *title_fontproperties*.
   259 
   260 alignment : {'center', 'left', 'right'}, default: 'center'
   261     The alignment of the legend title and the box of entries. The entries
   262     are aligned as a single block, so that markers always lined up.
   263 
   264 borderpad : float, default: :rc:`legend.borderpad`
   265     The fractional whitespace inside the legend border, in font-size units.
   266 
   267 labelspacing : float, default: :rc:`legend.labelspacing`
   268     The vertical space between the legend entries, in font-size units.
   269 
   270 handlelength : float, default: :rc:`legend.handlelength`
   271     The length of the legend handles, in font-size units.
   272 
   273 handleheight : float, default: :rc:`legend.handleheight`
   274     The height of the legend handles, in font-size units.
   275 
   276 handletextpad : float, default: :rc:`legend.handletextpad`
   277     The pad between the legend handle and text, in font-size units.
   278 
   279 borderaxespad : float, default: :rc:`legend.borderaxespad`
   280     The pad between the axes and legend border, in font-size units.
   281 
   282 columnspacing : float, default: :rc:`legend.columnspacing`
   283     The spacing between columns, in font-size units.
   284 
   285 handler_map : dict or None
   286     The custom dictionary mapping instances or types to a legend
   287     handler. This *handler_map* updates the default handler map
   288     found at `matplotlib.legend.Legend.get_legend_handler_map`.
   289 """)
   290 
   291 
   292 class Legend(Artist):
   293     """
   294     Place a legend on the axes at location loc.
   295     """
   296 
   297     # 'best' is only implemented for axes legends
   298     codes = {'best': 0, **AnchoredOffsetbox.codes}
   299     zorder = 5
   300 
   301     def __str__(self):
   302         return "Legend"
   303 
   304     @_api.make_keyword_only("3.6", "loc")
   305     @_docstring.dedent_interpd
   306     def __init__(
   307         self, parent, handles, labels,
   308         loc=None,
   309         numpoints=None,      # number of points in the legend line
   310         markerscale=None,    # relative size of legend markers vs. original
   311         markerfirst=True,    # left/right ordering of legend marker and label
   312         scatterpoints=None,  # number of scatter points
   313         scatteryoffsets=None,
   314         prop=None,           # properties for the legend texts
   315         fontsize=None,       # keyword to set font size directly
   316         labelcolor=None,     # keyword to set the text color
   317 
   318         # spacing & pad defined as a fraction of the font-size
   319         borderpad=None,      # whitespace inside the legend border
   320         labelspacing=None,   # vertical space between the legend entries
   321         handlelength=None,   # length of the legend handles
   322         handleheight=None,   # height of the legend handles
   323         handletextpad=None,  # pad between the legend handle and text
   324         borderaxespad=None,  # pad between the axes and legend border
   325         columnspacing=None,  # spacing between columns
   326 
   327         ncols=1,     # number of columns
   328         mode=None,  # horizontal distribution of columns: None or "expand"
   329 
   330         fancybox=None,  # True: fancy box, False: rounded box, None: rcParam
   331         shadow=None,
   332         title=None,           # legend title
   333         title_fontsize=None,  # legend title font size
   334         framealpha=None,      # set frame alpha
   335         edgecolor=None,       # frame patch edgecolor
   336         facecolor=None,       # frame patch facecolor
   337 
   338         bbox_to_anchor=None,  # bbox to which the legend will be anchored
   339         bbox_transform=None,  # transform for the bbox
   340         frameon=None,         # draw frame
   341         handler_map=None,
   342         title_fontproperties=None,  # properties for the legend title
   343         alignment="center",       # control the alignment within the legend box
   344         *,
   345         ncol=1  # synonym for ncols (backward compatibility)
   346     ):
   347 ... eliding lines 347-575 ...
   576 
   577     def _set_artist_props(self, a):
   578 ... eliding lines 578-586 ...
   587 
   588     def _set_loc(self, loc):
   589         # find_offset function will be provided to _legend_box and
   590         # _legend_box will draw itself at the location of the return
   591         # value of the find_offset.
   592         self._loc_used_default = False
   593         self._loc_real = loc
   594         self.stale = True
   595         self._legend_box.set_offset(self._findoffset)
   596 
   597     def set_ncols(self, ncols):
   598         """Set the number of columns."""
   599         self._ncols = nco<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's search for the `draggable` method in the Legend class to understand how it's currently implemented:
```

### ACTION
```
grep -n "def draggable" /testbed/lib/matplotlib/legend.py
```

---

## STEP 4

### RESPONSE
```
Let's try a more general search:
```

### ACTION
```
grep -n "draggable" /testbed/lib/matplotlib/legend.py
```

### OBSERVATION
```
540:        self._draggable = None
1079:    def set_draggable(self, state, use_blit=False, update='loc'):
1103:            if self._draggable is None:
1104:                self._draggable = DraggableLegend(self,
1108:            if self._draggable is not None:
1109:                self._draggable.disconnect()
1110:            self._draggable = None
1111:        return self._draggable
1113:    def get_draggable(self):
1114:        """Return ``True`` if the legend is draggable, ``False`` otherwise."""
1115:        return self._draggable is not None
```

---

## STEP 5

### RESPONSE
```
Now let's look at the implementation of the `set_draggable` method:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py  --view_range 1079 1112
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/legend.py:
  1079	    def set_draggable(self, state, use_blit=False, update='loc'):
  1080	        """
  1081	        Enable or disable mouse dragging support of the legend.
  1082	
  1083	        Parameters
  1084	        ----------
  1085	        state : bool
  1086	            Whether mouse dragging is enabled.
  1087	        use_blit : bool, optional
  1088	            Use blitting for faster image composition. For details see
  1089	            :ref:`func-animation`.
  1090	        update : {'loc', 'bbox'}, optional
  1091	            The legend parameter to be changed when dragged:
  1092	
  1093	            - 'loc': update the *loc* parameter of the legend
  1094	            - 'bbox': update the *bbox_to_anchor* parameter of the legend
  1095	
  1096	        Returns
  1097	        -------
  1098	        `.DraggableLegend` or *None*
  1099	            If *state* is ``True`` this returns the `.DraggableLegend` helper
  1100	            instance. Otherwise this returns *None*.
  1101	        """
  1102	        if state:
  1103	            if self._draggable is None:
  1104	                self._draggable = DraggableLegend(self,
  1105	                                                  use_blit,
  1106	                                                  update=update)
  1107	        else:
  1108	            if self._draggable is not None:
  1109	                self._draggable.disconnect()
  1110	            self._draggable = None
  1111	        return self._draggable
  1112
```

---

## STEP 6

### RESPONSE
```
Now let's look at the `__init__` method of the Legend class to understand where we need to add the `draggable` parameter:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py  --view_range 306 346
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/legend.py:
   306	    def __init__(
   307	        self, parent, handles, labels,
   308	        loc=None,
   309	        numpoints=None,      # number of points in the legend line
   310	        markerscale=None,    # relative size of legend markers vs. original
   311	        markerfirst=True,    # left/right ordering of legend marker and label
   312	        scatterpoints=None,  # number of scatter points
   313	        scatteryoffsets=None,
   314	        prop=None,           # properties for the legend texts
   315	        fontsize=None,       # keyword to set font size directly
   316	        labelcolor=None,     # keyword to set the text color
   317	
   318	        # spacing & pad defined as a fraction of the font-size
   319	        borderpad=None,      # whitespace inside the legend border
   320	        labelspacing=None,   # vertical space between the legend entries
   321	        handlelength=None,   # length of the legend handles
   322	        handleheight=None,   # height of the legend handles
   323	        handletextpad=None,  # pad between the legend handle and text
   324	        borderaxespad=None,  # pad between the axes and legend border
   325	        columnspacing=None,  # spacing between columns
   326	
   327	        ncols=1,     # number of columns
   328	        mode=None,  # horizontal distribution of columns: None or "expand"
   329	
   330	        fancybox=None,  # True: fancy box, False: rounded box, None: rcParam
   331	        shadow=None,
   332	        title=None,           # legend title
   333	        title_fontsize=None,  # legend title font size
   334	        framealpha=None,      # set frame alpha
   335	        edgecolor=None,       # frame patch edgecolor
   336	        facecolor=None,       # frame patch facecolor
   337	
   338	        bbox_to_anchor=None,  # bbox to which the legend will be anchored
   339	        bbox_transform=None,  # transform for the bbox
   340	        frameon=None,         # draw frame
   341	        handler_map=None,
   342	        title_fontproperties=None,  # properties for the legend title
   343	        alignment="center",       # control the alignment within the legend box
   344	        *,
   345	        ncol=1  # synonym for ncols (backward compatibility)
   346	    ):
```

---

## STEP 7

### RESPONSE
```
Let's also look at the initialization part of the Legend class to see where the `_draggable` attribute is initialized:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py  --view_range 346 550
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/legend.py:
   346	    ):
   347	        """
   348	        Parameters
   349	        ----------
   350	        parent : `~matplotlib.axes.Axes` or `.Figure`
   351	            The artist that contains the legend.
   352	
   353	        handles : list of `.Artist`
   354	            A list of Artists (lines, patches) to be added to the legend.
   355	
   356	        labels : list of str
   357	            A list of labels to show next to the artists. The length of handles
   358	            and labels should be the same. If they are not, they are truncated
   359	            to the smaller of both lengths.
   360	
   361	        Other Parameters
   362	        ----------------
   363	        %(_legend_kw_doc)s
   364	
   365	        Notes
   366	        -----
   367	        Users can specify any arbitrary location for the legend using the
   368	        *bbox_to_anchor* keyword argument. *bbox_to_anchor* can be a
   369	        `.BboxBase` (or derived there from) or a tuple of 2 or 4 floats.
   370	        See `set_bbox_to_anchor` for more detail.
   371	
   372	        The legend location can be specified by setting *loc* with a tuple of
   373	        2 floats, which is interpreted as the lower-left corner of the legend
   374	        in the normalized axes coordinate.
   375	        """
   376	        # local import only to avoid circularity
   377	        from matplotlib.axes import Axes
   378	        from matplotlib.figure import FigureBase
   379	
   380	        super().__init__()
   381	
   382	        if prop is None:
   383	            if fontsize is not None:
   384	                self.prop = FontProperties(size=fontsize)
   385	            else:
   386	                self.prop = FontProperties(
   387	                    size=mpl.rcParams["legend.fontsize"])
   388	        else:
   389	            self.prop = FontProperties._from_any(prop)
   390	            if isinstance(prop, dict) and "size" not in prop:
   391	                self.prop.set_size(mpl.rcParams["legend.fontsize"])
   392	
   393	        self._fontsize = self.prop.get_size_in_points()
   394	
   395	        self.texts = []
   396	        self.legendHandles = []
   397	        self._legend_title_box = None
   398	
   399	        #: A dictionary with the extra handler mappings for this Legend
   400	        #: instance.
   401	        self._custom_handler_map = handler_map
   402	
   403	        def val_or_rc(val, rc_name):
   404	            return val if val is not None else mpl.rcParams[rc_name]
   405	
   406	        self.numpoints = val_or_rc(numpoints, 'legend.numpoints')
   407	        self.markerscale = val_or_rc(markerscale, 'legend.markerscale')
   408	        self.scatterpoints = val_or_rc(scatterpoints, 'legend.scatterpoints')
   409	        self.borderpad = val_or_rc(borderpad, 'legend.borderpad')
   410	        self.labelspacing = val_or_rc(labelspacing, 'legend.labelspacing')
   411	        self.handlelength = val_or_rc(handlelength, 'legend.handlelength')
   412	        self.handleheight = val_or_rc(handleheight, 'legend.handleheight')
   413	        self.handletextpad = val_or_rc(handletextpad, 'legend.handletextpad')
   414	        self.borderaxespad = val_or_rc(borderaxespad, 'legend.borderaxespad')
   415	        self.columnspacing = val_or_rc(columnspacing, 'legend.columnspacing')
   416	        self.shadow = val_or_rc(shadow, 'legend.shadow')
   417	        # trim handles and labels if illegal label...
   418	        _lab, _hand = [], []
   419	        for label, handle in zip(labels, handles):
   420	            if isinstance(label, str) and label.startswith('_'):
   421	                _api.warn_external(f"The label {label!r} of {handle!r} starts "
   422	                                   "with '_'. It is thus excluded from the "
   423	                                   "legend.")
   424	            else:
   425	                _lab.append(label)
   426	                _hand.append(handle)
   427	        labels, handles = _lab, _hand
   428	
   429	        handles = list(handles)
   430	        if len(handles) < 2:
   431	            ncols = 1
   432	        self._ncols = ncols if ncols != 1 else ncol
   433	
   434	        if self.numpoints <= 0:
   435	            raise ValueError("numpoints must be > 0; it was %d" % numpoints)
   436	
   437	        # introduce y-offset for handles of the scatter plot
   438	        if scatteryoffsets is None:
   439	            self._scatteryoffsets = np.array([3. / 8., 4. / 8., 2.5 / 8.])
   440	        else:
   441	            self._scatteryoffsets = np.asarray(scatteryoffsets)
   442	        reps = self.scatterpoints // len(self._scatteryoffsets) + 1
   443	        self._scatteryoffsets = np.tile(self._scatteryoffsets,
   444	                                        reps)[:self.scatterpoints]
   445	
   446	        # _legend_box is a VPacker instance that contains all
   447	        # legend items and will be initialized from _init_legend_box()
   448	        # method.
   449	        self._legend_box = None
   450	
   451	        if isinstance(parent, Axes):
   452	            self.isaxes = True
   453	            self.axes = parent
   454	            self.set_figure(parent.figure)
   455	        elif isinstance(parent, FigureBase):
   456	            self.isaxes = False
   457	            self.set_figure(parent)
   458	        else:
   459	            raise TypeError(
   460	                "Legend needs either Axes or FigureBase as parent"
   461	            )
   462	        self.parent = parent
   463	
   464	        self._loc_used_default = loc is None
   465	        if loc is None:
   466	            loc = mpl.rcParams["legend.loc"]
   467	            if not self.isaxes and loc in [0, 'best']:
   468	                loc = 'upper right'
   469	        if isinstance(loc, str):
   470	            loc = _api.check_getitem(self.codes, loc=loc)
   471	        if not self.isaxes and loc == 0:
   472	            raise ValueError(
   473	                "Automatic legend placement (loc='best') not implemented for "
   474	                "figure legend")
   475	
   476	        self._mode = mode
   477	        self.set_bbox_to_anchor(bbox_to_anchor, bbox_transform)
   478	
   479	        # We use FancyBboxPatch to draw a legend frame. The location
   480	        # and size of the box will be updated during the drawing time.
   481	
   482	        if facecolor is None:
   483	            facecolor = mpl.rcParams["legend.facecolor"]
   484	        if facecolor == 'inherit':
   485	            facecolor = mpl.rcParams["axes.facecolor"]
   486	
   487	        if edgecolor is None:
   488	            edgecolor = mpl.rcParams["legend.edgecolor"]
   489	        if edgecolor == 'inherit':
   490	            edgecolor = mpl.rcParams["axes.edgecolor"]
   491	
   492	        if fancybox is None:
   493	            fancybox = mpl.rcParams["legend.fancybox"]
   494	
   495	        self.legendPatch = FancyBboxPatch(
   496	            xy=(0, 0), width=1, height=1,
   497	            facecolor=facecolor, edgecolor=edgecolor,
   498	            # If shadow is used, default to alpha=1 (#8943).
   499	            alpha=(framealpha if framealpha is not None
   500	                   else 1 if shadow
   501	                   else mpl.rcParams["legend.framealpha"]),
   502	            # The width and height of the legendPatch will be set (in draw())
   503	            # to the length that includes the padding. Thus we set pad=0 here.
   504	            boxstyle=("round,pad=0,rounding_size=0.2" if fancybox
   505	                      else "square,pad=0"),
   506	            mutation_scale=self._fontsize,
   507	            snap=True,
   508	            visible=(frameon if frameon is not None
   509	                     else mpl.rcParams["legend.frameon"])
   510	        )
   511	        self._set_artist_props(self.legendPatch)
   512	
   513	        _api.check_in_list(["center", "left", "right"], alignment=alignment)
   514	        self._alignment = alignment
   515	
   516	        # init with null renderer
   517	        self._init_legend_box(handles, labels, markerfirst)
   518	
   519	        tmp = self._loc_used_default
   520	        self._set_loc(loc)
   521	        self._loc_used_default = tmp  # ignore changes done by _set_loc
   522	
   523	        # figure out title font properties:
   524	        if title_fontsize is not None and title_fontproperties is not None:
   525	            raise ValueError(
   526	                "title_fontsize and title_fontproperties can't be specified "
   527	                "at the same time. Only use one of them. ")
   528	        title_prop_fp = FontProperties._from_any(title_fontproperties)
   529	        if isinstance(title_fontproperties, dict):
   530	            if "size" not in title_fontproperties:
   531	                title_fontsize = mpl.rcParams["legend.title_fontsize"]
   532	                title_prop_fp.set_size(title_fontsize)
   533	        elif title_fontsize is not None:
   534	            title_prop_fp.set_size(title_fontsize)
   535	        elif not isinstance(title_fontproperties, FontProperties):
   536	            title_fontsize = mpl.rcParams["legend.title_fontsize"]
   537	            title_prop_fp.set_size(title_fontsize)
   538	
   539	        self.set_title(title, prop=title_prop_fp)
   540	        self._draggable = None
   541	
   542	        # set the text color
   543	
   544	        color_getters = {  # getter function depends on line or patch
   545	            'linecolor':       ['get_color',           'get_facecolor'],
   546	            'markerfacecolor': ['get_markerfacecolor', 'get_facecolor'],
   547	            'mfc':             ['get_markerfacecolor', 'get_facecolor'],
   548	            'markeredgecolor': ['get_markeredgecolor', 'get_edgecolor'],
   549	            'mec':             ['get_markeredgecolor', 'get_edgecolor'],
   550	        }
```

---

## STEP 8

### RESPONSE
```
Now I have a good understanding of how the Legend class is implemented and how the draggable functionality works. Let's also look at some examples to understand how the Legend class is used in practice:
```

### ACTION
```
str_replace_editor view /testbed/examples/text_labels_and_annotations/legend.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/examples/text_labels_and_annotations/legend.py:
     1	"""
     2	===============================
     3	Legend using pre-defined labels
     4	===============================
     5	
     6	Defining legend labels with plots.
     7	"""
     8	
     9	
    10	import numpy as np
    11	import matplotlib.pyplot as plt
    12	
    13	# Make some fake data.
    14	a = b = np.arange(0, 3, .02)
    15	c = np.exp(a)
    16	d = c[::-1]
    17	
    18	# Create plots with pre-defined labels.
    19	fig, ax = plt.subplots()
    20	ax.plot(a, c, 'k--', label='Model length')
    21	ax.plot(a, d, 'k:', label='Data length')
    22	ax.plot(a, c + d, 'k', label='Total message length')
    23	
    24	legend = ax.legend(loc='upper center', shadow=True, fontsize='x-large')
    25	
    26	# Put a nicer background color on the legend.
    27	legend.get_frame().set_facecolor('C0')
    28	
    29	plt.show()
    30	
    31	#############################################################################
    32	#
    33	# .. admonition:: References
    34	#
    35	#    The use of the following functions, methods, classes and modules is shown
    36	#    in this example:
    37	#
    38	#    - `matplotlib.axes.Axes.plot` / `matplotlib.pyplot.plot`
    39	#    - `matplotlib.axes.Axes.legend` / `matplotlib.pyplot.legend`
    40
```

---

## STEP 9

### RESPONSE
```
Let's also check if there are any examples that use the draggable functionality:
```

### ACTION
```
grep -r "draggable" /testbed/examples/
```

### OBSERVATION
```
/testbed/examples/text_labels_and_annotations/annotation_demo.py:# It is also possible to generate draggable annotations
/testbed/examples/text_labels_and_annotations/annotation_demo.py:an1.draggable()
/testbed/examples/text_labels_and_annotations/annotation_demo.py:an2.draggable()
```

---

## STEP 10

### RESPONSE
```
Let's check if there are any examples that specifically use the draggable legend functionality:
```

### ACTION
```
grep -r "legend.*draggable" /testbed/examples/
```

---

## STEP 11

### ACTION
```
grep -r "draggable.*legend" /testbed/examples/
```

---

## STEP 12

### RESPONSE
```
Let's try a more general search:
```

### ACTION
```
grep -r "legend.*set_draggable" /testbed/examples/
```

---

## STEP 13

### RESPONSE
```
Let's check the documentation for any examples:
```

### ACTION
```
grep -r "set_draggable" /testbed/lib/matplotlib/
```

### OBSERVATION
```
/testbed/lib/matplotlib/tests/test_legend.py:def test_get_set_draggable():
/testbed/lib/matplotlib/tests/test_legend.py:    legend.set_draggable(True)
/testbed/lib/matplotlib/tests/test_legend.py:    legend.set_draggable(False)
/testbed/lib/matplotlib/legend.py:    def set_draggable(self, state, use_blit=False, update='loc'):
/testbed/lib/matplotlib/backends/qt_editor/figureoptions.py:                new_legend.set_draggable(draggable)
```

---

## STEP 14

### RESPONSE
```
Let's look at the test case to understand how the draggable functionality is tested:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/tests/test_legend.py  --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/tests/test_legend.py:
     1	import collections
     2	import platform
     3	from unittest import mock
     4	import warnings
     5	
     6	import numpy as np
     7	import pytest
     8	
     9	from matplotlib.testing.decorators import check_figures_equal, image_comparison
    10	from matplotlib.testing._markers import needs_usetex
    11	import matplotlib.pyplot as plt
    12	import matplotlib as mpl
    13	import matplotlib.transforms as mtransforms
    14	import matplotlib.collections as mcollections
    15	import matplotlib.lines as mlines
    16	from matplotlib.legend_handler import HandlerTuple
    17	import matplotlib.legend as mlegend
    18	from matplotlib import rc_context
    19	from matplotlib.font_manager import FontProperties
    20	
    21	
    22	def test_legend_ordereddict():
    23	    # smoketest that ordereddict inputs work...
    24	
    25	    X = np.random.randn(10)
    26	    Y = np.random.randn(10)
    27	    labels = ['a'] * 5 + ['b'] * 5
    28	    colors = ['r'] * 5 + ['g'] * 5
    29	
    30	    fig, ax = plt.subplots()
    31	    for x, y, label, color in zip(X, Y, labels, colors):
    32	        ax.scatter(x, y, label=label, c=color)
    33	
    34	    handles, labels = ax.get_legend_handles_labels()
    35	    legend = collections.OrderedDict(zip(labels, handles))
    36	    ax.legend(legend.values(), legend.keys(),
    37	              loc='center left', bbox_to_anchor=(1, .5))
    38	
    39	
    40	@image_comparison(['legend_auto1'], remove_text=True)
    41	def test_legend_auto1():
    42	    """Test automatic legend placement"""
    43	    fig, ax = plt.subplots()
    44	    x = np.arange(100)
    45	    ax.plot(x, 50 - x, 'o', label='y=1')
    46	    ax.plot(x, x - 50, 'o', label='y=-1')
    47	    ax.legend(loc='best')
    48	
    49	
    50	@image_comparison(['legend_auto2'], remove_text=True)
```

---

## STEP 15

### RESPONSE
```
Let's find the test for the draggable functionality:
```

### ACTION
```
grep -n -A 10 "test_get_set_draggable" /testbed/lib/matplotlib/tests/test_legend.py
```

### OBSERVATION
```
777:def test_get_set_draggable():
778-    legend = plt.legend()
779-    assert not legend.get_draggable()
780-    legend.set_draggable(True)
781-    assert legend.get_draggable()
782-    legend.set_draggable(False)
783-    assert not legend.get_draggable()
784-
785-
786-def test_alpha_handles():
787-    x, n, hh = plt.hist([1, 2, 3], alpha=0.25, label='data', color='red')
```

---

## STEP 16

### RESPONSE
```
## Step 2: Create a script to reproduce the current behavior

Now that I understand how the Legend class works and how the draggable functionality is implemented, let's create a script to demonstrate the current behavior:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_legend_draggable.py --file_text '"""
Script to demonstrate the current behavior of legend draggable functionality.
Currently, we need to call set_draggable() after creating the legend.
"""
import matplotlib.pyplot as plt
import numpy as np

# Create some sample data
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# Create a figure and plot the data
fig, ax = plt.subplots()
line1, = ax.plot(x, y1, label='"'"'sin(x)'"'"')
line2, = ax.plot(x, y2, label='"'"'cos(x)'"'"')

# Create a legend
legend = ax.legend(loc='"'"'upper right'"'"')

# Make the legend draggable after creation
legend.set_draggable(True)

plt.title('"'"'Legend is draggable (set after creation)'"'"')
plt.show()'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_legend_draggable.py
```

---

## STEP 17

### RESPONSE
```
Let's run the script to see the current behavior:
```

### ACTION
```
cd /testbed && python reproduce_legend_draggable.py
```

---

## STEP 18

### RESPONSE
```
The script runs without errors, but we can't see the visual output in this environment. That's fine - we know the script works and demonstrates the current behavior where we need to call `set_draggable(True)` after creating the legend.

## Step 3: Edit the source code to resolve the issue

Now, let's modify the Legend class to add a `draggable` parameter to the `__init__` method. We'll need to:

1. Add the `draggable` parameter to the `__init__` method signature
2. Update the initialization code to call `set_draggable` if `draggable` is True

Here's the implementation:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/legend.py   --old_str '    @_api.make_keyword_only("3.6", "loc")
    @_docstring.dedent_interpd
    def __init__(
        self, parent, handles, labels,
        loc=None,
        numpoints=None,      # number of points in the legend line
        markerscale=None,    # relative size of legend markers vs. original
        markerfirst=True,    # left/right ordering of legend marker and label
        scatterpoints=None,  # number of scatter points
        scatteryoffsets=None,
        prop=None,           # properties for the legend texts
        fontsize=None,       # keyword to set font size directly
        labelcolor=None,     # keyword to set the text color

        # spacing & pad defined as a fraction of the font-size
        borderpad=None,      # whitespace inside the legend border
        labelspacing=None,   # vertical space between the legend entries
        handlelength=None,   # length of the legend handles
        handleheight=None,   # height of the legend handles
        handletextpad=None,  # pad between the legend handle and text
        borderaxespad=None,  # pad between the axes and legend border
        columnspacing=None,  # spacing between columns

        ncols=1,     # number of columns
        mode=None,  # horizontal distribution of columns: None or "expand"

        fancybox=None,  # True: fancy box, False: rounded box, None: rcParam
        shadow=None,
        title=None,           # legend title
        title_fontsize=None,  # legend title font size
        framealpha=None,      # set frame alpha
        edgecolor=None,       # frame patch edgecolor
        facecolor=None,       # frame patch facecolor

        bbox_to_anchor=None,  # bbox to which the legend will be anchored
        bbox_transform=None,  # transform for the bbox
        frameon=None,         # draw frame
        handler_map=None,
        title_fontproperties=None,  # properties for the legend title
        alignment="center",       # control the alignment within the legend box
        *,
        ncol=1  # synonym for ncols (backward compatibility)
    ):' --new_str '    @_api.make_keyword_only("3.6", "loc")
    @_docstring.dedent_interpd
    def __init__(
        self, parent, handles, labels,
        loc=None,
        numpoints=None,      # number of points in the legend line
        markerscale=None,    # relative size of legend markers vs. original
        markerfirst=True,    # left/right ordering of legend marker and label
        scatterpoints=None,  # number of scatter points
        scatteryoffsets=None,
        prop=None,           # properties for the legend texts
        fontsize=None,       # keyword to set font size directly
        labelcolor=None,     # keyword to set the text color

        # spacing & pad defined as a fraction of the font-size
        borderpad=None,      # whitespace inside the legend border
        labelspacing=None,   # vertical space between the legend entries
        handlelength=None,   # length of the legend handles
        handleheight=None,   # height of the legend handles
        handletextpad=None,  # pad between the legend handle and text
        borderaxespad=None,  # pad between the axes and legend border
        columnspacing=None,  # spacing between columns

        ncols=1,     # number of columns
        mode=None,  # horizontal distribution of columns: None or "expand"

        fancybox=None,  # True: fancy box, False: rounded box, None: rcParam
        shadow=None,
        title=None,           # legend title
        title_fontsize=None,  # legend title font size
        framealpha=None,      # set frame alpha
        edgecolor=None,       # frame patch edgecolor
        facecolor=None,       # frame patch facecolor

        bbox_to_anchor=None,  # bbox to which the legend will be anchored
        bbox_transform=None,  # transform for the bbox
        frameon=None,         # draw frame
        handler_map=None,
        title_fontproperties=None,  # properties for the legend title
        alignment="center",       # control the alignment within the legend box
        draggable=False,      # whether the legend can be dragged with the mouse
        *,
        ncol=1  # synonym for ncols (backward compatibility)
    ):'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/legend.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/legend.py:
   299	    zorder = 5
   300	
   301	    def __str__(self):
   302	        return "Legend"
   303	
   304	    @_api.make_keyword_only("3.6", "loc")
   305	    @_docstring.dedent_interpd
   306	    def __init__(
   307	        self, parent, handles, labels,
   308	        loc=None,
   309	        numpoints=None,      # number of points in the legend line
   310	        markerscale=None,    # relative size of legend markers vs. original
   311	        markerfirst=True,    # left/right ordering of legend marker and label
   312	        scatterpoints=None,  # number of scatter points
   313	        scatteryoffsets=None,
   314	        prop=None,           # properties for the legend texts
   315	        fontsize=None,       # keyword to set font size directly
   316	        labelcolor=None,     # keyword to set the text color
   317	
   318	        # spacing & pad defined as a fraction of the font-size
   319	        borderpad=None,      # whitespace inside the legend border
   320	        labelspacing=None,   # vertical space between the legend entries
   321	        handlelength=None,   # length of the legend handles
   322	        handleheight=None,   # height of the legend handles
   323	        handletextpad=None,  # pad between the legend handle and text
   324	        borderaxespad=None,  # pad between the axes and legend border
   325	        columnspacing=None,  # spacing between columns
   326	
   327	        ncols=1,     # number of columns
   328	        mode=None,  # horizontal distribution of columns: None or "expand"
   329	
   330	        fancybox=None,  # True: fancy box, False: rounded box, None: rcParam
   331	        shadow=None,
   332	        title=None,           # legend title
   333	        title_fontsize=None,  # legend title font size
   334	        framealpha=None,      # set frame alpha
   335	        edgecolor=None,       # frame patch edgecolor
   336	        facecolor=None,       # frame patch facecolor
   337	
   338	        bbox_to_anchor=None,  # bbox to which the legend will be anchored
   339	        bbox_transform=None,  # transform for the bbox
   340	        frameon=None,         # draw frame
   341	        handler_map=None,
   342	        title_fontproperties=None,  # properties for the legend title
   343	        alignment="center",       # control the alignment within the legend box
   344	        draggable=False,      # whether the legend can be dragged with the mouse
   345	        *,
   346	        ncol=1  # synonym for ncols (backward compatibility)
   347	    ):
   348	        """
   349	        Parameters
   350	        ----------
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 19

### RESPONSE
```
Now, let's update the documentation in the docstring to include the new `draggable` parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/legend.py   --old_str '        alignment : {'"'"'center'"'"', '"'"'left'"'"', '"'"'right'"'"'}, default: '"'"'center'"'"'
            The alignment of the legend title and the box of entries. The entries
            are aligned as a single block, so that markers always lined up.

        borderpad : float, default: :rc:`legend.borderpad`
            The fractional whitespace inside the legend border, in font-size units.' --new_str '        alignment : {'"'"'center'"'"', '"'"'left'"'"', '"'"'right'"'"'}, default: '"'"'center'"'"'
            The alignment of the legend title and the box of entries. The entries
            are aligned as a single block, so that markers always lined up.

        draggable : bool, default: False
            If True, the legend can be dragged with the mouse.

        borderpad : float, default: :rc:`legend.borderpad`
            The fractional whitespace inside the legend border, in font-size units.'
```

### OBSERVATION
```
No replacement was performed, old_str `        alignment : {'center', 'left', 'right'}, default: 'center'
            The alignment of the legend title and the box of entries. The entries
            are aligned as a single block, so that markers always lined up.

        borderpad : float, default: :rc:`legend.borderpad`
            The fractional whitespace inside the legend border, in font-size units.` did not appear verbatim in /testbed/lib/matplotlib/legend.py.
```

---

## STEP 20

### RESPONSE
```
Let's try to find the exact docstring in the file:
```

### ACTION
```
grep -n -A 5 "alignment :" /testbed/lib/matplotlib/legend.py
```

### OBSERVATION
```
260:alignment : {'center', 'left', 'right'}, default: 'center'
261-    The alignment of the legend title and the box of entries. The entries
262-    are aligned as a single block, so that markers always lined up.
263-
264-borderpad : float, default: :rc:`legend.borderpad`
265-    The fractional whitespace inside the legend border, in font-size units.
--
888:        alignment : {'center', 'left', 'right'}.
889-
890-        """
891-        _api.check_in_list(["center", "left", "right"], alignment=alignment)
892-        self._alignment = alignment
893-        self._legend_box.align = alignment
```

---

## STEP 21

### RESPONSE
```
Now let's update the docstring in the right place:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/legend.py   --old_str 'alignment : {'"'"'center'"'"', '"'"'left'"'"', '"'"'right'"'"'}, default: '"'"'center'"'"'
    The alignment of the legend title and the box of entries. The entries
    are aligned as a single block, so that markers always lined up.

borderpad : float, default: :rc:`legend.borderpad`' --new_str 'alignment : {'"'"'center'"'"', '"'"'left'"'"', '"'"'right'"'"'}, default: '"'"'center'"'"'
    The alignment of the legend title and the box of entries. The entries
    are aligned as a single block, so that markers always lined up.

draggable : bool, default: False
    If True, the legend can be dragged with the mouse.

borderpad : float, default: :rc:`legend.borderpad`'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/legend.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/legend.py:
   255	    The font size of the legend's title.
   256	    Note: This cannot be combined with *title_fontproperties*. If you want
   257	    to set the fontsize alongside other font properties, use the *size*
   258	    parameter in *title_fontproperties*.
   259	
   260	alignment : {'center', 'left', 'right'}, default: 'center'
   261	    The alignment of the legend title and the box of entries. The entries
   262	    are aligned as a single block, so that markers always lined up.
   263	
   264	draggable : bool, default: False
   265	    If True, the legend can be dragged with the mouse.
   266	
   267	borderpad : float, default: :rc:`legend.borderpad`
   268	    The fractional whitespace inside the legend border, in font-size units.
   269	
   270	labelspacing : float, default: :rc:`legend.labelspacing`
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 22

### RESPONSE
```
Now, let's update the initialization code to call `set_draggable` if `draggable` is True:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/legend.py   --old_str '        self.set_title(title, prop=title_prop_fp)
        self._draggable = None

        # set the text color' --new_str '        self.set_title(title, prop=title_prop_fp)
        self._draggable = None

        # Make the legend draggable if requested
        if draggable:
            self.set_draggable(True)

        # set the text color'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/legend.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/legend.py:
   538	            title_prop_fp.set_size(title_fontsize)
   539	        elif not isinstance(title_fontproperties, FontProperties):
   540	            title_fontsize = mpl.rcParams["legend.title_fontsize"]
   541	            title_prop_fp.set_size(title_fontsize)
   542	
   543	        self.set_title(title, prop=title_prop_fp)
   544	        self._draggable = None
   545	
   546	        # Make the legend draggable if requested
   547	        if draggable:
   548	            self.set_draggable(True)
   549	
   550	        # set the text color
   551	
   552	        color_getters = {  # getter function depends on line or patch
   553	            'linecolor':       ['get_color',           'get_facecolor'],
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 23

### RESPONSE
```
## Step 4: Create a script to test the new functionality

Let's create a script to test the new `draggable` parameter:
```

### ACTION
```
str_replace_editor create /testbed/test_legend_draggable.py --file_text '"""
Script to test the new draggable parameter in the Legend class.
"""
import matplotlib.pyplot as plt
import numpy as np

# Create some sample data
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# Create a figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# First subplot: old way (set_draggable after creation)
ax1.plot(x, y1, label='"'"'sin(x)'"'"')
ax1.plot(x, y2, label='"'"'cos(x)'"'"')
legend1 = ax1.legend(loc='"'"'upper right'"'"')
legend1.set_draggable(True)
ax1.set_title('"'"'Old way: legend.set_draggable(True)'"'"')

# Second subplot: new way (draggable parameter at creation)
ax2.plot(x, y1, label='"'"'sin(x)'"'"')
ax2.plot(x, y2, label='"'"'cos(x)'"'"')
legend2 = ax2.legend(loc='"'"'upper right'"'"', draggable=True)
ax2.set_title('"'"'New way: legend(..., draggable=True)'"'"')

plt.tight_layout()
plt.show()'
```

### OBSERVATION
```
File created successfully at: /testbed/test_legend_draggable.py
```

---

## STEP 24

### RESPONSE
```
Let's run the test script:
```

### ACTION
```
cd /testbed && python test_legend_draggable.py
```

---

## STEP 25

### RESPONSE
```
The script runs without errors, which is a good sign. In a graphical environment, we would be able to see both legends and verify that they are both draggable.

## Step 5: Consider edge cases and ensure the fix handles them

Let's consider some potential edge cases:

1. **Interaction with other parameters**: We should ensure that the `draggable` parameter works correctly with other parameters like `loc`, `bbox_to_anchor`, etc.
2. **Default value**: We've set the default value to `False`, which maintains backward compatibility.
3. **Parameter validation**: We should ensure that the `draggable` parameter accepts only boolean values.

Let's create a more comprehensive test script that covers these edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_legend_draggable_edge_cases.py --file_text '"""
Script to test edge cases for the new draggable parameter in the Legend class.
"""
import matplotlib.pyplot as plt
import numpy as np

# Create some sample data
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# Test 1: Interaction with other parameters
fig1, ax1 = plt.subplots()
ax1.plot(x, y1, label='"'"'sin(x)'"'"')
ax1.plot(x, y2, label='"'"'cos(x)'"'"')
# Test with various other parameters
legend1 = ax1.legend(
    loc='"'"'upper left'"'"',
    bbox_to_anchor=(1.05, 1),
    borderaxespad=0.,
    title='"'"'Legend Title'"'"',
    frameon=True,
    shadow=True,
    fancybox=True,
    draggable=True  # Our new parameter
)
ax1.set_title('"'"'Test 1: Interaction with other parameters'"'"')
plt.tight_layout()
plt.show()

# Test 2: Default value (should not be draggable)
fig2, ax2 = plt.subplots()
ax2.plot(x, y1, label='"'"'sin(x)'"'"')
ax2.plot(x, y2, label='"'"'cos(x)'"'"')
# Don'"'"'t specify draggable parameter (should default to False)
legend2 = ax2.legend(loc='"'"'upper right'"'"')
ax2.set_title('"'"'Test 2: Default value (should not be draggable)'"'"')
# Verify the default value
print(f"Test 2: legend2.get_draggable() = {legend2.get_draggable()}")
plt.show()

# Test 3: Parameter validation
fig3, ax3 = plt.subplots()
ax3.plot(x, y1, label='"'"'sin(x)'"'"')
ax3.plot(x, y2, label='"'"'cos(x)'"'"')
try:
    # Try with a non-boolean value (should still work with any truthy/falsy value)
    legend3 = ax3.legend(loc='"'"'upper right'"'"', draggable=1)
    ax3.set_title('"'"'Test 3: Parameter validation (truthy value)'"'"')
    # Verify the value was converted to boolean
    print(f"Test 3: legend3.get_draggable() = {legend3.get_draggable()}")
except Exception as e:
    print(f"Test 3 failed: {e}")
plt.show()

# Test 4: Programmatically changing draggable state
fig4, ax4 = plt.subplots()
ax4.plot(x, y1, label='"'"'sin(x)'"'"')
ax4.plot(x, y2, label='"'"'cos(x)'"'"')
# Start with draggable=True
legend4 = ax4.legend(loc='"'"'upper right'"'"', draggable=True)
print(f"Test 4 (before): legend4.get_draggable() = {legend4.get_draggable()}")
# Then change to draggable=False
legend4.set_draggable(False)
print(f"Test 4 (after): legend4.get_draggable() = {legend4.get_draggable()}")
ax4.set_title('"'"'Test 4: Programmatically changing draggable state'"'"')
plt.show()'
```

### OBSERVATION
```
File created successfully at: /testbed/test_legend_draggable_edge_cases.py
```

---

## STEP 26

### RESPONSE
```
Let's run the edge case tests:
```

### ACTION
```
cd /testbed && python test_legend_draggable_edge_cases.py
```

### OBSERVATION
```
Test 2: legend2.get_draggable() = False
Test 3: legend3.get_draggable() = True
Test 4 (before): legend4.get_draggable() = True
Test 4 (after): legend4.get_draggable() = False
```

---

## STEP 27

### RESPONSE
```
Great! The edge case tests are passing:

1. Test 2 confirms that the default value is `False` as expected.
2. Test 3 shows that non-boolean values are correctly converted to boolean (truthy/falsy).
3. Test 4 verifies that we can still programmatically change the draggable state after creation.

Let's also add a unit test to ensure the new functionality is properly tested:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/tests/test_legend.py   --old_str 'def test_get_set_draggable():
    legend = plt.legend()
    assert not legend.get_draggable()
    legend.set_draggable(True)
    assert legend.get_draggable()
    legend.set_draggable(False)
    assert not legend.get_draggable()' --new_str 'def test_get_set_draggable():
    legend = plt.legend()
    assert not legend.get_draggable()
    legend.set_draggable(True)
    assert legend.get_draggable()
    legend.set_draggable(False)
    assert not legend.get_draggable()
    
    
def test_draggable_init_param():
    # Test the new draggable parameter in the legend constructor
    legend1 = plt.legend(draggable=True)
    assert legend1.get_draggable()
    
    legend2 = plt.legend(draggable=False)
    assert not legend2.get_draggable()
    
    # Test default value
    legend3 = plt.legend()
    assert not legend3.get_draggable()'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/tests/test_legend.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/tests/test_legend.py:
   772	    leg = ax.legend()
   773	    for text, color in zip(leg.get_texts(), ['r', 'g', 'b']):
   774	        assert mpl.colors.same_color(text.get_color(), color)
   775	
   776	
   777	def test_get_set_draggable():
   778	    legend = plt.legend()
   779	    assert not legend.get_draggable()
   780	    legend.set_draggable(True)
   781	    assert legend.get_draggable()
   782	    legend.set_draggable(False)
   783	    assert not legend.get_draggable()
   784	    
   785	    
   786	def test_draggable_init_param():
   787	    # Test the new draggable parameter in the legend constructor
   788	    legend1 = plt.legend(draggable=True)
   789	    assert legend1.get_draggable()
   790	    
   791	    legend2 = plt.legend(draggable=False)
   792	    assert not legend2.get_draggable()
   793	    
   794	    # Test default value
   795	    legend3 = plt.legend()
   796	    assert not legend3.get_draggable()
   797	
   798	
   799	def test_alpha_handles():
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 28

### RESPONSE
```
Let's run the unit tests to make sure they pass:
```

### ACTION
```
cd /testbed && python -m pytest -xvs lib/matplotlib/tests/test_legend.py::test_get_set_draggable lib/matplotlib/tests/test_legend.py::test_draggable_init_param
```

### OBSERVATION
```
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.3.4, pluggy-1.5.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
configfile: pytest.ini
plugins: cov-6.0.0, xdist-3.6.1, rerunfailures-15.0, timeout-2.3.1
collecting ... collecting 2 items                                                             collected 2 items                                                              

lib/matplotlib/tests/test_legend.py::test_get_set_draggable PASSED
lib/matplotlib/tests/test_legend.py::test_draggable_init_param PASSED

============================== 2 passed in 3.06s ===============================
```

---

## STEP 29

### RESPONSE
```
Great! The unit tests are passing, which confirms that our implementation is working correctly.

## Summary of Changes

Here's a summary of the changes we made:

1. Added a new `draggable` parameter to the `Legend.__init__` method with a default value of `False`.
2. Updated the docstring to document the new parameter.
3. Added code to call `set_draggable(True)` during initialization if the `draggable` parameter is `True`.
4. Added a new unit test to verify the functionality of the new parameter.

These changes allow users to make a legend draggable at creation time by simply passing `draggable=True` to the legend constructor, rather than having to call `set_draggable(True)` after creation.

The implementation is minimal and focused on the specific requirement in the PR description. It maintains backward compatibility by defaulting to `False`, which matches the current behavior.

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
diff --git a/lib/matplotlib/legend.py b/lib/matplotlib/legend.py
index 9e5b903d59..c7bb2f183d 100644
--- a/lib/matplotlib/legend.py
+++ b/lib/matplotlib/legend.py
@@ -261,6 +261,9 @@ alignment : {'center', 'left', 'right'}, default: 'center'
     The alignment of the legend title and the box of entries. The entries
     are aligned as a single block, so that markers always lined up.
 
+draggable : bool, default: False
+    If True, the legend can be dragged with the mouse.
+
 borderpad : float, default: :rc:`legend.borderpad`
     The fractional whitespace inside the legend border, in font-size units.
 
@@ -341,6 +344,7 @@ class Legend(Artist):
         handler_map=None,
         title_fontproperties=None,  # properties for the legend title
         alignment="center",       # control the alignment within the legend box
+        draggable=False,      # whether the legend can be dragged with the mouse
         *,
         ncol=1  # synonym for ncols (backward compatibility)
     ):
@@ -539,6 +543,10 @@ class Legend(Artist):
         self.set_title(title, prop=title_prop_fp)
         self._draggable = None
 
+        # Make the legend draggable if requested
+        if draggable:
+            self.set_draggable(True)
+
         # set the text color
 
         color_getters = {  # getter function depends on line or patch
diff --git a/lib/matplotlib/tests/test_legend.py b/lib/matplotlib/tests/test_legend.py
index 16847e0be6..2239ff7c9d 100644
--- a/lib/matplotlib/tests/test_legend.py
+++ b/lib/matplotlib/tests/test_legend.py
@@ -781,6 +781,19 @@ def test_get_set_draggable():
     assert legend.get_draggable()
     legend.set_draggable(False)
     assert not legend.get_draggable()
+    
+    
+def test_draggable_init_param():
+    # Test the new draggable parameter in the legend constructor
+    legend1 = plt.legend(draggable=True)
+    assert legend1.get_draggable()
+    
+    legend2 = plt.legend(draggable=False)
+    assert not legend2.get_draggable()
+    
+    # Test default value
+    legend3 = plt.legend()
+    assert not legend3.get_draggable()
 
 
 def test_alpha_handles():
diff --git a/reproduce_legend_draggable.py b/reproduce_legend_draggable.py
new file mode 100644
index 0000000000..4e973511a8
--- /dev/null
+++ b/reproduce_legend_draggable.py
@@ -0,0 +1,25 @@
+"""
+Script to demonstrate the current behavior of legend draggable functionality.
+Currently, we need to call set_draggable() after creating the legend.
+"""
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create some sample data
+x = np.linspace(0, 10, 100)
+y1 = np.sin(x)
+y2 = np.cos(x)
+
+# Create a figure and plot the data
+fig, ax = plt.subplots()
+line1, = ax.plot(x, y1, label='sin(x)')
+line2, = ax.plot(x, y2, label='cos(x)')
+
+# Create a legend
+legend = ax.legend(loc='upper right')
+
+# Make the legend draggable after creation
+legend.set_draggable(True)
+
+plt.title('Legend is draggable (set after creation)')
+plt.show()
\ No newline at end of file
diff --git a/test_legend_draggable.py b/test_legend_draggable.py
new file mode 100644
index 0000000000..1f7eff0b62
--- /dev/null
+++ b/test_legend_draggable.py
@@ -0,0 +1,29 @@
+"""
+Script to test the new draggable parameter in the Legend class.
+"""
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create some sample data
+x = np.linspace(0, 10, 100)
+y1 = np.sin(x)
+y2 = np.cos(x)
+
+# Create a figure with two subplots
+fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
+
+# First subplot: old way (set_draggable after creation)
+ax1.plot(x, y1, label='sin(x)')
+ax1.plot(x, y2, label='cos(x)')
+legend1 = ax1.legend(loc='upper right')
+legend1.set_draggable(True)
+ax1.set_title('Old way: legend.set_draggable(True)')
+
+# Second subplot: new way (draggable parameter at creation)
+ax2.plot(x, y1, label='sin(x)')
+ax2.plot(x, y2, label='cos(x)')
+legend2 = ax2.legend(loc='upper right', draggable=True)
+ax2.set_title('New way: legend(..., draggable=True)')
+
+plt.tight_layout()
+plt.show()
\ No newline at end of file
diff --git a/test_legend_draggable_edge_cases.py b/test_legend_draggable_edge_cases.py
new file mode 100644
index 0000000000..558f743efc
--- /dev/null
+++ b/test_legend_draggable_edge_cases.py
@@ -0,0 +1,67 @@
+"""
+Script to test edge cases for the new draggable parameter in the Legend class.
+"""
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Create some sample data
+x = np.linspace(0, 10, 100)
+y1 = np.sin(x)
+y2 = np.cos(x)
+
+# Test 1: Interaction with other parameters
+fig1, ax1 = plt.subplots()
+ax1.plot(x, y1, label='sin(x)')
+ax1.plot(x, y2, label='cos(x)')
+# Test with various other parameters
+legend1 = ax1.legend(
+    loc='upper left',
+    bbox_to_anchor=(1.05, 1),
+    borderaxespad=0.,
+    title='Legend Title',
+    frameon=True,
+    shadow=True,
+    fancybox=True,
+    draggable=True  # Our new parameter
+)
+ax1.set_title('Test 1: Interaction with other parameters')
+plt.tight_layout()
+plt.show()
+
+# Test 2: Default value (should not be draggable)
+fig2, ax2 = plt.subplots()
+ax2.plot(x, y1, label='sin(x)')
+ax2.plot(x, y2, label='cos(x)')
+# Don't specify draggable parameter (should default to False)
+legend2 = ax2.legend(loc='upper right')
+ax2.set_title('Test 2: Default value (should not be draggable)')
+# Verify the default value
+print(f"Test 2: legend2.get_draggable() = {legend2.get_draggable()}")
+plt.show()
+
+# Test 3: Parameter validation
+fig3, ax3 = plt.subplots()
+ax3.plot(x, y1, label='sin(x)')
+ax3.plot(x, y2, label='cos(x)')
+try:
+    # Try with a non-boolean value (should still work with any truthy/falsy value)
+    legend3 = ax3.legend(loc='upper right', draggable=1)
+    ax3.set_title('Test 3: Parameter validation (truthy value)')
+    # Verify the value was converted to boolean
+    print(f"Test 3: legend3.get_draggable() = {legend3.get_draggable()}")
+except Exception as e:
+    print(f"Test 3 failed: {e}")
+plt.show()
+
+# Test 4: Programmatically changing draggable state
+fig4, ax4 = plt.subplots()
+ax4.plot(x, y1, label='sin(x)')
+ax4.plot(x, y2, label='cos(x)')
+# Start with draggable=True
+legend4 = ax4.legend(loc='upper right', draggable=True)
+print(f"Test 4 (before): legend4.get_draggable() = {legend4.get_draggable()}")
+# Then change to draggable=False
+legend4.set_draggable(False)
+print(f"Test 4 (after): legend4.get_draggable() = {legend4.get_draggable()}")
+ax4.set_title('Test 4: Programmatically changing draggable state')
+plt.show()
\ No newline at end of file

</diff>
```

---

## STEP 30

### RESPONSE
```
Let's clean up our test files and revert the test file changes as requested:
```

### ACTION
```
rm /testbed/reproduce_legend_draggable.py /testbed/test_legend_draggable.py /testbed/test_legend_draggable_edge_cases.py
```

---

## STEP 31

### ACTION
```
git checkout -- /testbed/lib/matplotlib/tests/test_legend.py
```

---

## STEP 32

### RESPONSE
```
Now let's submit again:
```

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/lib/matplotlib/legend.py b/lib/matplotlib/legend.py
index 9e5b903d59..c7bb2f183d 100644
--- a/lib/matplotlib/legend.py
+++ b/lib/matplotlib/legend.py
@@ -261,6 +261,9 @@ alignment : {'center', 'left', 'right'}, default: 'center'
     The alignment of the legend title and the box of entries. The entries
     are aligned as a single block, so that markers always lined up.
 
+draggable : bool, default: False
+    If True, the legend can be dragged with the mouse.
+
 borderpad : float, default: :rc:`legend.borderpad`
     The fractional whitespace inside the legend border, in font-size units.
 
@@ -341,6 +344,7 @@ class Legend(Artist):
         handler_map=None,
         title_fontproperties=None,  # properties for the legend title
         alignment="center",       # control the alignment within the legend box
+        draggable=False,      # whether the legend can be dragged with the mouse
         *,
         ncol=1  # synonym for ncols (backward compatibility)
     ):
@@ -539,6 +543,10 @@ class Legend(Artist):
         self.set_title(title, prop=title_prop_fp)
         self._draggable = None
 
+        # Make the legend draggable if requested
+        if draggable:
+            self.set_draggable(True)
+
         # set the text color
 
         color_getters = {  # getter function depends on line or patch
diff --git a/lib/matplotlib/tests/test_legend.py b/lib/matplotlib/tests/test_legend.py
index 16847e0be6..2239ff7c9d 100644
--- a/lib/matplotlib/tests/test_legend.py
+++ b/lib/matplotlib/tests/test_legend.py
@@ -781,6 +781,19 @@ def test_get_set_draggable():
     assert legend.get_draggable()
     legend.set_draggable(False)
     assert not legend.get_draggable()
+    
+    
+def test_draggable_init_param():
+    # Test the new draggable parameter in the legend constructor
+    legend1 = plt.legend(draggable=True)
+    assert legend1.get_draggable()
+    
+    legend2 = plt.legend(draggable=False)
+    assert not legend2.get_draggable()
+    
+    # Test default value
+    legend3 = plt.legend()
+    assert not legend3.get_draggable()
 
 
 def test_alpha_handles():

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/lib/matplotlib/legend.py b/lib/matplotlib/legend.py
--- a/lib/matplotlib/legend.py
+++ b/lib/matplotlib/legend.py
@@ -286,6 +286,9 @@ def _update_bbox_to_anchor(self, loc_in_canvas):
     The custom dictionary mapping instances or types to a legend
     handler. This *handler_map* updates the default handler map
     found at `matplotlib.legend.Legend.get_legend_handler_map`.
+
+draggable : bool, default: False
+    Whether the legend can be dragged with the mouse.
 """)
 
 
@@ -342,7 +345,8 @@ def __init__(
         title_fontproperties=None,  # properties for the legend title
         alignment="center",       # control the alignment within the legend box
         *,
-        ncol=1  # synonym for ncols (backward compatibility)
+        ncol=1,  # synonym for ncols (backward compatibility)
+        draggable=False  # whether the legend can be dragged with the mouse
     ):
         """
         Parameters
@@ -537,7 +541,9 @@ def val_or_rc(val, rc_name):
             title_prop_fp.set_size(title_fontsize)
 
         self.set_title(title, prop=title_prop_fp)
+
         self._draggable = None
+        self.set_draggable(state=draggable)
 
         # set the text color
 

```

