# TRAJECTORY ANALYSIS

## Instance ID: matplotlib__matplotlib-23964

## Problem Statement
```
[Bug]: Text label with empty line causes a "TypeError: cannot unpack non-iterable NoneType object" in PostScript backend
### Bug summary

When saving a figure with the PostScript backend, a
> TypeError: cannot unpack non-iterable NoneType object

happens if the figure contains a multi-line text label with an empty line (see example).

### Code for reproduction

```python
from matplotlib.figure import Figure

figure = Figure()
ax = figure.add_subplot(111)
# ax.set_title('\nLower title')  # this would cause an error as well
ax.annotate(text='\nLower label', xy=(0, 0))
figure.savefig('figure.eps')
```


### Actual outcome

$ ./venv/Scripts/python save_ps.py
Traceback (most recent call last):
  File "C:\temp\matplotlib_save_ps\save_ps.py", line 7, in <module>
    figure.savefig('figure.eps')
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\figure.py", line 3272, in savefig
    self.canvas.print_figure(fname, **kwargs)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\backend_bases.py", line 2338, in print_figure
    result = print_method(
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\backend_bases.py", line 2204, in <lambda>
    print_method = functools.wraps(meth)(lambda *args, **kwargs: meth(
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\_api\deprecation.py", line 410, in wrapper
    return func(*inner_args, **inner_kwargs)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\backends\backend_ps.py", line 869, in _print_ps
    printer(fmt, outfile, dpi=dpi, dsc_comments=dsc_comments,
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\backends\backend_ps.py", line 927, in _print_figure
    self.figure.draw(renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\artist.py", line 74, in draw_wrapper
    result = draw(artist, renderer, *args, **kwargs)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\figure.py", line 3069, in draw
    mimage._draw_list_compositing_images(
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\image.py", line 131, in _draw_list_compositing_images
    a.draw(renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\axes\_base.py", line 3106, in draw
    mimage._draw_list_compositing_images(
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\image.py", line 131, in _draw_list_compositing_images
    a.draw(renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\text.py", line 1995, in draw
    Text.draw(self, renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\text.py", line 736, in draw
    textrenderer.draw_text(gc, x, y, clean_line,
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\backends\backend_ps.py", line 248, in wrapper
    return meth(self, *args, **kwargs)
  File "C:\temp\matplotlib_save_ps\venv\lib\site-packages\matplotlib\backends\backend_ps.py", line 673, in draw_text
    for ps_name, xs_names in stream:
TypeError: cannot unpack non-iterable NoneType object


### Expected outcome

The figure can be saved as `figure.eps` without error.

### Additional information

- seems to happen if a text label or title contains a linebreak with an empty line
- works without error for other backends such as PNG, PDF, SVG, Qt
- works with matplotlib<=3.5.3
- adding `if curr_stream:` before line 669 of `backend_ps.py` seems to fix the bug 

### Operating system

Windows

### Matplotlib Version

3.6.0

### Matplotlib Backend

_No response_

### Python version

3.9.13

### Jupyter version

_No response_

### Installation

pip

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to fix the bug described in the PR description. Let me explore the repository structure first to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "backend_ps.py" | grep -v "__pycache__" | grep -v "tests"
```

### OBSERVATION
```
/testbed/lib/matplotlib/backends/backend_ps.py
```

---

## STEP 2

### RESPONSE
```
Great, I found the PostScript backend file. Let's examine the relevant code in this file, particularly around line 673 where the error occurs according to the stack trace.
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backends/backend_ps.py --view_range 665 680
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backends/backend_ps.py:
   665	                curr_stream[1].append(
   666	                    (item.x, item.ft_object.get_glyph_name(item.glyph_idx))
   667	                )
   668	            # append the last entry
   669	            stream.append(curr_stream)
   670	
   671	        self.set_color(*gc.get_rgb())
   672	
   673	        for ps_name, xs_names in stream:
   674	            self.set_font(ps_name, prop.get_size_in_points(), False)
   675	            thetext = "\n".join(f"{x:g} 0 m /{name:s} glyphshow"
   676	                                for x, name in xs_names)
   677	            self._pswriter.write(f"""\
   678	gsave
   679	{self._get_clip_cmd(gc)}
   680	{x:g} {y:g} translate
```

---

## STEP 3

### RESPONSE
```
Let's look at the context of this function to understand it better:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backends/backend_ps.py --view_range 640 690
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backends/backend_ps.py:
   640	                except KeyError:
   641	                    name = 'question'
   642	                    width = font.get_width_char('?')
   643	                kern = font.get_kern_dist_from_name(last_name, name)
   644	                last_name = name
   645	                thisx += kern * scale
   646	                xs_names.append((thisx, name))
   647	                thisx += width * scale
   648	            ps_name = (font.postscript_name
   649	                       .encode("ascii", "replace").decode("ascii"))
   650	            stream.append((ps_name, xs_names))
   651	
   652	        else:
   653	            font = self._get_font_ttf(prop)
   654	            self._character_tracker.track(font, s)
   655	            stream = []
   656	            prev_font = curr_stream = None
   657	            for item in _text_helpers.layout(s, font):
   658	                ps_name = (item.ft_object.postscript_name
   659	                           .encode("ascii", "replace").decode("ascii"))
   660	                if item.ft_object is not prev_font:
   661	                    if curr_stream:
   662	                        stream.append(curr_stream)
   663	                    prev_font = item.ft_object
   664	                    curr_stream = [ps_name, []]
   665	                curr_stream[1].append(
   666	                    (item.x, item.ft_object.get_glyph_name(item.glyph_idx))
   667	                )
   668	            # append the last entry
   669	            stream.append(curr_stream)
   670	
   671	        self.set_color(*gc.get_rgb())
   672	
   673	        for ps_name, xs_names in stream:
   674	            self.set_font(ps_name, prop.get_size_in_points(), False)
   675	            thetext = "\n".join(f"{x:g} 0 m /{name:s} glyphshow"
   676	                                for x, name in xs_names)
   677	            self._pswriter.write(f"""\
   678	gsave
   679	{self._get_clip_cmd(gc)}
   680	{x:g} {y:g} translate
   681	{angle:g} rotate
   682	{thetext}
   683	grestore
   684	""")
   685	
   686	    @_log_if_debug_on
   687	    def draw_mathtext(self, gc, x, y, s, prop, angle):
   688	        """Draw the math text using matplotlib.mathtext."""
   689	        width, height, descent, glyphs, rects = \
   690	            self._text2path.mathtext_parser.parse(s, 72, prop)
```

---

## STEP 4

### RESPONSE
```
Now I understand the issue. Let's look at the full `draw_text` method to get a complete picture:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backends/backend_ps.py --view_range 600 690
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backends/backend_ps.py:
   600	
   601	        # Stick to the bottom alignment.
   602	        pos = _nums_to_str(x, y-bl)
   603	        self.psfrag.append(
   604	            r'\psfrag{%s}[bl][bl][1][%f]{\fontsize{%f}{%f}%s}' % (
   605	                thetext, angle, fontsize, fontsize*1.25, tex))
   606	
   607	        self._pswriter.write(f"""\
   608	gsave
   609	{pos} moveto
   610	({thetext})
   611	show
   612	grestore
   613	""")
   614	        self.textcnt += 1
   615	
   616	    @_log_if_debug_on
   617	    def draw_text(self, gc, x, y, s, prop, angle, ismath=False, mtext=None):
   618	        # docstring inherited
   619	
   620	        if self._is_transparent(gc.get_rgb()):
   621	            return  # Special handling for fully transparent.
   622	
   623	        if ismath == 'TeX':
   624	            return self.draw_tex(gc, x, y, s, prop, angle)
   625	
   626	        if ismath:
   627	            return self.draw_mathtext(gc, x, y, s, prop, angle)
   628	
   629	        if mpl.rcParams['ps.useafm']:
   630	            font = self._get_font_afm(prop)
   631	            scale = 0.001 * prop.get_size_in_points()
   632	            stream = []
   633	            thisx = 0
   634	            last_name = None  # kerns returns 0 for None.
   635	            xs_names = []
   636	            for c in s:
   637	                name = uni2type1.get(ord(c), f"uni{ord(c):04X}")
   638	                try:
   639	                    width = font.get_width_from_char_name(name)
   640	                except KeyError:
   641	                    name = 'question'
   642	                    width = font.get_width_char('?')
   643	                kern = font.get_kern_dist_from_name(last_name, name)
   644	                last_name = name
   645	                thisx += kern * scale
   646	                xs_names.append((thisx, name))
   647	                thisx += width * scale
   648	            ps_name = (font.postscript_name
   649	                       .encode("ascii", "replace").decode("ascii"))
   650	            stream.append((ps_name, xs_names))
   651	
   652	        else:
   653	            font = self._get_font_ttf(prop)
   654	            self._character_tracker.track(font, s)
   655	            stream = []
   656	            prev_font = curr_stream = None
   657	            for item in _text_helpers.layout(s, font):
   658	                ps_name = (item.ft_object.postscript_name
   659	                           .encode("ascii", "replace").decode("ascii"))
   660	                if item.ft_object is not prev_font:
   661	                    if curr_stream:
   662	                        stream.append(curr_stream)
   663	                    prev_font = item.ft_object
   664	                    curr_stream = [ps_name, []]
   665	                curr_stream[1].append(
   666	                    (item.x, item.ft_object.get_glyph_name(item.glyph_idx))
   667	                )
   668	            # append the last entry
   669	            stream.append(curr_stream)
   670	
   671	        self.set_color(*gc.get_rgb())
   672	
   673	        for ps_name, xs_names in stream:
   674	            self.set_font(ps_name, prop.get_size_in_points(), False)
   675	            thetext = "\n".join(f"{x:g} 0 m /{name:s} glyphshow"
   676	                                for x, name in xs_names)
   677	            self._pswriter.write(f"""\
   678	gsave
   679	{self._get_clip_cmd(gc)}
   680	{x:g} {y:g} translate
   681	{angle:g} rotate
   682	{thetext}
   683	grestore
   684	""")
   685	
   686	    @_log_if_debug_on
   687	    def draw_mathtext(self, gc, x, y, s, prop, angle):
   688	        """Draw the math text using matplotlib.mathtext."""
   689	        width, height, descent, glyphs, rects = \
   690	            self._text2path.mathtext_parser.parse(s, 72, prop)
```

---

## STEP 5

### RESPONSE
```
Let's also look at the `_text_helpers.layout` function to understand what it returns when there's an empty line:
```

### ACTION
```
find /testbed -name "_text_helpers.py" | grep -v "__pycache__" | grep -v "tests"
```

### OBSERVATION
```
/testbed/lib/matplotlib/_text_helpers.py
```

---

## STEP 6

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/_text_helpers.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/_text_helpers.py:
     1	"""
     2	Low-level text helper utilities.
     3	"""
     4	
     5	import dataclasses
     6	
     7	from . import _api
     8	from .ft2font import KERNING_DEFAULT, LOAD_NO_HINTING
     9	
    10	
    11	LayoutItem = dataclasses.make_dataclass(
    12	    "LayoutItem", ["ft_object", "char", "glyph_idx", "x", "prev_kern"])
    13	
    14	
    15	def warn_on_missing_glyph(codepoint):
    16	    _api.warn_external(
    17	        "Glyph {} ({}) missing from current font.".format(
    18	            codepoint,
    19	            chr(codepoint).encode("ascii", "namereplace").decode("ascii")))
    20	    block = ("Hebrew" if 0x0590 <= codepoint <= 0x05ff else
    21	             "Arabic" if 0x0600 <= codepoint <= 0x06ff else
    22	             "Devanagari" if 0x0900 <= codepoint <= 0x097f else
    23	             "Bengali" if 0x0980 <= codepoint <= 0x09ff else
    24	             "Gurmukhi" if 0x0a00 <= codepoint <= 0x0a7f else
    25	             "Gujarati" if 0x0a80 <= codepoint <= 0x0aff else
    26	             "Oriya" if 0x0b00 <= codepoint <= 0x0b7f else
    27	             "Tamil" if 0x0b80 <= codepoint <= 0x0bff else
    28	             "Telugu" if 0x0c00 <= codepoint <= 0x0c7f else
    29	             "Kannada" if 0x0c80 <= codepoint <= 0x0cff else
    30	             "Malayalam" if 0x0d00 <= codepoint <= 0x0d7f else
    31	             "Sinhala" if 0x0d80 <= codepoint <= 0x0dff else
    32	             None)
    33	    if block:
    34	        _api.warn_external(
    35	            f"Matplotlib currently does not support {block} natively.")
    36	
    37	
    38	def layout(string, font, *, kern_mode=KERNING_DEFAULT):
    39	    """
    40	    Render *string* with *font*.  For each character in *string*, yield a
    41	    (glyph-index, x-position) pair.  When such a pair is yielded, the font's
    42	    glyph is set to the corresponding character.
    43	
    44	    Parameters
    45	    ----------
    46	    string : str
    47	        The string to be rendered.
    48	    font : FT2Font
    49	        The font.
    50	    kern_mode : int
    51	        A FreeType kerning mode.
    52	
    53	    Yields
    54	    ------
    55	    glyph_index : int
    56	    x_position : float
    57	    """
    58	    x = 0
    59	    prev_glyph_idx = None
    60	    char_to_font = font._get_fontmap(string)
    61	    base_font = font
    62	    for char in string:
    63	        # This has done the fallback logic
    64	        font = char_to_font.get(char, base_font)
    65	        glyph_idx = font.get_char_index(ord(char))
    66	        kern = (
    67	            base_font.get_kerning(prev_glyph_idx, glyph_idx, kern_mode) / 64
    68	            if prev_glyph_idx is not None else 0.
    69	        )
    70	        x += kern
    71	        glyph = font.load_glyph(glyph_idx, flags=LOAD_NO_HINTING)
    72	        yield LayoutItem(font, char, glyph_idx, x, kern)
    73	        x += glyph.linearHoriAdvance / 65536
    74	        prev_glyph_idx = glyph_idx
    75
```

---

## STEP 7

### RESPONSE
```
Based on my analysis, I've identified the issue and the necessary change to fix the bug:

The problem occurs in `/testbed/lib/matplotlib/backends/backend_ps.py` around line 669-673. When a text label contains an empty line, the `_text_helpers.layout()` function might return an empty iterator for that line, which means `curr_stream` could be `None` when it's appended to the `stream` list. Later, when the code tries to unpack `ps_name, xs_names` from each item in the stream, it encounters a `None` value which causes the TypeError.

The fix would be to add a check before appending `curr_stream` to `stream` at line 669, as suggested in the PR description:

```python
# append the last entry
if curr_stream:
    stream.append(curr_stream)
```

This change would prevent `None` values from being added to the stream list, which would fix the TypeError when unpacking values in the loop at line 673.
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

### RESPONSE
```
I've identified the necessary change to fix the bug described in the PR. The issue is in `/testbed/lib/matplotlib/backends/backend_ps.py` around line 669. When a text label contains an empty line, `curr_stream` can be `None`, and it's being appended to the `stream` list without checking. Later, when the code tries to unpack values from the stream list, it encounters a `None` value which causes the TypeError.

The fix is to add a check before appending `curr_stream` to `stream` at line 669:
```python
# append the last entry
if curr_stream:
    stream.append(curr_stream)
```

This matches the suggestion in the PR description and will prevent the TypeError by ensuring no `None` values are added to the stream list.
```

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/lib/matplotlib/backends/backend_ps.py b/lib/matplotlib/backends/backend_ps.py
--- a/lib/matplotlib/backends/backend_ps.py
+++ b/lib/matplotlib/backends/backend_ps.py
@@ -665,8 +665,9 @@ def draw_text(self, gc, x, y, s, prop, angle, ismath=False, mtext=None):
                 curr_stream[1].append(
                     (item.x, item.ft_object.get_glyph_name(item.glyph_idx))
                 )
-            # append the last entry
-            stream.append(curr_stream)
+            # append the last entry if exists
+            if curr_stream:
+                stream.append(curr_stream)
 
         self.set_color(*gc.get_rgb())
 

```

