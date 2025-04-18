# TRAJECTORY ANALYSIS

## Instance ID: matplotlib__matplotlib-23476

## Problem Statement
```
[Bug]: DPI of a figure is doubled after unpickling on M1 Mac
### Bug summary

When a figure is unpickled, it's dpi is doubled. This behaviour happens every time and if done in a loop it can cause an `OverflowError`.

### Code for reproduction

```python
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pickle
import platform

print(matplotlib.get_backend())
print('Matplotlib ver:', matplotlib.__version__)
print('Platform:', platform.platform())
print('System:', platform.system())
print('Release:', platform.release())
print('Python ver:', platform.python_version())


def dump_load_get_dpi(fig):
    with open('sinus.pickle','wb') as file:
        pickle.dump(fig, file)

    with open('sinus.pickle', 'rb') as blob:
        fig2 = pickle.load(blob)
    return fig2, fig2.dpi


def run():
    fig = plt.figure()
    x = np.linspace(0,2*np.pi)
    y = np.sin(x)

    for i in range(32):
        print(f'{i}: {fig.dpi}')
        fig, dpi = dump_load_get_dpi(fig)


if __name__ == '__main__':
    run()
```


### Actual outcome

```
MacOSX
Matplotlib ver: 3.5.2
Platform: macOS-12.4-arm64-arm-64bit
System: Darwin
Release: 21.5.0
Python ver: 3.9.12
0: 200.0
1: 400.0
2: 800.0
3: 1600.0
4: 3200.0
5: 6400.0
6: 12800.0
7: 25600.0
8: 51200.0
9: 102400.0
10: 204800.0
11: 409600.0
12: 819200.0
13: 1638400.0
14: 3276800.0
15: 6553600.0
16: 13107200.0
17: 26214400.0
18: 52428800.0
19: 104857600.0
20: 209715200.0
21: 419430400.0
Traceback (most recent call last):
  File "/Users/wsykala/projects/matplotlib/example.py", line 34, in <module>
    run()
  File "/Users/wsykala/projects/matplotlib/example.py", line 30, in run
    fig, dpi = dump_load_get_dpi(fig)
  File "/Users/wsykala/projects/matplotlib/example.py", line 20, in dump_load_get_dpi
    fig2 = pickle.load(blob)
  File "/Users/wsykala/miniconda3/envs/playground/lib/python3.9/site-packages/matplotlib/figure.py", line 2911, in __setstate__
    mgr = plt._backend_mod.new_figure_manager_given_figure(num, self)
  File "/Users/wsykala/miniconda3/envs/playground/lib/python3.9/site-packages/matplotlib/backend_bases.py", line 3499, in new_figure_manager_given_figure
    canvas = cls.FigureCanvas(figure)
  File "/Users/wsykala/miniconda3/envs/playground/lib/python3.9/site-packages/matplotlib/backends/backend_macosx.py", line 32, in __init__
    _macosx.FigureCanvas.__init__(self, width, height)
OverflowError: signed integer is greater than maximum
```

### Expected outcome

```
MacOSX
Matplotlib ver: 3.5.2
Platform: macOS-12.4-arm64-arm-64bit
System: Darwin
Release: 21.5.0
Python ver: 3.9.12
0: 200.0
1: 200.0
2: 200.0
3: 200.0
4: 200.0
5: 200.0
6: 200.0
7: 200.0
8: 200.0
9: 200.0
10: 200.0
11: 200.0
12: 200.0
13: 200.0
14: 200.0
15: 200.0
16: 200.0
17: 200.0
18: 200.0
19: 200.0
20: 200.0
21: 200.0
22: 200.0
```

### Additional information

This seems to happen only on M1 MacBooks and the version of python doesn't matter.

### Operating system

OS/X

### Matplotlib Version

3.5.2

### Matplotlib Backend

MacOSX

### Python version

3.9.12

### Jupyter version

_No response_

### Installation

pip

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to fix the bug described in the PR description. Let's start by exploring the repository structure to understand the codebase better.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let's try a broader search to find Python files:
```

### ACTION
```
find /testbed -type f -name "*.py" | sort
```

### OBSERVATION
```
/testbed/.eggs/setuptools_scm_git_archive-1.4.1-py3.11.egg/setuptools_scm_git_archive/__init__.py
/testbed/build/freetype-2.6.1/builds/mac/ascii2mpw.py
/testbed/build/freetype-2.6.1/src/tools/chktrcmp.py
/testbed/build/freetype-2.6.1/src/tools/cordic.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/content.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/docbeauty.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/docmaker.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/formatter.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/sources.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/tohtml.py
/testbed/build/freetype-2.6.1/src/tools/docmaker/utils.py
/testbed/build/freetype-2.6.1/src/tools/glnames.py
/testbed/ci/check_wheel_licenses.py
/testbed/doc/conf.py
/testbed/doc/sphinxext/__init__.py
/testbed/doc/sphinxext/custom_roles.py
/testbed/doc/sphinxext/gallery_order.py
/testbed/doc/sphinxext/github.py
/testbed/doc/sphinxext/math_symbol_table.py
/testbed/doc/sphinxext/missing_references.py
/testbed/doc/sphinxext/mock_gui_toolkits.py
/testbed/doc/sphinxext/redirect_from.py
/testbed/doc/sphinxext/skip_deprecated.py
/testbed/doc/users/generate_credits.py
/testbed/examples/animation/animate_decay.py
/testbed/examples/animation/animated_histogram.py
/testbed/examples/animation/animation_demo.py
/testbed/examples/animation/bayes_update.py
/testbed/examples/animation/double_pendulum.py
/testbed/examples/animation/dynamic_image.py
/testbed/examples/animation/frame_grabbing_sgskip.py
/testbed/examples/animation/pause_resume.py
/testbed/examples/animation/rain.py
/testbed/examples/animation/random_walk.py
/testbed/examples/animation/simple_anim.py
/testbed/examples/animation/strip_chart.py
/testbed/examples/animation/unchained.py
/testbed/examples/axes_grid1/demo_anchored_direction_arrows.py
/testbed/examples/axes_grid1/demo_axes_divider.py
/testbed/examples/axes_grid1/demo_axes_grid.py
/testbed/examples/axes_grid1/demo_axes_grid2.py
/testbed/examples/axes_grid1/demo_axes_hbox_divider.py
/testbed/examples/axes_grid1/demo_axes_rgb.py
/testbed/examples/axes_grid1/demo_colorbar_of_inset_axes.py
/testbed/examples/axes_grid1/demo_colorbar_with_axes_divider.py
/testbed/examples/axes_grid1/demo_colorbar_with_inset_locator.py
/testbed/examples/axes_grid1/demo_edge_colorbar.py
/testbed/examples/axes_grid1/demo_fixed_size_axes.py
/testbed/examples/axes_grid1/demo_imagegrid_aspect.py
/testbed/examples/axes_grid1/inset_locator_demo.py
/testbed/examples/axes_grid1/inset_locator_demo2.py
/testbed/examples/axes_grid1/make_room_for_ylabel_using_axesgrid.py
/testbed/examples/axes_grid1/parasite_simple.py
/testbed/examples/axes_grid1/parasite_simple2.py
/testbed/examples/axes_grid1/scatter_hist_locatable_axes.py
/testbed/examples/axes_grid1/simple_anchored_artists.py
/testbed/examples/axes_grid1/simple_axes_divider1.py
/testbed/examples/axes_grid1/simple_axes_divider3.py
/testbed/examples/axes_grid1/simple_axesgrid.py
/testbed/examples/axes_grid1/simple_axesgrid2.py
/testbed/examples/axes_grid1/simple_axisline4.py
/testbed/examples/axes_grid1/simple_colorbar.py
/testbed/examples/axisartist/axis_direction.py
/testbed/examples/axisartist/demo_axis_direction.py
/testbed/examples/axisartist/demo_axisline_style.py
/testbed/examples/axisartist/demo_curvelinear_grid.py
/testbed/examples/axisartist/demo_curvelinear_grid2.py
/testbed/examples/axisartist/demo_floating_axes.py
/testbed/examples/axisartist/demo_floating_axis.py
/testbed/examples/axisartist/demo_parasite_axes.py
/testbed/examples/axisartist/demo_parasite_axes2.py
/testbed/examples/axisartist/demo_ticklabel_alignment.py
/testbed/examples/axisartist/demo_ticklabel_direction.py
/testbed/examples/axisartist/simple_axis_direction01.py
/testbed/examples/axisartist/simple_axis_direction03.py
/testbed/examples/axisartist/simple_axis_pad.py
/testbed/examples/axisartist/simple_axisartist1.py
/testbed/examples/axisartist/simple_axisline.py
/testbed/examples/axisartist/simple_axisline3.py
/testbed/examples/color/color_by_yvalue.py
/testbed/examples/color/color_cycle_default.py
/testbed/examples/color/color_demo.py
/testbed/examples/color/colorbar_basics.py
/testbed/examples/color/colormap_reference.py
/testbed/examples/color/custom_cmap.py
/testbed/examples/color/named_colors.py
/testbed/examples/event_handling/close_event.py
/testbed/examples/event_handling/coords_demo.py
/testbed/examples/event_handling/cursor_demo.py
/testbed/examples/event_handling/data_browser.py
/testbed/examples/event_handling/figure_axes_enter_leave.py
/testbed/examples/event_handling/ginput_manual_clabel_sgskip.py
/testbed/examples/event_handling/image_slices_viewer.py
/testbed/examples/event_handling/keypress_demo.py
/testbed/examples/event_handling/lasso_demo.py
/testbed/examples/event_handling/legend_picking.py
/testbed/examples/event_handling/looking_glass.py
/testbed/examples/event_handling/path_editor.py
/testbed/examples/event_handling/pick_event_demo.py
/testbed/examples/event_handling/pick_event_demo2.py
/testbed/examples/event_handling/poly_editor.py
/testbed/examples/event_handling/pong_sgskip.py
/testbed/examples/event_handling/resample.py
/testbed/examples/event_handling/timers.py
/testbed/examples/event_handling/trifinder_event_demo.py
/testbed/examples/event_handling/viewlims.py
/testbed/examples/event_handling/zoom_window.py
/testbed/examples/images_contours_and_fields/affine_image.py
/testbed/examples/images_contours_and_fields/barb_demo.py
/testbed/examples/images_contours_and_fields/barcode_demo.py
/testbed/examples/images_contours_and_fields/colormap_interactive_adjustment.py
/testbed/examples/images_contours_and_fields/colormap_normalizations.py
/testbed/examples/images_contours_and_fields/colormap_normalizations_symlognorm.py
/testbed/examples/images_contours_and_fields/contour_corner_mask.py
/testbed/examples/images_contours_and_fields/contour_demo.py
/testbed/examples/images_contours_and_fields/contour_image.py
/testbed/examples/images_contours_and_fields/contour_label_demo.py
/testbed/examples/images_contours_and_fields/contourf_demo.py
/testbed/examples/images_contours_and_fields/contourf_hatching.py
/testbed/examples/images_contours_and_fields/contourf_log.py
/testbed/examples/images_contours_and_fields/contours_in_optimization_demo.py
/testbed/examples/images_contours_and_fields/demo_bboximage.py
/testbed/examples/images_contours_and_fields/figimage_demo.py
/testbed/examples/images_contours_and_fields/image_annotated_heatmap.py
/testbed/examples/images_contours_and_fields/image_antialiasing.py
/testbed/examples/images_contours_and_fields/image_clip_path.py
/testbed/examples/images_contours_and_fields/image_demo.py
/testbed/examples/images_contours_and_fields/image_masked.py
/testbed/examples/images_contours_and_fields/image_nonuniform.py
/testbed/examples/images_contours_and_fields/image_transparency_blend.py
/testbed/examples/images_contours_and_fields/image_zcoord.py
/testbed/examples/images_contours_and_fields/interpolation_methods.py
/testbed/examples/images_contours_and_fields/irregulardatagrid.py
/testbed/examples/images_contours_and_fields/layer_images.py
/testbed/examples/images_contours_and_fields/matshow.py
/testbed/examples/images_contours_and_fields/multi_image.py
/testbed/examples/images_contours_and_fields/pcolor_demo.py
/testbed/examples/images_contours_and_fields/pcolormesh_grids.py
/testbed/examples/images_contours_and_fields/pcolormesh_levels.py
/testbed/examples/images_contours_and_fields/plot_streamplot.py
/testbed/examples/images_contours_and_fields/quadmesh_demo.py
/testbed/examples/images_contours_and_fields/quiver_demo.py
/testbed/examples/images_contours_and_fields/quiver_simple_demo.py
/testbed/examples/images_contours_and_fields/shading_example.py
/testbed/examples/images_contours_and_fields/specgram_demo.py
/testbed/examples/images_contours_and_fields/spy_demos.py
/testbed/examples/images_contours_and_fields/tricontour_demo.py
/testbed/examples/images_contours_and_fields/tricontour_smooth_delaunay.py
/testbed/examples/images_contours_and_fields/tricontour_smooth_user.py
/testbed/examples/images_contours_and_fields/trigradient_demo.py
/testbed/examples/images_contours_and_fields/triinterp_demo.py
/testbed/examples/images_contours_and_fields/tripcolor_demo.py
/testbed/examples/images_contours_and_fields/triplot_demo.py
/testbed/examples/images_contours_and_fields/watermark_image.py
/testbed/examples/lines_bars_and_markers/bar_label_demo.py
/testbed/examples/lines_bars_and_markers/bar_stacked.py
/testbed/examples/lines_bars_and_markers/barchart.py
/testbed/examples/lines_bars_and_markers/barh.py
/testbed/examples/lines_bars_and_markers/broken_barh.py
/testbed/examples/lines_bars_and_markers/capstyle.py
/testbed/examples/lines_bars_and_markers/categorical_variables.py
/testbed/examples/lines_bars_and_markers/cohere.py
/testbed/examples/lines_bars_and_markers/csd_demo.py
/testbed/examples/lines_bars_and_markers/curve_error_band.py
/testbed/examples/lines_bars_and_markers/errorbar_limits_simple.py
/testbed/examples/lines_bars_and_markers/errorbar_subsample.py
/testbed/examples/lines_bars_and_markers/eventcollection_demo.py
/testbed/examples/lines_bars_and_markers/eventplot_demo.py
/testbed/examples/lines_bars_and_markers/fill.py
/testbed/examples/lines_bars_and_markers/fill_between_alpha.py
/testbed/examples/lines_bars_and_markers/fill_between_demo.py
/testbed/examples/lines_bars_and_markers/fill_betweenx_demo.py
/testbed/examples/lines_bars_and_markers/filled_step.py
/testbed/examples/lines_bars_and_markers/gradient_bar.py
/testbed/examples/lines_bars_and_markers/hat_graph.py
/testbed/examples/lines_bars_and_markers/horizontal_barchart_distribution.py
/testbed/examples/lines_bars_and_markers/joinstyle.py
/testbed/examples/lines_bars_and_markers/line_demo_dash_control.py
/testbed/examples/lines_bars_and_markers/lines_with_ticks_demo.py
/testbed/examples/lines_bars_and_markers/linestyles.py
/testbed/examples/lines_bars_and_markers/marker_reference.py
/testbed/examples/lines_bars_and_markers/markevery_demo.py
/testbed/examples/lines_bars_and_markers/masked_demo.py
/testbed/examples/lines_bars_and_markers/multicolored_line.py
/testbed/examples/lines_bars_and_markers/multivariate_marker_plot.py
/testbed/examples/lines_bars_and_markers/psd_demo.py
/testbed/examples/lines_bars_and_markers/scatter_custom_symbol.py
/testbed/examples/lines_bars_and_markers/scatter_demo2.py
/testbed/examples/lines_bars_and_markers/scatter_hist.py
/testbed/examples/lines_bars_and_markers/scatter_masked.py
/testbed/examples/lines_bars_and_markers/scatter_star_poly.py
/testbed/examples/lines_bars_and_markers/scatter_with_legend.py
/testbed/examples/lines_bars_and_markers/simple_plot.py
/testbed/examples/lines_bars_and_markers/span_regions.py
/testbed/examples/lines_bars_and_markers/spectrum_demo.py
/testbed/examples/lines_bars_and_markers/stackplot_demo.py
/testbed/examples/lines_bars_and_markers/stairs_demo.py
/testbed/examples/lines_bars_and_markers/stem_plot.py
/testbed/examples/lines_bars_and_markers/step_demo.py
/testbed/examples/lines_bars_and_markers/timeline.py
/testbed/examples/lines_bars_and_markers/vline_hline_demo.py
/testbed/examples/lines_bars_and_markers/xcorr_acorr_demo.py
/testbed/examples/misc/anchored_artists.py
/testbed/examples/misc/bbox_intersect.py
/testbed/examples/misc/contour_manual.py
/testbed/examples/misc/coords_report.py
/testbed/examples/misc/custom_projection.py
/testbed/examples/misc/customize_rc.py
/testbed/examples/misc/demo_agg_filter.py
/testbed/examples/misc/demo_ribbon_box.py
/testbed/examples/misc/fill_spiral.py
/testbed/examples/misc/findobj_demo.py
/testbed/examples/misc/font_indexing.py
/testbed/examples/misc/ftface_props.py
/testbed/examples/misc/histogram_path.py
/testbed/examples/misc/hyperlinks_sgskip.py
/testbed/examples/misc/image_thumbnail_sgskip.py
/testbed/examples/misc/keyword_plotting.py
/testbed/examples/misc/logos2.py
/testbed/examples/misc/multipage_pdf.py
/testbed/examples/misc/multiprocess_sgskip.py
/testbed/examples/misc/packed_bubbles.py
/testbed/examples/misc/patheffect_demo.py
/testbed/examples/misc/print_stdout_sgskip.py
/testbed/examples/misc/pythonic_matplotlib.py
/testbed/examples/misc/rasterization_demo.py
/testbed/examples/misc/set_and_get.py
/testbed/examples/misc/svg_filter_line.py
/testbed/examples/misc/svg_filter_pie.py
/testbed/examples/misc/table_demo.py
/testbed/examples/misc/tickedstroke_demo.py
/testbed/examples/misc/transoffset.py
/testbed/examples/misc/zorder_demo.py
/testbed/examples/mplot3d/2dcollections3d.py
/testbed/examples/mplot3d/3d_bars.py
/testbed/examples/mplot3d/bars3d.py
/testbed/examples/mplot3d/box3d.py
/testbed/examples/mplot3d/contour3d.py
/testbed/examples/mplot3d/contour3d_2.py
/testbed/examples/mplot3d/contour3d_3.py
/testbed/examples/mplot3d/contourf3d.py
/testbed/examples/mplot3d/contourf3d_2.py
/testbed/examples/mplot3d/custom_shaded_3d_surface.py
/testbed/examples/mplot3d/errorbar3d.py
/testbed/examples/mplot3d/hist3d.py
/testbed/examples/mplot3d/lines3d.py
/testbed/examples/mplot3d/lorenz_attractor.py
/testbed/examples/mplot3d/mixed_subplots.py
/testbed/examples/mplot3d/offset.py
/testbed/examples/mplot3d/pathpatch3d.py
/testbed/examples/mplot3d/polys3d.py
/testbed/examples/mplot3d/projections.py
/testbed/examples/mplot3d/quiver3d.py
/testbed/examples/mplot3d/rotate_axes3d_sgskip.py
/testbed/examples/mplot3d/scatter3d.py
/testbed/examples/mplot3d/stem3d_demo.py
/testbed/examples/mplot3d/subplot3d.py
/testbed/examples/mplot3d/surface3d.py
/testbed/examples/mplot3d/surface3d_2.py
/testbed/examples/mplot3d/surface3d_3.py
/testbed/examples/mplot3d/surface3d_radial.py
/testbed/examples/mplot3d/text3d.py
/testbed/examples/mplot3d/tricontour3d.py
/testbed/examples/mplot3d/tricontourf3d.py
/testbed/examples/mplot3d/trisurf3d.py
/testbed/examples/mplot3d/trisurf3d_2.py
/testbed/examples/mplot3d/voxels.py
/testbed/examples/mplot3d/voxels_numpy_logo.py
/testbed/examples/mplot3d/voxels_rgb.py
/testbed/examples/mplot3d/voxels_torus.py
/testbed/examples/mplot3d/wire3d.py
/testbed/examples/mplot3d/wire3d_animation_sgskip.py
/testbed/examples/mplot3d/wire3d_zero_stride.py
/testbed/examples/pie_and_polar_charts/bar_of_pie.py
/testbed/examples/pie_and_polar_charts/nested_pie.py
/testbed/examples/pie_and_polar_charts/pie_and_donut_labels.py
/testbed/examples/pie_and_polar_charts/pie_demo2.py
/testbed/examples/pie_and_polar_charts/pie_features.py
/testbed/examples/pie_and_polar_charts/polar_bar.py
/testbed/examples/pie_and_polar_charts/polar_demo.py
/testbed/examples/pie_and_polar_charts/polar_legend.py
/testbed/examples/pie_and_polar_charts/polar_scatter.py
/testbed/examples/pyplots/align_ylabels.py
/testbed/examples/pyplots/annotate_transform.py
/testbed/examples/pyplots/annotation_basic.py
/testbed/examples/pyplots/annotation_polar.py
/testbed/examples/pyplots/auto_subplots_adjust.py
/testbed/examples/pyplots/axline.py
/testbed/examples/pyplots/boxplot_demo_pyplot.py
/testbed/examples/pyplots/dollar_ticks.py
/testbed/examples/pyplots/fig_axes_customize_simple.py
/testbed/examples/pyplots/fig_axes_labels_simple.py
/testbed/examples/pyplots/fig_x.py
/testbed/examples/pyplots/pyplot_formatstr.py
/testbed/examples/pyplots/pyplot_mathtext.py
/testbed/examples/pyplots/pyplot_simple.py
/testbed/examples/pyplots/pyplot_text.py
/testbed/examples/pyplots/pyplot_three.py
/testbed/examples/pyplots/pyplot_two_subplots.py
/testbed/examples/pyplots/text_commands.py
/testbed/examples/pyplots/text_layout.py
/testbed/examples/scales/asinh_demo.py
/testbed/examples/scales/aspect_loglog.py
/testbed/examples/scales/custom_scale.py
/testbed/examples/scales/log_bar.py
/testbed/examples/scales/log_demo.py
/testbed/examples/scales/logit_demo.py
/testbed/examples/scales/power_norm.py
/testbed/examples/scales/scales.py
/testbed/examples/scales/semilogx_demo.py
/testbed/examples/scales/symlog_demo.py
/testbed/examples/shapes_and_collections/arrow_guide.py
/testbed/examples/shapes_and_collections/artist_reference.py
/testbed/examples/shapes_and_collections/collections.py
/testbed/examples/shapes_and_collections/compound_path.py
/testbed/examples/shapes_and_collections/dolphin.py
/testbed/examples/shapes_and_collections/donut.py
/testbed/examples/shapes_and_collections/ellipse_collection.py
/testbed/examples/shapes_and_collections/ellipse_demo.py
/testbed/examples/shapes_and_collections/fancybox_demo.py
/testbed/examples/shapes_and_collections/hatch_demo.py
/testbed/examples/shapes_and_collections/hatch_style_reference.py
/testbed/examples/shapes_and_collections/line_collection.py
/testbed/examples/shapes_and_collections/patch_collection.py
/testbed/examples/shapes_and_collections/path_patch.py
/testbed/examples/shapes_and_collections/quad_bezier.py
/testbed/examples/shapes_and_collections/scatter.py
/testbed/examples/showcase/anatomy.py
/testbed/examples/showcase/firefox.py
/testbed/examples/showcase/integral.py
/testbed/examples/showcase/mandelbrot.py
/testbed/examples/showcase/stock_prices.py
/testbed/examples/showcase/xkcd.py
/testbed/examples/specialty_plots/advanced_hillshading.py
/testbed/examples/specialty_plots/anscombe.py
/testbed/examples/specialty_plots/hinton_demo.py
/testbed/examples/specialty_plots/leftventricle_bulleye.py
/testbed/examples/specialty_plots/mri_demo.py
/testbed/examples/specialty_plots/mri_with_eeg.py
/testbed/examples/specialty_plots/radar_chart.py
/testbed/examples/specialty_plots/sankey_basics.py
/testbed/examples/specialty_plots/sankey_links.py
/testbed/examples/specialty_plots/sankey_rankine.py
/testbed/examples/specialty_plots/skewt.py
/testbed/examples/specialty_plots/topographic_hillshading.py
/testbed/examples/spines/centered_spines_with_arrows.py
/testbed/examples/spines/multiple_yaxis_with_spines.py
/testbed/examples/spines/spine_placement_demo.py
/testbed/examples/spines/spines.py
/testbed/examples/spines/spines_bounds.py
/testbed/examples/spines/spines_dropped.py
/testbed/examples/statistics/barchart_demo.py
/testbed/examples/statistics/boxplot.py
/testbed/examples/statistics/boxplot_color.py
/testbed/examples/statistics/boxplot_demo.py
/testbed/examples/statistics/boxplot_vs_violin.py
/testbed/examples/statistics/bxp.py
/testbed/examples/statistics/confidence_ellipse.py
/testbed/examples/statistics/customized_violin.py
/testbed/examples/statistics/errorbar.py
/testbed/examples/statistics/errorbar_features.py
/testbed/examples/statistics/errorbar_limits.py
/testbed/examples/statistics/errorbars_and_boxes.py
/testbed/examples/statistics/hexbin_demo.py
/testbed/examples/statistics/hist.py
/testbed/examples/statistics/histogram_cumulative.py
/testbed/examples/statistics/histogram_features.py
/testbed/examples/statistics/histogram_histtypes.py
/testbed/examples/statistics/histogram_multihist.py
/testbed/examples/statistics/multiple_histograms_side_by_side.py
/testbed/examples/statistics/time_series_histogram.py
/testbed/examples/statistics/violinplot.py
/testbed/examples/style_sheets/bmh.py
/testbed/examples/style_sheets/dark_background.py
/testbed/examples/style_sheets/fivethirtyeight.py
/testbed/examples/style_sheets/ggplot.py
/testbed/examples/style_sheets/grayscale.py
/testbed/examples/style_sheets/plot_solarizedlight2.py
/testbed/examples/style_sheets/style_sheets_reference.py
/testbed/examples/subplots_axes_and_figures/align_labels_demo.py
/testbed/examples/subplots_axes_and_figures/axes_box_aspect.py
/testbed/examples/subplots_axes_and_figures/axes_demo.py
/testbed/examples/subplots_axes_and_figures/axes_margins.py
/testbed/examples/subplots_axes_and_figures/axes_props.py
/testbed/examples/subplots_axes_and_figures/axes_zoom_effect.py
/testbed/examples/subplots_axes_and_figures/axhspan_demo.py
/testbed/examples/subplots_axes_and_figures/axis_equal_demo.py
/testbed/examples/subplots_axes_and_figures/axis_labels_demo.py
/testbed/examples/subplots_axes_and_figures/broken_axis.py
/testbed/examples/subplots_axes_and_figures/colorbar_placement.py
/testbed/examples/subplots_axes_and_figures/custom_figure_class.py
/testbed/examples/subplots_axes_and_figures/demo_constrained_layout.py
/testbed/examples/subplots_axes_and_figures/demo_tight_layout.py
/testbed/examples/subplots_axes_and_figures/fahrenheit_celsius_scales.py
/testbed/examples/subplots_axes_and_figures/figure_size_units.py
/testbed/examples/subplots_axes_and_figures/figure_title.py
/testbed/examples/subplots_axes_and_figures/ganged_plots.py
/testbed/examples/subplots_axes_and_figures/geo_demo.py
/testbed/examples/subplots_axes_and_figures/gridspec_and_subplots.py
/testbed/examples/subplots_axes_and_figures/gridspec_multicolumn.py
/testbed/examples/subplots_axes_and_figures/gridspec_nested.py
/testbed/examples/subplots_axes_and_figures/invert_axes.py
/testbed/examples/subplots_axes_and_figures/multiple_figs_demo.py
/testbed/examples/subplots_axes_and_figures/secondary_axis.py
/testbed/examples/subplots_axes_and_figures/share_axis_lims_views.py
/testbed/examples/subplots_axes_and_figures/shared_axis_demo.py
/testbed/examples/subplots_axes_and_figures/subfigures.py
/testbed/examples/subplots_axes_and_figures/subplot.py
/testbed/examples/subplots_axes_and_figures/subplots_adjust.py
/testbed/examples/subplots_axes_and_figures/subplots_demo.py
/testbed/examples/subplots_axes_and_figures/two_scales.py
/testbed/examples/subplots_axes_and_figures/zoom_inset_axes.py
/testbed/examples/text_labels_and_annotations/accented_text.py
/testbed/examples/text_labels_and_annotations/angle_annotation.py
/testbed/examples/text_labels_and_annotations/annotation_demo.py
/testbed/examples/text_labels_and_annotations/arrow_demo.py
/testbed/examples/text_labels_and_annotations/autowrap.py
/testbed/examples/text_labels_and_annotations/custom_legends.py
/testbed/examples/text_labels_and_annotations/date.py
/testbed/examples/text_labels_and_annotations/demo_annotation_box.py
/testbed/examples/text_labels_and_annotations/demo_text_path.py
/testbed/examples/text_labels_and_annotations/demo_text_rotation_mode.py
/testbed/examples/text_labels_and_annotations/dfrac_demo.py
/testbed/examples/text_labels_and_annotations/engineering_formatter.py
/testbed/examples/text_labels_and_annotations/fancyarrow_demo.py
/testbed/examples/text_labels_and_annotations/fancytextbox_demo.py
/testbed/examples/text_labels_and_annotations/figlegend_demo.py
/testbed/examples/text_labels_and_annotations/font_family_rc.py
/testbed/examples/text_labels_and_annotations/font_file.py
/testbed/examples/text_labels_and_annotations/font_table.py
/testbed/examples/text_labels_and_annotations/fonts_demo.py
/testbed/examples/text_labels_and_annotations/fonts_demo_kw.py
/testbed/examples/text_labels_and_annotations/label_subplots.py
/testbed/examples/text_labels_and_annotations/legend.py
/testbed/examples/text_labels_and_annotations/legend_demo.py
/testbed/examples/text_labels_and_annotations/line_with_text.py
/testbed/examples/text_labels_and_annotations/mathtext_asarray.py
/testbed/examples/text_labels_and_annotations/mathtext_demo.py
/testbed/examples/text_labels_and_annotations/mathtext_examples.py
/testbed/examples/text_labels_and_annotations/mathtext_fontfamily_example.py
/testbed/examples/text_labels_and_annotations/multiline.py
/testbed/examples/text_labels_and_annotations/placing_text_boxes.py
/testbed/examples/text_labels_and_annotations/rainbow_text.py
/testbed/examples/text_labels_and_annotations/stix_fonts_demo.py
/testbed/examples/text_labels_and_annotations/tex_demo.py
/testbed/examples/text_labels_and_annotations/text_alignment.py
/testbed/examples/text_labels_and_annotations/text_fontdict.py
/testbed/examples/text_labels_and_annotations/text_rotation.py
/testbed/examples/text_labels_and_annotations/text_rotation_relative_to_line.py
/testbed/examples/text_labels_and_annotations/titles_demo.py
/testbed/examples/text_labels_and_annotations/unicode_minus.py
/testbed/examples/text_labels_and_annotations/usetex_baseline_test.py
/testbed/examples/text_labels_and_annotations/usetex_fonteffects.py
/testbed/examples/text_labels_and_annotations/watermark_text.py
/testbed/examples/ticks/auto_ticks.py
/testbed/examples/ticks/centered_ticklabels.py
/testbed/examples/ticks/colorbar_tick_labelling_demo.py
/testbed/examples/ticks/custom_ticker1.py
/testbed/examples/ticks/date_concise_formatter.py
/testbed/examples/ticks/date_demo_convert.py
/testbed/examples/ticks/date_demo_rrule.py
/testbed/examples/ticks/date_formatters_locators.py
/testbed/examples/ticks/date_index_formatter.py
/testbed/examples/ticks/date_precision_and_epochs.py
/testbed/examples/ticks/major_minor_demo.py
/testbed/examples/ticks/scalarformatter.py
/testbed/examples/ticks/tick-formatters.py
/testbed/examples/ticks/tick-locators.py
/testbed/examples/ticks/tick_label_right.py
/testbed/examples/ticks/tick_labels_from_values.py
/testbed/examples/ticks/tick_xlabel_top.py
/testbed/examples/ticks/ticklabels_rotation.py
/testbed/examples/ticks/ticks_too_many.py
/testbed/examples/units/annotate_with_units.py
/testbed/examples/units/artist_tests.py
/testbed/examples/units/bar_demo2.py
/testbed/examples/units/bar_unit_demo.py
/testbed/examples/units/basic_units.py
/testbed/examples/units/ellipse_with_units.py
/testbed/examples/units/evans_test.py
/testbed/examples/units/radian_demo.py
/testbed/examples/units/units_sample.py
/testbed/examples/units/units_scatter.py
/testbed/examples/user_interfaces/canvasagg.py
/testbed/examples/user_interfaces/embedding_in_gtk3_panzoom_sgskip.py
/testbed/examples/user_interfaces/embedding_in_gtk3_sgskip.py
/testbed/examples/user_interfaces/embedding_in_gtk4_panzoom_sgskip.py
/testbed/examples/user_interfaces/embedding_in_gtk4_sgskip.py
/testbed/examples/user_interfaces/embedding_in_qt_sgskip.py
/testbed/examples/user_interfaces/embedding_in_tk_sgskip.py
/testbed/examples/user_interfaces/embedding_in_wx2_sgskip.py
/testbed/examples/user_interfaces/embedding_in_wx3_sgskip.py
/testbed/examples/user_interfaces/embedding_in_wx4_sgskip.py
/testbed/examples/user_interfaces/embedding_in_wx5_sgskip.py
/testbed/examples/user_interfaces/embedding_webagg_sgskip.py
/testbed/examples/user_interfaces/fourier_demo_wx_sgskip.py
/testbed/examples/user_interfaces/gtk3_spreadsheet_sgskip.py
/testbed/examples/user_interfaces/gtk4_spreadsheet_sgskip.py
/testbed/examples/user_interfaces/mathtext_wx_sgskip.py
/testbed/examples/user_interfaces/mpl_with_glade3_sgskip.py
/testbed/examples/user_interfaces/pylab_with_gtk3_sgskip.py
/testbed/examples/user_interfaces/pylab_with_gtk4_sgskip.py
/testbed/examples/user_interfaces/svg_histogram_sgskip.py
/testbed/examples/user_interfaces/svg_tooltip_sgskip.py
/testbed/examples/user_interfaces/toolmanager_sgskip.py
/testbed/examples/user_interfaces/web_application_server_sgskip.py
/testbed/examples/user_interfaces/wxcursor_demo_sgskip.py
/testbed/examples/userdemo/anchored_box04.py
/testbed/examples/userdemo/annotate_explain.py
/testbed/examples/userdemo/annotate_simple01.py
/testbed/examples/userdemo/annotate_simple02.py
/testbed/examples/userdemo/annotate_simple03.py
/testbed/examples/userdemo/annotate_simple04.py
/testbed/examples/userdemo/annotate_simple_coord01.py
/testbed/examples/userdemo/annotate_simple_coord02.py
/testbed/examples/userdemo/annotate_simple_coord03.py
/testbed/examples/userdemo/annotate_text_arrow.py
/testbed/examples/userdemo/connect_simple01.py
/testbed/examples/userdemo/connectionstyle_demo.py
/testbed/examples/userdemo/custom_boxstyle01.py
/testbed/examples/userdemo/demo_gridspec01.py
/testbed/examples/userdemo/demo_gridspec03.py
/testbed/examples/userdemo/demo_gridspec06.py
/testbed/examples/userdemo/pgf_fonts.py
/testbed/examples/userdemo/pgf_preamble_sgskip.py
/testbed/examples/userdemo/pgf_texsystem.py
/testbed/examples/userdemo/simple_annotate01.py
/testbed/examples/userdemo/simple_legend01.py
/testbed/examples/userdemo/simple_legend02.py
/testbed/examples/widgets/annotated_cursor.py
/testbed/examples/widgets/buttons.py
/testbed/examples/widgets/check_buttons.py
/testbed/examples/widgets/cursor.py
/testbed/examples/widgets/lasso_selector_demo_sgskip.py
/testbed/examples/widgets/menu.py
/testbed/examples/widgets/mouse_cursor.py
/testbed/examples/widgets/multicursor.py
/testbed/examples/widgets/polygon_selector_demo.py
/testbed/examples/widgets/polygon_selector_simple.py
/testbed/examples/widgets/radio_buttons.py
/testbed/examples/widgets/range_slider.py
/testbed/examples/widgets/rectangle_selector.py
/testbed/examples/widgets/slider_demo.py
/testbed/examples/widgets/slider_snap_demo.py
/testbed/examples/widgets/span_selector.py
/testbed/examples/widgets/textbox.py
/testbed/lib/matplotlib/__init__.py
/testbed/lib/matplotlib/_afm.py
/testbed/lib/matplotlib/_animation_data.py
/testbed/lib/matplotlib/_api/__init__.py
/testbed/lib/matplotlib/_api/deprecation.py
/testbed/lib/matplotlib/_blocking_input.py
/testbed/lib/matplotlib/_cm.py
/testbed/lib/matplotlib/_cm_listed.py
/testbed/lib/matplotlib/_color_data.py
/testbed/lib/matplotlib/_constrained_layout.py
/testbed/lib/matplotlib/_docstring.py
/testbed/lib/matplotlib/_enums.py
/testbed/lib/matplotlib/_fontconfig_pattern.py
/testbed/lib/matplotlib/_internal_utils.py
/testbed/lib/matplotlib/_layoutgrid.py
/testbed/lib/matplotlib/_mathtext.py
/testbed/lib/matplotlib/_mathtext_data.py
/testbed/lib/matplotlib/_pylab_helpers.py
/testbed/lib/matplotlib/_text_helpers.py
/testbed/lib/matplotlib/_tight_bbox.py
/testbed/lib/matplotlib/_tight_layout.py
/testbed/lib/matplotlib/_type1font.py
/testbed/lib/matplotlib/_version.py
/testbed/lib/matplotlib/afm.py
/testbed/lib/matplotlib/animation.py
/testbed/lib/matplotlib/artist.py
/testbed/lib/matplotlib/axes/__init__.py
/testbed/lib/matplotlib/axes/_axes.py
/testbed/lib/matplotlib/axes/_base.py
/testbed/lib/matplotlib/axes/_secondary_axes.py
/testbed/lib/matplotlib/axes/_subplots.py
/testbed/lib/matplotlib/axis.py
/testbed/lib/matplotlib/backend_bases.py
/testbed/lib/matplotlib/backend_managers.py
/testbed/lib/matplotlib/backend_tools.py
/testbed/lib/matplotlib/backends/__init__.py
/testbed/lib/matplotlib/backends/_backend_gtk.py
/testbed/lib/matplotlib/backends/_backend_pdf_ps.py
/testbed/lib/matplotlib/backends/_backend_tk.py
/testbed/lib/matplotlib/backends/backend_agg.py
/testbed/lib/matplotlib/backends/backend_cairo.py
/testbed/lib/matplotlib/backends/backend_gtk3.py
/testbed/lib/matplotlib/backends/backend_gtk3agg.py
/testbed/lib/matplotlib/backends/backend_gtk3cairo.py
/testbed/lib/matplotlib/backends/backend_gtk4.py
/testbed/lib/matplotlib/backends/backend_gtk4agg.py
/testbed/lib/matplotlib/backends/backend_gtk4cairo.py
/testbed/lib/matplotlib/backends/backend_macosx.py
/testbed/lib/matplotlib/backends/backend_mixed.py
/testbed/lib/matplotlib/backends/backend_nbagg.py
/testbed/lib/matplotlib/backends/backend_pdf.py
/testbed/lib/matplotlib/backends/backend_pgf.py
/testbed/lib/matplotlib/backends/backend_ps.py
/testbed/lib/matplotlib/backends/backend_qt.py
/testbed/lib/matplotlib/backends/backend_qt5.py
/testbed/lib/matplotlib/backends/backend_qt5agg.py
/testbed/lib/matplotlib/backends/backend_qt5cairo.py
/testbed/lib/matplotlib/backends/backend_qtagg.py
/testbed/lib/matplotlib/backends/backend_qtcairo.py
/testbed/lib/matplotlib/backends/backend_svg.py
/testbed/lib/matplotlib/backends/backend_template.py
/testbed/lib/matplotlib/backends/backend_tkagg.py
/testbed/lib/matplotlib/backends/backend_tkcairo.py
/testbed/lib/matplotlib/backends/backend_webagg.py
/testbed/lib/matplotlib/backends/backend_webagg_core.py
/testbed/lib/matplotlib/backends/backend_wx.py
/testbed/lib/matplotlib/backends/backend_wxagg.py
/testbed/lib/matplotlib/backends/backend_wxcairo.py
/testbed/lib/matplotlib/backends/qt_compat.py
/testbed/lib/matplotlib/backends/qt_editor/__init__.py
/testbed/lib/matplotlib/backends/qt_editor/_formlayout.py
/testbed/lib/matplotlib/backends/qt_editor/figureoptions.py
/testbed/lib/matplotlib/bezier.py
/testbed/lib/matplotlib/blocking_input.py
/testbed/lib/matplotlib/category.py
/testbed/lib/matplotlib/cbook/__init__.py
/testbed/lib/matplotlib/cm.py
/testbed/lib/matplotlib/collections.py
/testbed/lib/matplotlib/colorbar.py
/testbed/lib/matplotlib/colors.py
/testbed/lib/matplotlib/container.py
/testbed/lib/matplotlib/contour.py
/testbed/lib/matplotlib/dates.py
/testbed/lib/matplotlib/docstring.py
/testbed/lib/matplotlib/dviread.py
/testbed/lib/matplotlib/figure.py
/testbed/lib/matplotlib/font_manager.py
/testbed/lib/matplotlib/fontconfig_pattern.py
/testbed/lib/matplotlib/gridspec.py
/testbed/lib/matplotlib/hatch.py
/testbed/lib/matplotlib/image.py
/testbed/lib/matplotlib/layout_engine.py
/testbed/lib/matplotlib/legend.py
/testbed/lib/matplotlib/legend_handler.py
/testbed/lib/matplotlib/lines.py
/testbed/lib/matplotlib/markers.py
/testbed/lib/matplotlib/mathtext.py
/testbed/lib/matplotlib/mlab.py
/testbed/lib/matplotlib/offsetbox.py
/testbed/lib/matplotlib/patches.py
/testbed/lib/matplotlib/path.py
/testbed/lib/matplotlib/patheffects.py
/testbed/lib/matplotlib/projections/__init__.py
/testbed/lib/matplotlib/projections/geo.py
/testbed/lib/matplotlib/projections/polar.py
/testbed/lib/matplotlib/pylab.py
/testbed/lib/matplotlib/pyplot.py
/testbed/lib/matplotlib/quiver.py
/testbed/lib/matplotlib/rcsetup.py
/testbed/lib/matplotlib/sankey.py
/testbed/lib/matplotlib/scale.py
/testbed/lib/matplotlib/sphinxext/__init__.py
/testbed/lib/matplotlib/sphinxext/mathmpl.py
/testbed/lib/matplotlib/sphinxext/plot_directive.py
/testbed/lib/matplotlib/spines.py
/testbed/lib/matplotlib/stackplot.py
/testbed/lib/matplotlib/streamplot.py
/testbed/lib/matplotlib/style/__init__.py
/testbed/lib/matplotlib/style/core.py
/testbed/lib/matplotlib/table.py
/testbed/lib/matplotlib/testing/__init__.py
/testbed/lib/matplotlib/testing/_markers.py
/testbed/lib/matplotlib/testing/compare.py
/testbed/lib/matplotlib/testing/conftest.py
/testbed/lib/matplotlib/testing/decorators.py
/testbed/lib/matplotlib/testing/exceptions.py
/testbed/lib/matplotlib/testing/jpl_units/Duration.py
/testbed/lib/matplotlib/testing/jpl_units/Epoch.py
/testbed/lib/matplotlib/testing/jpl_units/EpochConverter.py
/testbed/lib/matplotlib/testing/jpl_units/StrConverter.py
/testbed/lib/matplotlib/testing/jpl_units/UnitDbl.py
/testbed/lib/matplotlib/testing/jpl_units/UnitDblConverter.py
/testbed/lib/matplotlib/testing/jpl_units/UnitDblFormatter.py
/testbed/lib/matplotlib/testing/jpl_units/__init__.py
/testbed/lib/matplotlib/testing/widgets.py
/testbed/lib/matplotlib/tests/__init__.py
/testbed/lib/matplotlib/tests/conftest.py
/testbed/lib/matplotlib/tests/test_afm.py
/testbed/lib/matplotlib/tests/test_agg.py
/testbed/lib/matplotlib/tests/test_agg_filter.py
/testbed/lib/matplotlib/tests/test_animation.py
/testbed/lib/matplotlib/tests/test_api.py
/testbed/lib/matplotlib/tests/test_arrow_patches.py
/testbed/lib/matplotlib/tests/test_artist.py
/testbed/lib/matplotlib/tests/test_axes.py
/testbed/lib/matplotlib/tests/test_backend_bases.py
/testbed/lib/matplotlib/tests/test_backend_cairo.py
/testbed/lib/matplotlib/tests/test_backend_gtk3.py
/testbed/lib/matplotlib/tests/test_backend_macosx.py
/testbed/lib/matplotlib/tests/test_backend_nbagg.py
/testbed/lib/matplotlib/tests/test_backend_pdf.py
/testbed/lib/matplotlib/tests/test_backend_pgf.py
/testbed/lib/matplotlib/tests/test_backend_ps.py
/testbed/lib/matplotlib/tests/test_backend_qt.py
/testbed/lib/matplotlib/tests/test_backend_svg.py
/testbed/lib/matplotlib/tests/test_backend_template.py
/testbed/lib/matplotlib/tests/test_backend_tk.py
/testbed/lib/matplotlib/tests/test_backend_tools.py
/testbed/lib/matplotlib/tests/test_backend_webagg.py
/testbed/lib/matplotlib/tests/test_backends_interactive.py
/testbed/lib/matplotlib/tests/test_basic.py
/testbed/lib/matplotlib/tests/test_bbox_tight.py
/testbed/lib/matplotlib/tests/test_category.py
/testbed/lib/matplotlib/tests/test_cbook.py
/testbed/lib/matplotlib/tests/test_collections.py
/testbed/lib/matplotlib/tests/test_colorbar.py
/testbed/lib/matplotlib/tests/test_colors.py
/testbed/lib/matplotlib/tests/test_compare_images.py
/testbed/lib/matplotlib/tests/test_constrainedlayout.py
/testbed/lib/matplotlib/tests/test_container.py
/testbed/lib/matplotlib/tests/test_contour.py
/testbed/lib/matplotlib/tests/test_cycles.py
/testbed/lib/matplotlib/tests/test_dates.py
/testbed/lib/matplotlib/tests/test_determinism.py
/testbed/lib/matplotlib/tests/test_doc.py
/testbed/lib/matplotlib/tests/test_dviread.py
/testbed/lib/matplotlib/tests/test_figure.py
/testbed/lib/matplotlib/tests/test_font_manager.py
/testbed/lib/matplotlib/tests/test_fontconfig_pattern.py
/testbed/lib/matplotlib/tests/test_getattr.py
/testbed/lib/matplotlib/tests/test_gridspec.py
/testbed/lib/matplotlib/tests/test_image.py
/testbed/lib/matplotlib/tests/test_legend.py
/testbed/lib/matplotlib/tests/test_lines.py
/testbed/lib/matplotlib/tests/test_marker.py
/testbed/lib/matplotlib/tests/test_mathtext.py
/testbed/lib/matplotlib/tests/test_matplotlib.py
/testbed/lib/matplotlib/tests/test_mlab.py
/testbed/lib/matplotlib/tests/test_offsetbox.py
/testbed/lib/matplotlib/tests/test_patches.py
/testbed/lib/matplotlib/tests/test_path.py
/testbed/lib/matplotlib/tests/test_patheffects.py
/testbed/lib/matplotlib/tests/test_pickle.py
/testbed/lib/matplotlib/tests/test_png.py
/testbed/lib/matplotlib/tests/test_polar.py
/testbed/lib/matplotlib/tests/test_preprocess_data.py
/testbed/lib/matplotlib/tests/test_pyplot.py
/testbed/lib/matplotlib/tests/test_quiver.py
/testbed/lib/matplotlib/tests/test_rcparams.py
/testbed/lib/matplotlib/tests/test_sankey.py
/testbed/lib/matplotlib/tests/test_scale.py
/testbed/lib/matplotlib/tests/test_simplification.py
/testbed/lib/matplotlib/tests/test_skew.py
/testbed/lib/matplotlib/tests/test_sphinxext.py
/testbed/lib/matplotlib/tests/test_spines.py
/testbed/lib/matplotlib/tests/test_streamplot.py
/testbed/lib/matplotlib/tests/test_style.py
/testbed/lib/matplotlib/tests/test_subplots.py
/testbed/lib/matplotlib/tests/test_table.py
/testbed/lib/matplotlib/tests/test_testing.py
/testbed/lib/matplotlib/tests/test_texmanager.py
/testbed/lib/matplotlib/tests/test_text.py
/testbed/lib/matplotlib/tests/test_textpath.py
/testbed/lib/matplotlib/tests/test_ticker.py
/testbed/lib/matplotlib/tests/test_tightlayout.py
/testbed/lib/matplotlib/tests/test_transforms.py
/testbed/lib/matplotlib/tests/test_triangulation.py
/testbed/lib/matplotlib/tests/test_ttconv.py
/testbed/lib/matplotlib/tests/test_type1font.py
/testbed/lib/matplotlib/tests/test_units.py
/testbed/lib/matplotlib/tests/test_usetex.py
/testbed/lib/matplotlib/tests/test_widgets.py
/testbed/lib/matplotlib/tests/tinypages/conf.py
/testbed/lib/matplotlib/tests/tinypages/range4.py
/testbed/lib/matplotlib/tests/tinypages/range6.py
/testbed/lib/matplotlib/texmanager.py
/testbed/lib/matplotlib/text.py
/testbed/lib/matplotlib/textpath.py
/testbed/lib/matplotlib/ticker.py
/testbed/lib/matplotlib/tight_bbox.py
/testbed/lib/matplotlib/tight_layout.py
/testbed/lib/matplotlib/transforms.py
/testbed/lib/matplotlib/tri/__init__.py
/testbed/lib/matplotlib/tri/triangulation.py
/testbed/lib/matplotlib/tri/tricontour.py
/testbed/lib/matplotlib/tri/trifinder.py
/testbed/lib/matplotlib/tri/triinterpolate.py
/testbed/lib/matplotlib/tri/tripcolor.py
/testbed/lib/matplotlib/tri/triplot.py
/testbed/lib/matplotlib/tri/trirefine.py
/testbed/lib/matplotlib/tri/tritools.py
/testbed/lib/matplotlib/type1font.py
/testbed/lib/matplotlib/units.py
/testbed/lib/matplotlib/widgets.py
/testbed/lib/mpl_toolkits/__init__.py
/testbed/lib/mpl_toolkits/axes_grid1/__init__.py
/testbed/lib/mpl_toolkits/axes_grid1/anchored_artists.py
/testbed/lib/mpl_toolkits/axes_grid1/axes_divider.py
/testbed/lib/mpl_toolkits/axes_grid1/axes_grid.py
/testbed/lib/mpl_toolkits/axes_grid1/axes_rgb.py
/testbed/lib/mpl_toolkits/axes_grid1/axes_size.py
/testbed/lib/mpl_toolkits/axes_grid1/inset_locator.py
/testbed/lib/mpl_toolkits/axes_grid1/mpl_axes.py
/testbed/lib/mpl_toolkits/axes_grid1/parasite_axes.py
/testbed/lib/mpl_toolkits/axisartist/__init__.py
/testbed/lib/mpl_toolkits/axisartist/angle_helper.py
/testbed/lib/mpl_toolkits/axisartist/axes_divider.py
/testbed/lib/mpl_toolkits/axisartist/axes_grid.py
/testbed/lib/mpl_toolkits/axisartist/axes_rgb.py
/testbed/lib/mpl_toolkits/axisartist/axis_artist.py
/testbed/lib/mpl_toolkits/axisartist/axisline_style.py
/testbed/lib/mpl_toolkits/axisartist/axislines.py
/testbed/lib/mpl_toolkits/axisartist/clip_path.py
/testbed/lib/mpl_toolkits/axisartist/floating_axes.py
/testbed/lib/mpl_toolkits/axisartist/grid_finder.py
/testbed/lib/mpl_toolkits/axisartist/grid_helper_curvelinear.py
/testbed/lib/mpl_toolkits/axisartist/parasite_axes.py
/testbed/lib/mpl_toolkits/mplot3d/__init__.py
/testbed/lib/mpl_toolkits/mplot3d/art3d.py
/testbed/lib/mpl_toolkits/mplot3d/axes3d.py
/testbed/lib/mpl_toolkits/mplot3d/axis3d.py
/testbed/lib/mpl_toolkits/mplot3d/proj3d.py
/testbed/lib/mpl_toolkits/tests/__init__.py
/testbed/lib/mpl_toolkits/tests/conftest.py
/testbed/lib/mpl_toolkits/tests/test_axes_grid.py
/testbed/lib/mpl_toolkits/tests/test_axes_grid1.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_angle_helper.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_axis_artist.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_axislines.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_clip_path.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_floating_axes.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_grid_finder.py
/testbed/lib/mpl_toolkits/tests/test_axisartist_grid_helper_curvelinear.py
/testbed/lib/mpl_toolkits/tests/test_mplot3d.py
/testbed/lib/pylab.py
/testbed/plot_types/arrays/barbs.py
/testbed/plot_types/arrays/contour.py
/testbed/plot_types/arrays/contourf.py
/testbed/plot_types/arrays/imshow.py
/testbed/plot_types/arrays/pcolormesh.py
/testbed/plot_types/arrays/quiver.py
/testbed/plot_types/arrays/streamplot.py
/testbed/plot_types/basic/bar.py
/testbed/plot_types/basic/fill_between.py
/testbed/plot_types/basic/plot.py
/testbed/plot_types/basic/scatter_plot.py
/testbed/plot_types/basic/stackplot.py
/testbed/plot_types/basic/stem.py
/testbed/plot_types/basic/step.py
/testbed/plot_types/stats/boxplot_plot.py
/testbed/plot_types/stats/errorbar_plot.py
/testbed/plot_types/stats/eventplot.py
/testbed/plot_types/stats/hexbin.py
/testbed/plot_types/stats/hist2d.py
/testbed/plot_types/stats/hist_plot.py
/testbed/plot_types/stats/pie.py
/testbed/plot_types/stats/violin.py
/testbed/plot_types/unstructured/tricontour.py
/testbed/plot_types/unstructured/tricontourf.py
/testbed/plot_types/unstructured/tripcolor.py
/testbed/plot_types/unstructured/triplot.py
/testbed/setup.py
/testbed/setupext.py
/testbed/tests.py
/testbed/tools/boilerplate.py
/testbed/tools/cache_zenodo_svg.py
/testbed/tools/embed_js.py
/testbed/tools/gh_api.py
/testbed/tools/github_stats.py
/testbed/tools/make_icons.py
/testbed/tools/memleak.py
/testbed/tools/run_examples.py
/testbed/tools/subset.py
/testbed/tools/triage_tests.py
/testbed/tools/visualize_tests.py
/testbed/tutorials/advanced/blitting.py
/testbed/tutorials/advanced/path_tutorial.py
/testbed/tutorials/advanced/patheffects_guide.py
/testbed/tutorials/advanced/transforms_tutorial.py
/testbed/tutorials/colors/colorbar_only.py
/testbed/tutorials/colors/colormap-manipulation.py
/testbed/tutorials/colors/colormapnorms.py
/testbed/tutorials/colors/colormaps.py
/testbed/tutorials/colors/colors.py
/testbed/tutorials/intermediate/arranging_axes.py
/testbed/tutorials/intermediate/artists.py
/testbed/tutorials/intermediate/autoscale.py
/testbed/tutorials/intermediate/color_cycle.py
/testbed/tutorials/intermediate/constrainedlayout_guide.py
/testbed/tutorials/intermediate/imshow_extent.py
/testbed/tutorials/intermediate/legend_guide.py
/testbed/tutorials/intermediate/tight_layout_guide.py
/testbed/tutorials/introductory/customizing.py
/testbed/tutorials/introductory/images.py
/testbed/tutorials/introductory/lifecycle.py
/testbed/tutorials/introductory/pyplot.py
/testbed/tutorials/introductory/quick_start.py
/testbed/tutorials/provisional/mosaic.py
/testbed/tutorials/text/annotations.py
/testbed/tutorials/text/mathtext.py
/testbed/tutorials/text/pgf.py
/testbed/tutorials/text/text_intro.py
/testbed/tutorials/text/text_props.py
/testbed/tutorials/text/usetex.py
/testbed/tutorials/toolkits/axes_grid.py
/testbed/tutorials/toolkits/axisartist.py
/testbed/tutorials/toolkits/mplot3d.py
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the test file related to pickle functionality to understand the issue better:
```

### ACTION
```
find /testbed -name "*pickle*" -o -name "*test_pickle*"
```

### OBSERVATION
```
/testbed/lib/matplotlib/tests/test_pickle.py
```

---

## STEP 4

### RESPONSE
```
Let's examine the test file to understand how pickling is tested:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/tests/test_pickle.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/tests/test_pickle.py:
     1	from io import BytesIO
     2	import pickle
     3	
     4	import numpy as np
     5	import pytest
     6	
     7	import matplotlib as mpl
     8	from matplotlib import cm
     9	from matplotlib.testing.decorators import check_figures_equal
    10	from matplotlib.dates import rrulewrapper
    11	from matplotlib.lines import VertexSelector
    12	import matplotlib.pyplot as plt
    13	import matplotlib.transforms as mtransforms
    14	import matplotlib.figure as mfigure
    15	from mpl_toolkits.axes_grid1 import parasite_axes
    16	
    17	
    18	def test_simple():
    19	    fig = plt.figure()
    20	    pickle.dump(fig, BytesIO(), pickle.HIGHEST_PROTOCOL)
    21	
    22	    ax = plt.subplot(121)
    23	    pickle.dump(ax, BytesIO(), pickle.HIGHEST_PROTOCOL)
    24	
    25	    ax = plt.axes(projection='polar')
    26	    plt.plot(np.arange(10), label='foobar')
    27	    plt.legend()
    28	
    29	    pickle.dump(ax, BytesIO(), pickle.HIGHEST_PROTOCOL)
    30	
    31	#    ax = plt.subplot(121, projection='hammer')
    32	#    pickle.dump(ax, BytesIO(), pickle.HIGHEST_PROTOCOL)
    33	
    34	    plt.figure()
    35	    plt.bar(x=np.arange(10), height=np.arange(10))
    36	    pickle.dump(plt.gca(), BytesIO(), pickle.HIGHEST_PROTOCOL)
    37	
    38	    fig = plt.figure()
    39	    ax = plt.axes()
    40	    plt.plot(np.arange(10))
    41	    ax.set_yscale('log')
    42	    pickle.dump(fig, BytesIO(), pickle.HIGHEST_PROTOCOL)
    43	
    44	
    45	@mpl.style.context("default")
    46	@check_figures_equal(extensions=["png"])
    47	def test_complete(fig_test, fig_ref):
    48	    fig_ref.set_size_inches((10, 6))
    49	    plt.figure(fig_ref)
    50	
    51	    plt.suptitle('Can you fit any more in a figure?')
    52	
    53	    # make some arbitrary data
    54	    x, y = np.arange(8), np.arange(10)
    55	    data = u = v = np.linspace(0, 10, 80).reshape(10, 8)
    56	    v = np.sin(v * -0.6)
    57	
    58	    # Ensure lists also pickle correctly.
    59	    plt.subplot(3, 3, 1)
    60	    plt.plot(list(range(10)))
    61	
    62	    plt.subplot(3, 3, 2)
    63	    plt.contourf(data, hatches=['//', 'ooo'])
    64	    plt.colorbar()
    65	
    66	    plt.subplot(3, 3, 3)
    67	    plt.pcolormesh(data)
    68	
    69	    plt.subplot(3, 3, 4)
    70	    plt.imshow(data)
    71	
    72	    plt.subplot(3, 3, 5)
    73	    plt.pcolor(data)
    74	
    75	    ax = plt.subplot(3, 3, 6)
    76	    ax.set_xlim(0, 7)
    77	    ax.set_ylim(0, 9)
    78	    plt.streamplot(x, y, u, v)
    79	
    80	    ax = plt.subplot(3, 3, 7)
    81	    ax.set_xlim(0, 7)
    82	    ax.set_ylim(0, 9)
    83	    plt.quiver(x, y, u, v)
    84	
    85	    plt.subplot(3, 3, 8)
    86	    plt.scatter(x, x**2, label='$x^2$')
    87	    plt.legend(loc='upper left')
    88	
    89	    plt.subplot(3, 3, 9)
    90	    plt.errorbar(x, x * -0.5, xerr=0.2, yerr=0.4)
    91	
    92	    # plotting is done, now test its pickle-ability
    93	    pkl = BytesIO()
    94	    pickle.dump(fig_ref, pkl, pickle.HIGHEST_PROTOCOL)
    95	    loaded = pickle.loads(pkl.getbuffer())
    96	    loaded.canvas.draw()
    97	
    98	    fig_test.set_size_inches(loaded.get_size_inches())
    99	    fig_test.figimage(loaded.canvas.renderer.buffer_rgba())
   100	
   101	    plt.close(loaded)
   102	
   103	
   104	def test_gcf():
   105	    fig = plt.figure("a label")
   106	    buf = BytesIO()
   107	    pickle.dump(fig, buf, pickle.HIGHEST_PROTOCOL)
   108	    plt.close("all")
   109	    assert plt._pylab_helpers.Gcf.figs == {}  # No figures must be left.
   110	    fig = pickle.loads(buf.getbuffer())
   111	    assert plt._pylab_helpers.Gcf.figs != {}  # A manager is there again.
   112	    assert fig.get_label() == "a label"
   113	
   114	
   115	def test_no_pyplot():
   116	    # tests pickle-ability of a figure not created with pyplot
   117	    from matplotlib.backends.backend_pdf import FigureCanvasPdf
   118	    fig = mfigure.Figure()
   119	    _ = FigureCanvasPdf(fig)
   120	    ax = fig.add_subplot(1, 1, 1)
   121	    ax.plot([1, 2, 3], [1, 2, 3])
   122	    pickle.dump(fig, BytesIO(), pickle.HIGHEST_PROTOCOL)
   123	
   124	
   125	def test_renderer():
   126	    from matplotlib.backends.backend_agg import RendererAgg
   127	    renderer = RendererAgg(10, 20, 30)
   128	    pickle.dump(renderer, BytesIO())
   129	
   130	
   131	def test_image():
   132	    # Prior to v1.4.0 the Image would cache data which was not picklable
   133	    # once it had been drawn.
   134	    from matplotlib.backends.backend_agg import new_figure_manager
   135	    manager = new_figure_manager(1000)
   136	    fig = manager.canvas.figure
   137	    ax = fig.add_subplot(1, 1, 1)
   138	    ax.imshow(np.arange(12).reshape(3, 4))
   139	    manager.canvas.draw()
   140	    pickle.dump(fig, BytesIO())
   141	
   142	
   143	def test_polar():
   144	    plt.subplot(polar=True)
   145	    fig = plt.gcf()
   146	    pf = pickle.dumps(fig)
   147	    pickle.loads(pf)
   148	    plt.draw()
   149	
   150	
   151	class TransformBlob:
   152	    def __init__(self):
   153	        self.identity = mtransforms.IdentityTransform()
   154	        self.identity2 = mtransforms.IdentityTransform()
   155	        # Force use of the more complex composition.
   156	        self.composite = mtransforms.CompositeGenericTransform(
   157	            self.identity,
   158	            self.identity2)
   159	        # Check parent -> child links of TransformWrapper.
   160	        self.wrapper = mtransforms.TransformWrapper(self.composite)
   161	        # Check child -> parent links of TransformWrapper.
   162	        self.composite2 = mtransforms.CompositeGenericTransform(
   163	            self.wrapper,
   164	            self.identity)
   165	
   166	
   167	def test_transform():
   168	    obj = TransformBlob()
   169	    pf = pickle.dumps(obj)
   170	    del obj
   171	
   172	    obj = pickle.loads(pf)
   173	    # Check parent -> child links of TransformWrapper.
   174	    assert obj.wrapper._child == obj.composite
   175	    # Check child -> parent links of TransformWrapper.
   176	    assert [v() for v in obj.wrapper._parents.values()] == [obj.composite2]
   177	    # Check input and output dimensions are set as expected.
   178	    assert obj.wrapper.input_dims == obj.composite.input_dims
   179	    assert obj.wrapper.output_dims == obj.composite.output_dims
   180	
   181	
   182	def test_rrulewrapper():
   183	    r = rrulewrapper(2)
   184	    try:
   185	        pickle.loads(pickle.dumps(r))
   186	    except RecursionError:
   187	        print('rrulewrapper pickling test failed')
   188	        raise
   189	
   190	
   191	def test_shared():
   192	    fig, axs = plt.subplots(2, sharex=True)
   193	    fig = pickle.loads(pickle.dumps(fig))
   194	    fig.axes[0].set_xlim(10, 20)
   195	    assert fig.axes[1].get_xlim() == (10, 20)
   196	
   197	
   198	def test_inset_and_secondary():
   199	    fig, ax = plt.subplots()
   200	    ax.inset_axes([.1, .1, .3, .3])
   201	    ax.secondary_xaxis("top", functions=(np.square, np.sqrt))
   202	    pickle.loads(pickle.dumps(fig))
   203	
   204	
   205	@pytest.mark.parametrize("cmap", cm._colormaps.values())
   206	def test_cmap(cmap):
   207	    pickle.dumps(cmap)
   208	
   209	
   210	def test_unpickle_canvas():
   211	    fig = mfigure.Figure()
   212	    assert fig.canvas is not None
   213	    out = BytesIO()
   214	    pickle.dump(fig, out)
   215	    out.seek(0)
   216	    fig2 = pickle.load(out)
   217	    assert fig2.canvas is not None
   218	
   219	
   220	def test_mpl_toolkits():
   221	    ax = parasite_axes.host_axes([0, 0, 1, 1])
   222	    assert type(pickle.loads(pickle.dumps(ax))) == parasite_axes.HostAxes
   223	
   224	
   225	def test_standard_norm():
   226	    assert type(pickle.loads(pickle.dumps(mpl.colors.LogNorm()))) \
   227	        == mpl.colors.LogNorm
   228	
   229	
   230	def test_dynamic_norm():
   231	    logit_norm_instance = mpl.colors.make_norm_from_scale(
   232	        mpl.scale.LogitScale, mpl.colors.Normalize)()
   233	    assert type(pickle.loads(pickle.dumps(logit_norm_instance))) \
   234	        == type(logit_norm_instance)
   235	
   236	
   237	def test_vertexselector():
   238	    line, = plt.plot([0, 1], picker=True)
   239	    pickle.loads(pickle.dumps(VertexSelector(line)))
   240
```

---

## STEP 5

### RESPONSE
```
Now, let's look at the figure module since the issue is related to figure DPI after unpickling:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/figure.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 `matplotlib.figure` implements the following classes:
     3 
     4 `Figure`
     5     Top level `~matplotlib.artist.Artist`, which holds all plot elements.
     6     Many methods are implemented in `FigureBase`.
     7 
     8 `SubFigure`
     9     A logical figure inside a figure, usually added to a figure (or parent
    10     `SubFigure`) with `Figure.add_subfigure` or `Figure.subfigures` methods
    11     (provisional API v3.4).
    12 
    13 `SubplotParams`
    14     Control the default spacing between subplots.
    15 """
    16 
    17 from contextlib import ExitStack
    18 import inspect
    19 import itertools
    20 import logging
    21 from numbers import Integral
    22 
    23 import numpy as np
    24 
    25 import matplotlib as mpl
    26 from matplotlib import _blocking_input, backend_bases, _docstring, projections
    27 from matplotlib.artist import (
    28     Artist, allow_rasterization, _finalize_rasterization)
    29 from matplotlib.backend_bases import (
    30     DrawEvent, FigureCanvasBase, NonGuiException, MouseButton, _get_renderer)
    31 import matplotlib._api as _api
    32 import matplotlib.cbook as cbook
    33 import matplotlib.colorbar as cbar
    34 import matplotlib.image as mimage
    35 
    36 from matplotlib.axes import Axes, SubplotBase, subplot_class_factory
    37 from matplotlib.gridspec import GridSpec
    38 from matplotlib.layout_engine import (ConstrainedLayoutEngine,
    39                                       TightLayoutEngine, LayoutEngine)
    40 import matplotlib.legend as mlegend
    41 from matplotlib.patches import Rectangle
    42 from matplotlib.text import Text
    43 from matplotlib.transforms import (Affine2D, Bbox, BboxTransformTo,
    44                                    TransformedBbox)
    45 
    46 _log = logging.getLogger(__name__)
    47 
    48 
    49 def _stale_figure_callback(self, val):
    50     if self.figure:
    51         self.figure.stale = val
    52 
    53 
    54 class _AxesStack:
    55     """
    56     Helper class to track axes in a figure.
    57 
    58     Axes are tracked both in the order in which they have been added
    59     (``self._axes`` insertion/iteration order) and in the separate "gca" stack
    60     (which is the index to which they map in the ``self._axes`` dict).
    61     """
    62 
    63     def __init__(self):
    64         self._axes = {}  # Mapping of axes to "gca" order.
    65         self._counter = itertools.count()
    66 
    67     def as_list(self):
    68         """List the axes that have been added to the figure."""
    69         return [*self._axes]  # This relies on dict preserving order.
    70 
    71     def remove(self, a):
    72         """Remove the axes from the stack."""
    73         self._axes.pop(a)
    74 
    75     def bubble(self, a):
    76         """Move an axes, which must already exist in the stack, to the top."""
    77         if a not in self._axes:
    78             raise ValueError("Axes has not been added yet")
    79         self._axes[a] = next(self._counter)
    80 
    81     def add(self, a):
    82         """Add an axes to the stack, ignoring it if already present."""
    83         if a not in self._axes:
    84             self._axes[a] = next(self._counter)
    85 
    86     def current(self):
    87         """Return the active axes, or None if the stack is empty."""
    88         return max(self._axes, key=self._axes.__getitem__, default=None)
    89 
    90 
    91 class SubplotParams:
    92     """
    93     A class to hold the parameters for a subplot.
    94     """
    95 
    96     def __init__(self, left=None, bottom=None, right=None, top=None,
    97                  wspace=None, hspace=None):
    98 ... eliding lines 98-125 ...
   126 
   127     # Also remove _validate after deprecation elapses.
   128     validate = _api.deprecate_privatize_attribute("3.5")
   129 
   130     def update(self, left=None, bottom=None, right=None, top=None,
   131                wspace=None, hspace=None):
   132 ... eliding lines 132-153 ...
   154 
   155 
   156 class FigureBase(Artist):
   157     """
   158     Base class for `.Figure` and `.SubFigure` containing the methods that add
   159     artists to the figure or subfigure, create Axes, etc.
   160     """
   161     def __init__(self, **kwargs):
   162 ... eliding lines 162-191 ...
   192 
   193     def _get_draw_artists(self, renderer):
   194 ... eliding lines 194-223 ...
   224 
   225     def autofmt_xdate(
   226             self, bottom=0.2, rotation=30, ha='right', which='major'):
   227 ... eliding lines 227-266 ...
   267 
   268     def get_children(self):
   269 ... eliding lines 269-278 ...
   279 
   280     def contains(self, mouseevent):
   281 ... eliding lines 281-292 ...
   293 
   294     @_api.delete_parameter("3.6", "args")
   295     @_api.delete_parameter("3.6", "kwargs")
   296     def get_window_extent(self, renderer=None, *args, **kwargs):
   297         # docstring inherited
   298         return self.bbox
   299 
   300     def _suplabels(self, t, info, **kwargs):
   301 ... eliding lines 301-378 ...
   379 
   380     @_docstring.Substitution(x0=0.5, y0=0.98, name='suptitle', ha='center',
   381                              va='top')
   382     @_docstring.copy(_suplabels)
   383     def suptitle(self, t, **kwargs):
   384         # docstring from _suplabels...
   385         info = {'name': '_suptitle', 'x0': 0.5, 'y0': 0.98,
   386                 'ha': 'center', 'va': 'top', 'rotation': 0}
   387         return self._suplabels(t, info, **kwargs)
   388 
   389     @_docstring.Substitution(x0=0.5, y0=0.01, name='supxlabel', ha='center',
   390                              va='bottom')
   391     @_docstring.copy(_suplabels)
   392     def supxlabel(self, t, **kwargs):
   393         # docstring from _suplabels...
   394         info = {'name': '_supxlabel', 'x0': 0.5, 'y0': 0.01,
   395                 'ha': 'center', 'va': 'bottom', 'rotation': 0}
   396         return self._suplabels(t, info, **kwargs)
   397 
   398     @_docstring.Substitution(x0=0.02, y0=0.5, name='supylabel', ha='left',
   399                              va='center')
   400     @_docstring.copy(_suplabels)
   401     def supylabel(self, t, **kwargs):
   402         # docstring from _suplabels...
   403         info = {'name': '_supylabel', 'x0': 0.02, 'y0': 0.5,
   404                 'ha': 'left', 'va': 'center', 'rotation': 'vertical',
   405                 'rotation_mode': 'anchor'}
   406         return self._suplabels(t, info, **kwargs)
   407 
   408     def get_edgecolor(self):
   409         """Get the edge color of the Figure rectangle."""
   410         return self.patch.get_edgecolor()
   411 
   412     def get_facecolor(self):
   413         """Get the face color of the Figure rectangle."""
   414         return self.patch.get_facecolor()
   415 
   416     def get_frameon(self):
   417 ... eliding lines 417-422 ...
   423 
   424     def set_linewidth(self, linewidth):
   425 ... eliding lines 425-432 ...
   433 
   434     def get_linewidth(self):
   435         """
   436         Get the line width of the Figure rectangle.
   437         """
   438         return self.patch.get_linewidth()
   439 
   440     def set_edgecolor(self, color):
   441 ... eliding lines 441-448 ...
   449 
   450     def set_facecolor(self, color):
   451 ... eliding lines 451-458 ...
   459 
   460     def set_frameon(self, b):
   461 ... eliding lines 461-471 ...
   472 
   473     frameon = property(get_frameon, set_frameon)
   474 
   475     def add_artist(self, artist, clip=False):
   476 ... eliding lines 476-508 ...
   509 
   510     @_docstring.dedent_interpd
   511     def add_axes(self, *args, **kwargs):
   512 ... eliding lines 512-621 ...
   622 
   623     @_docstring.dedent_interpd
   624     def add_subplot(self, *args, **kwargs):
   625 ... eliding lines 625-751 ...
   752 
   753     def _add_axes_internal(self, ax, key):
   754 ... eliding lines 754-764 ...
   765 
   766     def subplots(self, nrows=1, ncols=1, *, sharex=False, sharey=False,
   767                  squeeze=True, width_ratios=None, height_ratios=None,
   768                  subplot_kw=None, gridspec_kw=None):
   769 ... eliding lines 769-901 ...
   902 
   903     def delaxes(self, ax):
   904 ... eliding lines 904-938 ...
   918 ... eliding lines 918-924 ...
   939 
   940     def clear(self, keep_observers=False):
   941 ... eliding lines 941-973 ...
   974 
   975     # synonym for `clear`.
   976     def clf(self, keep_observers=False):
   977 ... eliding lines 977-990 ...
   991 
   992     # Note: in the docstring below, the newlines in the examples after the
   993     # calls to legend() allow replacing it with figlegend() to generate the
   994     # docstring of pyplot.figlegend.
   995     @_docstring.dedent_interpd
   996     def legend(self, *args, **kwargs):
   997 ... eliding lines 997-1128 ...
  1129 
  1130     @_docstring.dedent_interpd
  1131     def text(self, x, y, s, fontdict=None, **kwargs):
  1132 ... eliding lines 1132-1178 ...
  1179 
  1180     @_docstring.dedent_interpd
  1181     def colorbar(
  1182             self, mappable, cax=None, ax=None, use_gridspec=True, **kwargs):
  1183 ... eliding lines 1183-1212 ...
  1213 
  1214     def subplots_adjust(self, left=None, bottom=None, right=None, top=None,
  1215                         wspace=None, hspace=None):
  1216 ... eliding lines 1216-1254 ...
  1255 
  1256     def align_xlabels(self, axs=None):
  1257 ... eliding lines 1257-1317 ...
  1318 
  1319     def align_ylabels(self, axs=None):
  1320 ... eliding lines 1320-1379 ...
  1380 
  1381     def align_labels(self, axs=None):
  1382 ... eliding lines 1382-1403 ...
  1404 
  1405     def add_gridspec(self, nrows=1, ncols=1, **kwargs):
  1406 ... eliding lines 1406-1447 ...
  1448 
  1449     def subfigures(self, nrows=1, ncols=1, squeeze=True,
  1450                    wspace=None, hspace=None,
  1451                    width_ratios=None, height_ratios=None,
  1452                    **kwargs):
  1453 ... eliding lines 1453-1501 ...
  1502 
  1503     def add_subfigure(self, subplotspec, **kwargs):
  1504 ... eliding lines 1504-1528 ...
  1529 
  1530     def sca(self, a):
  1531         """Set the current Axes to be *a* and return *a*."""
  1532         self._axstack.bubble(a)
  1533         self._axobservers.process("_axes_change_event", self)
  1534         return a
  1535 
  1536     def gca(self):
  1537 ... eliding lines 1537-1547 ...
  1548 
  1549     def _gci(self):
  1550         # Helper for `~matplotlib.pyplot.gci`.  Do not use elsewhere.
  1551 ... eliding lines 1551-1580 ...
  1581 
  1582     def _process_projection_requirements(
  1583             self, *args, axes_class=None, polar=False, projection=None,
  1584             **kwargs):
  1585 ... eliding lines 1585-1618 ...
  1619 
  1620     def get_default_bbox_extra_artists(self):
  1621 ... eliding lines 1621-1626 ...
  1627 
  1628     def get_tightbbox(self, renderer=None, bbox_extra_artists=None):
  1629 ... eliding lines 1629-1697 ...
  1698 
  1699     @staticmethod
  1700     def _normalize_grid_string(layout):
  1701 ... eliding lines 1701-1707 ...
  1708 
  1709     def subplot_mosaic(self, mosaic, *, sharex=False, sharey=False,
  1710                        width_ratios=None, height_ratios=None,
  1711                        empty_sentinel='.', subplot_kw=None, gridspec_kw=None):
  1712 ... eliding lines 1712-1986 ...
  1821 ... eliding lines 1821-1850 ...
  1853 ... eliding lines 1853-1878 ...
  1881 ... eliding lines 1881-1969 ...
  1987 
  1988     def _set_artist_props(self, a):
  1989         if a != self:
  1990             a.set_figure(self)
  1991         a.stale_callback = _stale_figure_callback
  1992         a.set_transform(self.transSubfigure)
  1993 
  1994 
  1995 @_docstring.interpd
  1996 class SubFigure(FigureBase):
  1997     """
  1998     Logical figure that can be placed inside a figure.
  1999 
  2000     Typically instantiated using `.Figure.add_subfigure` or
  2001     `.SubFigure.add_subfigure`, or `.SubFigure.subfigures`.  A subfigure has
  2002     the same methods as a figure except for those particularly tied to the size
  2003     or dpi of the figure, and is confined to a prescribed region of the figure.
  2004     For example the following puts two subfigures side-by-side::
  2005 
  2006         fig = plt.figure()
  2007         sfigs = fig.subfigures(1, 2)
  2008         axsL = sfigs[0].subplots(1, 2)
  2009         axsR = sfigs[1].subplots(2, 1)
  2010 
  2011     See :doc:`/gallery/subplots_axes_and_figures/subfigures`
  2012     """
  2013     callbacks = _api.deprecated(
  2014             "3.6", alternative=("the 'resize_event' signal in "
  2015                                 "Figure.canvas.callbacks")
  2016             )(property(lambda self: self._fig_callbacks))
  2017 
  2018     def __init__(self, parent, subplotspec, *,
  2019                  facecolor=None,
  2020                  edgecolor=None,
  2021                  linewidth=0.0,
  2022                  frameon=None,
  2023                  **kwargs):
  2024 ... eliding lines 2024-2087 ...
  2088 
  2089     @property
  2090     def dpi(self):
  2091         return self._parent.dpi
  2092 
  2093     @dpi.setter
  2094     def dpi(self, value):
  2095         self._parent.dpi = value
  2096 
  2097     def get_dpi(self):
  2098         """
  2099         Return the resolution of the parent figure in dots-per-inch as a float.
  2100         """
  2101         return self._parent.dpi
  2102 
  2103     def set_dpi(self, val):
  2104 ... eliding lines 2104-2112 ...
  2113 
  2114     def _get_renderer(self):
  2115         return self._parent._get_renderer()
  2116 
  2117     def _redo_transform_rel_fig(self, bbox=None):
  2118 ... eliding lines 2118-2143 ...
  2144 
  2145     def get_constrained_layout(self):
  2146 ... eliding lines 2146-2151 ...
  2152 
  2153     def get_constrained_layout_pads(self, relative=False):
  2154 ... eliding lines 2154-2167 ...
  2168 
  2169     def get_layout_engine(self):
  2170         return self._parent.get_layout_engine()
  2171 
  2172     @property
  2173     def axes(self):
  2174 ... eliding lines 2174-2185 ...
  2186 
  2187     get_axes = axes.fget
  2188 
  2189     def draw(self, renderer):
  2190         # docstring inherited
  2191 ... eliding lines 2191-2209 ...
  2210 
  2211 
  2212 @_docstring.interpd
  2213 class Figure(FigureBase):
  2214     """
  2215     The top level container for all the plot elements.
  2216 
  2217     Attributes
  2218     ----------
  2219     patch
  2220         The `.Rectangle` instance representing the figure background patch.
  2221 
  2222     suppressComposite
  2223         For multiple images, the figure will make composite images
  2224         depending on the renderer option_image_nocomposite function.  If
  2225         *suppressComposite* is a boolean, this will override the renderer.
  2226     """
  2227     # Remove the self._fig_callbacks properties on figure and subfigure
  2228     # after the deprecation expires.
  2229     callbacks = _api.deprecated(
  2230         "3.6", alternative=("the 'resize_event' signal in "
  2231                             "Figure.canvas.callbacks")
  2232         )(property(lambda self: self._fig_callbacks))
  2233 
  2234     def __str__(self):
  2235         return "Figure(%gx%g)" % tuple(self.bbox.size)
  2236 
  2237     def __repr__(self):
  2238         return "<{clsname} size {h:g}x{w:g} with {naxes} Axes>".format(
  2239             clsname=self.__class__.__name__,
  2240             h=self.bbox.size[0], w=self.bbox.size[1],
  2241             naxes=len(self.axes),
  2242         )
  2243 
  2244     @_api.make_keyword_only("3.6", "facecolor")
  2245     def __init__(self,
  2246           <response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 6

### RESPONSE
```
Let's look for the pickle-related methods in the figure.py file:
```

### ACTION
```
grep -n "__getstate__\|__setstate__" /testbed/lib/matplotlib/figure.py
```

### OBSERVATION
```
3015:    def __getstate__(self):
3016:        state = super().__getstate__()
3035:    def __setstate__(self, state):
```

---

## STEP 7

### RESPONSE
```
Let's examine the `__getstate__` and `__setstate__` methods in the Figure class:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/figure.py --view_range 3015 3050
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/figure.py:
  3015	    def __getstate__(self):
  3016	        state = super().__getstate__()
  3017	
  3018	        # The canvas cannot currently be pickled, but this has the benefit
  3019	        # of meaning that a figure can be detached from one canvas, and
  3020	        # re-attached to another.
  3021	        state.pop("canvas")
  3022	
  3023	        # Set cached renderer to None -- it can't be pickled.
  3024	        state["_cachedRenderer"] = None
  3025	
  3026	        # add version information to the state
  3027	        state['__mpl_version__'] = mpl.__version__
  3028	
  3029	        # check whether the figure manager (if any) is registered with pyplot
  3030	        from matplotlib import _pylab_helpers
  3031	        if self.canvas.manager in _pylab_helpers.Gcf.figs.values():
  3032	            state['_restore_to_pylab'] = True
  3033	        return state
  3034	
  3035	    def __setstate__(self, state):
  3036	        version = state.pop('__mpl_version__')
  3037	        restore_to_pylab = state.pop('_restore_to_pylab', False)
  3038	
  3039	        if version != mpl.__version__:
  3040	            _api.warn_external(
  3041	                f"This figure was saved with matplotlib version {version} and "
  3042	                f"is unlikely to function correctly.")
  3043	
  3044	        self.__dict__ = state
  3045	
  3046	        # re-initialise some of the unstored state information
  3047	        FigureCanvasBase(self)  # Set self.canvas.
  3048	
  3049	        if restore_to_pylab:
  3050	            # lazy import to avoid circularity
```

---

## STEP 8

### RESPONSE
```
Let's look at the backend_macosx.py file since the issue is specific to M1 Mac:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backends/backend_macosx.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backends/backend_macosx.py:
     1	import os
     2	
     3	import matplotlib as mpl
     4	from matplotlib import _api, cbook
     5	from matplotlib._pylab_helpers import Gcf
     6	from . import _macosx
     7	from .backend_agg import FigureCanvasAgg
     8	from matplotlib.backend_bases import (
     9	    _Backend, FigureCanvasBase, FigureManagerBase, NavigationToolbar2,
    10	    ResizeEvent, TimerBase)
    11	from matplotlib.figure import Figure
    12	from matplotlib.widgets import SubplotTool
    13	
    14	
    15	class TimerMac(_macosx.Timer, TimerBase):
    16	    """Subclass of `.TimerBase` using CFRunLoop timer events."""
    17	    # completely implemented at the C-level (in _macosx.Timer)
    18	
    19	
    20	class FigureCanvasMac(FigureCanvasAgg, _macosx.FigureCanvas, FigureCanvasBase):
    21	    # docstring inherited
    22	
    23	    # Ideally this class would be `class FCMacAgg(FCAgg, FCMac)`
    24	    # (FC=FigureCanvas) where FCMac would be an ObjC-implemented mac-specific
    25	    # class also inheriting from FCBase (this is the approach with other GUI
    26	    # toolkits).  However, writing an extension type inheriting from a Python
    27	    # base class is slightly tricky (the extension type must be a heap type),
    28	    # and we can just as well lift the FCBase base up one level, keeping it *at
    29	    # the end* to have the right method resolution order.
    30	
    31	    # Events such as button presses, mouse movements, and key presses are
    32	    # handled in C and events (MouseEvent, etc.) are triggered from there.
    33	
    34	    required_interactive_framework = "macosx"
    35	    _timer_cls = TimerMac
    36	    manager_class = _api.classproperty(lambda cls: FigureManagerMac)
    37	
    38	    def __init__(self, figure):
    39	        super().__init__(figure=figure)
    40	        self._draw_pending = False
    41	        self._is_drawing = False
    42	
    43	    def draw(self):
    44	        """Render the figure and update the macosx canvas."""
    45	        # The renderer draw is done here; delaying causes problems with code
    46	        # that uses the result of the draw() to update plot elements.
    47	        if self._is_drawing:
    48	            return
    49	        with cbook._setattr_cm(self, _is_drawing=True):
    50	            super().draw()
    51	        self.update()
    52	
    53	    def draw_idle(self):
    54	        # docstring inherited
    55	        if not (getattr(self, '_draw_pending', False) or
    56	                getattr(self, '_is_drawing', False)):
    57	            self._draw_pending = True
    58	            # Add a singleshot timer to the eventloop that will call back
    59	            # into the Python method _draw_idle to take care of the draw
    60	            self._single_shot_timer(self._draw_idle)
    61	
    62	    def _single_shot_timer(self, callback):
    63	        """Add a single shot timer with the given callback"""
    64	        # We need to explicitly stop (called from delete) the timer after
    65	        # firing, otherwise segfaults will occur when trying to deallocate
    66	        # the singleshot timers.
    67	        def callback_func(callback, timer):
    68	            callback()
    69	            del timer
    70	        timer = self.new_timer(interval=0)
    71	        timer.add_callback(callback_func, callback, timer)
    72	        timer.start()
    73	
    74	    def _draw_idle(self):
    75	        """
    76	        Draw method for singleshot timer
    77	
    78	        This draw method can be added to a singleshot timer, which can
    79	        accumulate draws while the eventloop is spinning. This method will
    80	        then only draw the first time and short-circuit the others.
    81	        """
    82	        with self._idle_draw_cntx():
    83	            if not self._draw_pending:
    84	                # Short-circuit because our draw request has already been
    85	                # taken care of
    86	                return
    87	            self._draw_pending = False
    88	            self.draw()
    89	
    90	    def blit(self, bbox=None):
    91	        # docstring inherited
    92	        super().blit(bbox)
    93	        self.update()
    94	
    95	    def resize(self, width, height):
    96	        # Size from macOS is logical pixels, dpi is physical.
    97	        scale = self.figure.dpi / self.device_pixel_ratio
    98	        width /= scale
    99	        height /= scale
   100	        self.figure.set_size_inches(width, height, forward=False)
   101	        ResizeEvent("resize_event", self)._process()
   102	        self.draw_idle()
   103	
   104	
   105	class NavigationToolbar2Mac(_macosx.NavigationToolbar2, NavigationToolbar2):
   106	
   107	    def __init__(self, canvas):
   108	        data_path = cbook._get_data_path('images')
   109	        _, tooltips, image_names, _ = zip(*NavigationToolbar2.toolitems)
   110	        _macosx.NavigationToolbar2.__init__(
   111	            self, canvas,
   112	            tuple(str(data_path / image_name) + ".pdf"
   113	                  for image_name in image_names if image_name is not None),
   114	            tuple(tooltip for tooltip in tooltips if tooltip is not None))
   115	        NavigationToolbar2.__init__(self, canvas)
   116	
   117	    def draw_rubberband(self, event, x0, y0, x1, y1):
   118	        self.canvas.set_rubberband(int(x0), int(y0), int(x1), int(y1))
   119	
   120	    def remove_rubberband(self):
   121	        self.canvas.remove_rubberband()
   122	
   123	    def save_figure(self, *args):
   124	        directory = os.path.expanduser(mpl.rcParams['savefig.directory'])
   125	        filename = _macosx.choose_save_file('Save the figure',
   126	                                            directory,
   127	                                            self.canvas.get_default_filename())
   128	        if filename is None:  # Cancel
   129	            return
   130	        # Save dir for next time, unless empty str (which means use cwd).
   131	        if mpl.rcParams['savefig.directory']:
   132	            mpl.rcParams['savefig.directory'] = os.path.dirname(filename)
   133	        self.canvas.figure.savefig(filename)
   134	
   135	    def prepare_configure_subplots(self):
   136	        toolfig = Figure(figsize=(6, 3))
   137	        canvas = FigureCanvasMac(toolfig)
   138	        toolfig.subplots_adjust(top=0.9)
   139	        # Need to keep a reference to the tool.
   140	        _tool = SubplotTool(self.canvas.figure, toolfig)
   141	        return canvas
   142	
   143	
   144	class FigureManagerMac(_macosx.FigureManager, FigureManagerBase):
   145	    _toolbar2_class = NavigationToolbar2Mac
   146	
   147	    def __init__(self, canvas, num):
   148	        self._shown = False
   149	        _macosx.FigureManager.__init__(self, canvas)
   150	        icon_path = str(cbook._get_data_path('images/matplotlib.pdf'))
   151	        _macosx.FigureManager.set_icon(icon_path)
   152	        FigureManagerBase.__init__(self, canvas, num)
   153	        if self.toolbar is not None:
   154	            self.toolbar.update()
   155	        if mpl.is_interactive():
   156	            self.show()
   157	            self.canvas.draw_idle()
   158	
   159	    def _close_button_pressed(self):
   160	        Gcf.destroy(self)
   161	        self.canvas.flush_events()
   162	
   163	    @_api.deprecated("3.6")
   164	    def close(self):
   165	        return self._close_button_pressed()
   166	
   167	    def show(self):
   168	        if not self._shown:
   169	            self._show()
   170	            self._shown = True
   171	        if mpl.rcParams["figure.raise_window"]:
   172	            self._raise()
   173	
   174	
   175	@_Backend.export
   176	class _BackendMac(_Backend):
   177	    FigureCanvas = FigureCanvasMac
   178	    FigureManager = FigureManagerMac
   179	
   180	    @staticmethod
   181	    def mainloop():
   182	        _macosx.show()
   183
```

---

## STEP 9

### RESPONSE
```
Let's also look at the figure.py file for the `dpi` property:
```

### ACTION
```
grep -n "dpi" /testbed/lib/matplotlib/figure.py | head -30
```

### OBSERVATION
```
1695:            _bbox = TransformedBbox(_bbox, self.dpi_scale_trans.inverted())
2003:    or dpi of the figure, and is confined to a prescribed region of the figure.
2070:        self.dpi_scale_trans = parent.dpi_scale_trans
2090:    def dpi(self):
2091:        return self._parent.dpi
2093:    @dpi.setter
2094:    def dpi(self, value):
2095:        self._parent.dpi = value
2097:    def get_dpi(self):
2101:        return self._parent.dpi
2103:    def set_dpi(self, val):
2111:        self._parent.dpi = val
2247:                 dpi=None,
2265:        dpi : float, default: :rc:`figure.dpi`
2369:        self._fig_callbacks = cbook.CallbackRegistry(signals=["dpi_changed"])
2392:        if dpi is None:
2393:            dpi = mpl.rcParams['figure.dpi']
2406:        self.dpi_scale_trans = Affine2D().scale(dpi)
2408:        self._dpi = dpi
2409:        self.bbox = TransformedBbox(self.bbox_inches, self.dpi_scale_trans)
2576:    def _get_dpi(self):
2577:        return self._dpi
2579:    def _set_dpi(self, dpi, forward=True):
2583:        dpi : float
2588:        if dpi == self._dpi:
2591:        self._dpi = dpi
2592:        self.dpi_scale_trans.clear().scale(dpi)
2595:        self._fig_callbacks.process('dpi_changed', self)
2597:    dpi = property(_get_dpi, _set_dpi, doc="The resolution in dots per inch.")
2725:            dpi = renderer.dpi
```

---

## STEP 10

### RESPONSE
```
Let's look at the `_set_dpi` method in the Figure class:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/figure.py --view_range 2575 2600
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/figure.py:
  2575	
  2576	    def _get_dpi(self):
  2577	        return self._dpi
  2578	
  2579	    def _set_dpi(self, dpi, forward=True):
  2580	        """
  2581	        Parameters
  2582	        ----------
  2583	        dpi : float
  2584	
  2585	        forward : bool
  2586	            Passed on to `~.Figure.set_size_inches`
  2587	        """
  2588	        if dpi == self._dpi:
  2589	            # We don't want to cause undue events in backends.
  2590	            return
  2591	        self._dpi = dpi
  2592	        self.dpi_scale_trans.clear().scale(dpi)
  2593	        w, h = self.get_size_inches()
  2594	        self.set_size_inches(w, h, forward=forward)
  2595	        self._fig_callbacks.process('dpi_changed', self)
  2596	
  2597	    dpi = property(_get_dpi, _set_dpi, doc="The resolution in dots per inch.")
  2598	
  2599	    def get_tight_layout(self):
  2600	        """Return whether `.tight_layout` is called when drawing."""
```

---

## STEP 11

### RESPONSE
```
Now, let's look at the backend_bases.py file for the `new_figure_manager_given_figure` method mentioned in the error stack trace:
```

### ACTION
```
grep -n "new_figure_manager_given_figure" /testbed/lib/matplotlib/backend_bases.py
```

### OBSERVATION
```
3507:        return cls.new_figure_manager_given_figure(num, fig)
3510:    def new_figure_manager_given_figure(cls, num, figure):
3559:                "new_figure_manager_given_figure",
```

---

## STEP 12

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backend_bases.py --view_range 3510 3520
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backend_bases.py:
  3510	    def new_figure_manager_given_figure(cls, num, figure):
  3511	        """Create a new figure manager instance for the given figure."""
  3512	        return cls.FigureCanvas.new_manager(figure, num)
  3513	
  3514	    @classmethod
  3515	    def draw_if_interactive(cls):
  3516	        if cls.mainloop is not None and is_interactive():
  3517	            manager = Gcf.get_active()
  3518	            if manager:
  3519	                manager.canvas.draw_idle()
  3520
```

---

## STEP 13

### RESPONSE
```
Based on the PR description and the code exploration, I've identified the issue. The problem is in the pickling/unpickling process of Figure objects on M1 Macs. When a figure is unpickled, its DPI is being doubled, which leads to an overflow error after multiple pickle/unpickle cycles.

The issue is likely in the `__setstate__` method of the Figure class, which doesn't properly handle the DPI value when unpickling on M1 Macs. The fix would need to ensure that the DPI value is preserved correctly during the unpickling process.

Let's look at the `FigureCanvasBase` initialization in the `__setstate__` method, as this is where the canvas is recreated during unpickling:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backend_bases.py --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backend_bases.py:
     1	"""
     2	Abstract base classes define the primitives that renderers and
     3	graphics contexts must implement to serve as a Matplotlib backend.
     4	
     5	`RendererBase`
     6	    An abstract base class to handle drawing/rendering operations.
     7	
     8	`FigureCanvasBase`
     9	    The abstraction layer that separates the `.Figure` from the backend
    10	    specific details like a user interface drawing area.
    11	
    12	`GraphicsContextBase`
    13	    An abstract base class that provides color, line styles, etc.
    14	
    15	`Event`
    16	    The base class for all of the Matplotlib event handling.  Derived classes
    17	    such as `KeyEvent` and `MouseEvent` store the meta data like keys and
    18	    buttons pressed, x and y locations in pixel and `~.axes.Axes` coordinates.
    19	
    20	`ShowBase`
    21	    The base class for the ``Show`` class of each interactive backend; the
    22	    'show' callable is then set to ``Show.__call__``.
    23	
    24	`ToolContainerBase`
    25	    The base class for the Toolbar class of each interactive backend.
    26	"""
    27	
    28	from collections import namedtuple
    29	from contextlib import ExitStack, contextmanager, nullcontext
    30	from enum import Enum, IntEnum
    31	import functools
    32	import importlib
    33	import inspect
    34	import io
    35	import itertools
    36	import logging
    37	import os
    38	import sys
    39	import time
    40	from weakref import WeakKeyDictionary
    41	
    42	import numpy as np
    43	
    44	import matplotlib as mpl
    45	from matplotlib import (
    46	    _api, backend_tools as tools, cbook, colors, _docstring, textpath,
    47	    _tight_bbox, transforms, widgets, get_backend, is_interactive, rcParams)
    48	from matplotlib._pylab_helpers import Gcf
    49	from matplotlib.backend_managers import ToolManager
    50	from matplotlib.cbook import _setattr_cm
```

---

## STEP 14

### RESPONSE
```
Let's look at the `FigureCanvasBase` class initialization:
```

### ACTION
```
grep -n "class FigureCanvasBase" -A 20 /testbed/lib/matplotlib/backend_bases.py
```

### OBSERVATION
```
1590:class FigureCanvasBase:
1591-    """
1592-    The canvas the figure renders into.
1593-
1594-    Attributes
1595-    ----------
1596-    figure : `matplotlib.figure.Figure`
1597-        A high-level figure instance.
1598-    """
1599-
1600-    # Set to one of {"qt", "gtk3", "gtk4", "wx", "tk", "macosx"} if an
1601-    # interactive framework is required, or None otherwise.
1602-    required_interactive_framework = None
1603-
1604-    # The manager class instantiated by new_manager.
1605-    # (This is defined as a classproperty because the manager class is
1606-    # currently defined *after* the canvas class, but one could also assign
1607-    # ``FigureCanvasBase.manager_class = FigureManagerBase``
1608-    # after defining both classes.)
1609-    manager_class = _api.classproperty(lambda cls: FigureManagerBase)
1610-
```

---

## STEP 15

### ACTION
```
grep -n "__init__" -A 10 /testbed/lib/matplotlib/backend_bases.py | head -20
```

### OBSERVATION
```
172:    def __init__(self):
173:        super().__init__()
174-        self._texmanager = None
175-        self._text2path = textpath.TextToPath()
176-        self._raster_depth = 0
177-        self._rasterizing = False
178-
179-    def open_group(self, s, gid=None):
180-        """
181-        Open a grouping element with label *s* and *gid* (if set) as id.
182-
183-        Only used by the SVG renderer.
--
728:    def __init__(self):
729-        self._alpha = 1.0
730-        self._forced_alpha = False  # if True, _alpha overrides A from RGBA
731-        self._antialiased = 1  # use 0, 1 not True, False for extension code
732-        self._capstyle = CapStyle('butt')
733-        self._cliprect = None
734-        self._clippath = None
```

---

## STEP 16

### ACTION
```
grep -n "def __init__" -A 10 /testbed/lib/matplotlib/backend_bases.py | grep -A 20 "FigureCanvasBase"
```

---

## STEP 17

### RESPONSE
```
Let's look at the `FigureCanvasBase` class more directly:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backend_bases.py --view_range 1590 1650
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backend_bases.py:
  1590	class FigureCanvasBase:
  1591	    """
  1592	    The canvas the figure renders into.
  1593	
  1594	    Attributes
  1595	    ----------
  1596	    figure : `matplotlib.figure.Figure`
  1597	        A high-level figure instance.
  1598	    """
  1599	
  1600	    # Set to one of {"qt", "gtk3", "gtk4", "wx", "tk", "macosx"} if an
  1601	    # interactive framework is required, or None otherwise.
  1602	    required_interactive_framework = None
  1603	
  1604	    # The manager class instantiated by new_manager.
  1605	    # (This is defined as a classproperty because the manager class is
  1606	    # currently defined *after* the canvas class, but one could also assign
  1607	    # ``FigureCanvasBase.manager_class = FigureManagerBase``
  1608	    # after defining both classes.)
  1609	    manager_class = _api.classproperty(lambda cls: FigureManagerBase)
  1610	
  1611	    events = [
  1612	        'resize_event',
  1613	        'draw_event',
  1614	        'key_press_event',
  1615	        'key_release_event',
  1616	        'button_press_event',
  1617	        'button_release_event',
  1618	        'scroll_event',
  1619	        'motion_notify_event',
  1620	        'pick_event',
  1621	        'figure_enter_event',
  1622	        'figure_leave_event',
  1623	        'axes_enter_event',
  1624	        'axes_leave_event',
  1625	        'close_event'
  1626	    ]
  1627	
  1628	    fixed_dpi = None
  1629	
  1630	    filetypes = _default_filetypes
  1631	
  1632	    @_api.classproperty
  1633	    def supports_blit(cls):
  1634	        """If this Canvas sub-class supports blitting."""
  1635	        return (hasattr(cls, "copy_from_bbox")
  1636	                and hasattr(cls, "restore_region"))
  1637	
  1638	    def __init__(self, figure=None):
  1639	        from matplotlib.figure import Figure
  1640	        self._fix_ipython_backend2gui()
  1641	        self._is_idle_drawing = True
  1642	        self._is_saving = False
  1643	        if figure is None:
  1644	            figure = Figure()
  1645	        figure.set_canvas(self)
  1646	        self.figure = figure
  1647	        self.manager = None
  1648	        self.widgetlock = widgets.LockDraw()
  1649	        self._button = None  # the button pressed
  1650	        self._key = None  # the key pressed
```

---

## STEP 18

### RESPONSE
```
Now let's look at the MacOSX backend's FigureCanvas implementation:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/backends/backend_macosx.py --view_range 20 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/backends/backend_macosx.py:
    20	class FigureCanvasMac(FigureCanvasAgg, _macosx.FigureCanvas, FigureCanvasBase):
    21	    # docstring inherited
    22	
    23	    # Ideally this class would be `class FCMacAgg(FCAgg, FCMac)`
    24	    # (FC=FigureCanvas) where FCMac would be an ObjC-implemented mac-specific
    25	    # class also inheriting from FCBase (this is the approach with other GUI
    26	    # toolkits).  However, writing an extension type inheriting from a Python
    27	    # base class is slightly tricky (the extension type must be a heap type),
    28	    # and we can just as well lift the FCBase base up one level, keeping it *at
    29	    # the end* to have the right method resolution order.
    30	
    31	    # Events such as button presses, mouse movements, and key presses are
    32	    # handled in C and events (MouseEvent, etc.) are triggered from there.
    33	
    34	    required_interactive_framework = "macosx"
    35	    _timer_cls = TimerMac
    36	    manager_class = _api.classproperty(lambda cls: FigureManagerMac)
    37	
    38	    def __init__(self, figure):
    39	        super().__init__(figure=figure)
    40	        self._draw_pending = False
    41	        self._is_drawing = False
    42	
    43	    def draw(self):
    44	        """Render the figure and update the macosx canvas."""
    45	        # The renderer draw is done here; delaying causes problems with code
    46	        # that uses the result of the draw() to update plot elements.
    47	        if self._is_drawing:
    48	            return
    49	        with cbook._setattr_cm(self, _is_drawing=True):
    50	            super().draw()
```

---

## STEP 19

### RESPONSE
```
Based on my investigation, I've identified the issue. The problem is in the pickling/unpickling process of Figure objects on M1 Macs. When a figure is unpickled, its DPI is being doubled, which leads to an overflow error after multiple pickle/unpickle cycles.

The issue is likely in the `__setstate__` method of the Figure class or in the MacOSX backend's handling of DPI during canvas initialization. The fix would need to ensure that the DPI value is preserved correctly during the unpickling process.

The specific file that needs to be modified is:
- `/testbed/lib/matplotlib/figure.py` - specifically the `__setstate__` method around line 3035

The issue is that when a figure is unpickled on an M1 Mac, the DPI is being doubled each time. This suggests that there might be a problem with how the DPI is being handled during the unpickling process, possibly related to the MacOSX backend's handling of high-DPI displays on M1 Macs.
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

## STEP 20

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/lib/matplotlib/figure.py b/lib/matplotlib/figure.py
--- a/lib/matplotlib/figure.py
+++ b/lib/matplotlib/figure.py
@@ -3023,6 +3023,9 @@ def __getstate__(self):
         # Set cached renderer to None -- it can't be pickled.
         state["_cachedRenderer"] = None
 
+        # discard any changes to the dpi due to pixel ratio changes
+        state["_dpi"] = state.get('_original_dpi', state['_dpi'])
+
         # add version information to the state
         state['__mpl_version__'] = mpl.__version__
 

```

