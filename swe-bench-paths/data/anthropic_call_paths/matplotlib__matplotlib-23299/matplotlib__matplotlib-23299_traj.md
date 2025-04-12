# TRAJECTORY ANALYSIS

## Instance ID: matplotlib__matplotlib-23299

## Problem Statement
```
[Bug]: get_backend() clears figures from Gcf.figs if they were created under rc_context
### Bug summary

calling `matplotlib.get_backend()` removes all figures from `Gcf` if the *first* figure in `Gcf.figs` was created in an `rc_context`.

### Code for reproduction

```python
import matplotlib.pyplot as plt
from matplotlib import get_backend, rc_context

# fig1 = plt.figure()  # <- UNCOMMENT THIS LINE AND IT WILL WORK
# plt.ion()            # <- ALTERNATIVELY, UNCOMMENT THIS LINE AND IT WILL ALSO WORK
with rc_context():
    fig2 = plt.figure()
before = f'{id(plt._pylab_helpers.Gcf)} {plt._pylab_helpers.Gcf.figs!r}'
get_backend()
after = f'{id(plt._pylab_helpers.Gcf)} {plt._pylab_helpers.Gcf.figs!r}'

assert before == after, '\n' + before + '\n' + after
```


### Actual outcome

```
---------------------------------------------------------------------------
AssertionError                            Traceback (most recent call last)
<ipython-input-1-fa4d099aa289> in <cell line: 11>()
      9 after = f'{id(plt._pylab_helpers.Gcf)} {plt._pylab_helpers.Gcf.figs!r}'
     10 
---> 11 assert before == after, '\n' + before + '\n' + after
     12 

AssertionError: 
94453354309744 OrderedDict([(1, <matplotlib.backends.backend_qt.FigureManagerQT object at 0x7fb33e26c220>)])
94453354309744 OrderedDict()
```

### Expected outcome

The figure should not be missing from `Gcf`.  Consequences of this are, e.g, `plt.close(fig2)` doesn't work because `Gcf.destroy_fig()` can't find it.

### Additional information

_No response_

### Operating system

Xubuntu

### Matplotlib Version

3.5.2

### Matplotlib Backend

QtAgg

### Python version

Python 3.10.4

### Jupyter version

n/a

### Installation

conda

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
/testbed/examples/showcase/bachelors_degrees_by_gender.py
/testbed/examples/showcase/firefox.py
/testbed/examples/showcase/integral.py
/testbed/examples/showcase/mandelbrot.py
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
Now let's look at the main files that might be related to the bug. Based on the PR description, we need to focus on the `get_backend()` function and how it interacts with `Gcf.figs` when figures are created under `rc_context`.

Let's first look at the `__init__.py` file where `get_backend()` is likely defined:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/__init__.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 An object-oriented plotting library.
     3 
     4 A procedural interface is provided by the companion pyplot module,
     5 which may be imported directly, e.g.::
     6 
     7     import matplotlib.pyplot as plt
     8 
     9 or using ipython::
    10 
    11     ipython
    12 
    13 at your terminal, followed by::
    14 
    15     In [1]: %matplotlib
    16     In [2]: import matplotlib.pyplot as plt
    17 
    18 at the ipython shell prompt.
    19 
    20 For the most part, direct use of the explicit object-oriented library is
    21 encouraged when programming; the implicit pyplot interface is primarily for
    22 working interactively. The exceptions to this suggestion are the pyplot
    23 functions `.pyplot.figure`, `.pyplot.subplot`, `.pyplot.subplots`, and
    24 `.pyplot.savefig`, which can greatly simplify scripting.  See
    25 :ref:`api_interfaces` for an explanation of the tradeoffs between the implicit
    26 and explicit interfaces.
    27 
    28 Modules include:
    29 
    30     :mod:`matplotlib.axes`
    31         The `~.axes.Axes` class.  Most pyplot functions are wrappers for
    32         `~.axes.Axes` methods.  The axes module is the highest level of OO
    33         access to the library.
    34 
    35     :mod:`matplotlib.figure`
    36         The `.Figure` class.
    37 
    38     :mod:`matplotlib.artist`
    39         The `.Artist` base class for all classes that draw things.
    40 
    41     :mod:`matplotlib.lines`
    42         The `.Line2D` class for drawing lines and markers.
    43 
    44     :mod:`matplotlib.patches`
    45         Classes for drawing polygons.
    46 
    47     :mod:`matplotlib.text`
    48         The `.Text` and `.Annotation` classes.
    49 
    50     :mod:`matplotlib.image`
    51         The `.AxesImage` and `.FigureImage` classes.
    52 
    53     :mod:`matplotlib.collections`
    54         Classes for efficient drawing of groups of lines or polygons.
    55 
    56     :mod:`matplotlib.colors`
    57         Color specifications and making colormaps.
    58 
    59     :mod:`matplotlib.cm`
    60         Colormaps, and the `.ScalarMappable` mixin class for providing color
    61         mapping functionality to other classes.
    62 
    63     :mod:`matplotlib.ticker`
    64         Calculation of tick mark locations and formatting of tick labels.
    65 
    66     :mod:`matplotlib.backends`
    67         A subpackage with modules for various GUI libraries and output formats.
    68 
    69 The base matplotlib namespace includes:
    70 
    71     `~matplotlib.rcParams`
    72         Default configuration settings; their defaults may be overridden using
    73         a :file:`matplotlibrc` file.
    74 
    75     `~matplotlib.use`
    76         Setting the Matplotlib backend.  This should be called before any
    77         figure is created, because it is not possible to switch between
    78         different GUI backends after that.
    79 
    80 Matplotlib was initially written by John D. Hunter (1968-2012) and is now
    81 developed and maintained by a host of others.
    82 
    83 Occasionally the internal documentation (python docstrings) will refer
    84 to MATLAB&reg;, a registered trademark of The MathWorks, Inc.
    85 
    86 """
    87 
    88 import atexit
    89 from collections import namedtuple
    90 from collections.abc import MutableMapping
    91 import contextlib
    92 import functools
    93 import importlib
    94 import inspect
    95 from inspect import Parameter
    96 import locale
    97 import logging
    98 import os
    99 from pathlib import Path
   100 import pprint
   101 import re
   102 import shutil
   103 import subprocess
   104 import sys
   105 import tempfile
   106 import warnings
   107 
   108 import numpy
   109 from packaging.version import parse as parse_version
   110 
   111 # cbook must import matplotlib only within function
   112 # definitions, so it is safe to import from it here.
   113 from . import _api, _version, cbook, _docstring, rcsetup
   114 from matplotlib.cbook import sanitize_sequence
   115 from matplotlib._api import MatplotlibDeprecationWarning
   116 from matplotlib.rcsetup import validate_backend, cycler
   117 
   118 
   119 _log = logging.getLogger(__name__)
   120 
   121 __bibtex__ = r"""@Article{Hunter:2007,
   122   Author    = {Hunter, J. D.},
   123   Title     = {Matplotlib: A 2D graphics environment},
   124   Journal   = {Computing in Science \& Engineering},
   125   Volume    = {9},
   126   Number    = {3},
   127   Pages     = {90--95},
   128   abstract  = {Matplotlib is a 2D graphics package used for Python
   129   for application development, interactive scripting, and
   130   publication-quality image generation across user
   131   interfaces and operating systems.},
   132   publisher = {IEEE COMPUTER SOC},
   133   year      = 2007
   134 }"""
   135 
   136 # modelled after sys.version_info
   137 _VersionInfo = namedtuple('_VersionInfo',
   138                           'major, minor, micro, releaselevel, serial')
   139 
   140 
   141 def _parse_to_version_info(version_str):
   142 ... eliding lines 142-162 ...
   163 
   164 
   165 def _get_version():
   166 ... eliding lines 166-182 ...
   183 
   184 
   185 @_api.caching_module_getattr
   186 class __getattr__:
   187     __version__ = property(lambda self: _get_version())
   188     __version_info__ = property(
   189         lambda self: _parse_to_version_info(self.__version__))
   190     # module-level deprecations
   191     URL_REGEX = _api.deprecated("3.5", obj_type="")(property(
   192         lambda self: re.compile(r'^http://|^https://|^ftp://|^file:')))
   193 
   194 
   195 def _check_versions():
   196 
   197     # Quickfix to ensure Microsoft Visual C++ redistributable
   198     # DLLs are loaded before importing kiwisolver
   199 ... eliding lines 199-211 ...
   212 
   213 
   214 _check_versions()
   215 
   216 
   217 # The decorator ensures this always returns the same handler (and it is only
   218 # attached once).
   219 @functools.lru_cache()
   220 def _ensure_handler():
   221 ... eliding lines 221-230 ...
   231 
   232 
   233 def set_loglevel(level):
   234 ... eliding lines 234-253 ...
   254 
   255 
   256 def _logged_cached(fmt, func=None):
   257 ... eliding lines 257-284 ...
   277 ... eliding lines 277-282 ...
   285 
   286 
   287 _ExecInfo = namedtuple("_ExecInfo", "executable raw_version version")
   288 
   289 
   290 class ExecutableNotFoundError(FileNotFoundError):
   291     """
   292     Error raised when an executable that Matplotlib optionally
   293     depends on can't be found.
   294     """
   295     pass
   296 
   297 
   298 @functools.lru_cache()
   299 def _get_executable_info(name):
   300 ... eliding lines 300-436 ...
   338 ... eliding lines 338-361 ...
   437 
   438 
   439 @_api.deprecated("3.6", alternative="Vendor the code")
   440 def checkdep_usetex(s):
   441 ... eliding lines 441-456 ...
   457 
   458 
   459 def _get_xdg_config_dir():
   460 ... eliding lines 460-466 ...
   467 
   468 
   469 def _get_xdg_cache_dir():
   470 ... eliding lines 470-475 ...
   476 
   477 
   478 def _get_config_or_cache_dir(xdg_base_getter):
   479 ... eliding lines 479-507 ...
   508 
   509 
   510 @_logged_cached('CONFIGDIR=%s')
   511 def get_configdir():
   512 ... eliding lines 512-526 ...
   527 
   528 
   529 @_logged_cached('CACHEDIR=%s')
   530 def get_cachedir():
   531 ... eliding lines 531-537 ...
   538 
   539 
   540 @_logged_cached('matplotlib data path: %s')
   541 def get_data_path():
   542     """Return the path to Matplotlib data."""
   543     return str(Path(__file__).with_name("mpl-data"))
   544 
   545 
   546 def matplotlib_fname():
   547 ... eliding lines 547-588 ...
   572 ... eliding lines 572-581 ...
   589 
   590 
   591 # rcParams deprecated and automatically mapped to another key.
   592 # Values are tuples of (version, new_name, f_old2new, f_new2old).
   593 _deprecated_map = {}
   594 # rcParams deprecated; some can manually be mapped to another key.
   595 # Values are tuples of (version, new_name_or_None).
   596 _deprecated_ignore_map = {}
   597 # rcParams deprecated; can use None to suppress warnings; remain actually
   598 # listed in the rcParams.
   599 # Values are tuples of (version,)
   600 _deprecated_remain_as_none = {}
   601 
   602 
   603 @_docstring.Substitution(
   604     "\n".join(map("- {}".format, sorted(rcsetup._validators, key=str.lower)))
   605 )
   606 class RcParams(MutableMapping, dict):
   607     """
   608     A dictionary object including validation.
   609 
   610     Validating functions are defined and associated with rc parameters in
   611     :mod:`matplotlib.rcsetup`.
   612 
   613     The list of rcParams is:
   614 
   615     %s
   616 
   617     See Also
   618     --------
   619     :ref:`customizing-with-matplotlibrc-files`
   620     """
   621 
   622     validate = rcsetup._validators
   623 
   624     # validate values on the way in
   625     def __init__(self, *args, **kwargs):
   626         self.update(*args, **kwargs)
   627 
   628     def __setitem__(self, key, val):
   629 ... eliding lines 629-656 ...
   657 
   658     def __getitem__(self, key):
   659 ... eliding lines 659-679 ...
   680 
   681     def _get_backend_or_none(self):
   682         """Get the requested backend, if any, without triggering resolution."""
   683         backend = dict.__getitem__(self, "backend")
   684         return None if backend is rcsetup._auto_backend_sentinel else backend
   685 
   686     def __repr__(self):
   687 ... eliding lines 687-693 ...
   694 
   695     def __str__(self):
   696         return '\n'.join(map('{0[0]}: {0[1]}'.format, sorted(self.items())))
   697 
   698     def __iter__(self):
   699         """Yield sorted list of keys."""
   700         with _api.suppress_matplotlib_deprecation_warning():
   701             yield from sorted(dict.__iter__(self))
   702 
   703     def __len__(self):
   704         return dict.__len__(self)
   705 
   706     def find_all(self, pattern):
   707 ... eliding lines 707-720 ...
   721 
   722     def copy(self):
   723         rccopy = RcParams()
   724         for k in self:  # Skip deprecations and revalidation.
   725             dict.__setitem__(rccopy, k, dict.__getitem__(self, k))
   726         return rccopy
   727 
   728 
   729 def rc_params(fail_on_error=False):
   730     """Construct a `RcParams` instance from the default Matplotlib rc file."""
   731     return rc_params_from_file(matplotlib_fname(), fail_on_error)
   732 
   733 
   734 @_api.deprecated("3.5")
   735 def is_url(filename):
   736     """Return whether *filename* is an http, https, ftp, or file URL path."""
   737     return __getattr__("URL_REGEX").match(filename) is not None
   738 
   739 
   740 @functools.lru_cache()
   741 def _get_ssl_context():
   742 ... eliding lines 742-748 ...
   749 
   750 
   751 @contextlib.contextmanager
   752 def _open_file_or_url(fname):
   753 ... eliding lines 753-766 ...
   767 
   768 
   769 def _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False):
   770 ... eliding lines 770-843 ...
   844 
   845 
   846 def rc_params_from_file(fname, fail_on_error=False, use_default_template=True):
   847 ... eliding lines 847-879 ...
   880 
   881 
   882 # When constructing the global instances, we need to perform certain updates
   883 # by explicitly calling the superclass (dict.update, dict.items) to avoid
   884 # triggering resolution of _auto_backend_sentinel.
   885 rcParamsDefault = _rc_params_in_file(
   886     cbook._get_data_path("matplotlibrc"),
   887     # Strip leading comment.
   888     transform=lambda line: line[1:] if line.startswith("#") else line,
   889     fail_on_error=True)
   890 dict.update(rcParamsDefault, rcsetup._hardcoded_defaults)
   891 # Normally, the default matplotlibrc file contains *no* entry for backend (the
   892 # corresponding line starts with ##, not #; we fill on _auto_backend_sentinel
   893 # in that case.  However, packagers can set a different default backend
   894 # (resulting in a normal `#backend: foo` line) in which case we should *not*
   895 # fill in _auto_backend_sentinel.
   896 dict.setdefault(rcParamsDefault, "backend", rcsetup._auto_backend_sentinel)
   897 rcParams = RcParams()  # The global instance.
   898 dict.update(rcParams, dict.items(rcParamsDefault))
   899 dict.update(rcParams, _rc_params_in_file(matplotlib_fname()))
   900 rcParamsOrig = rcParams.copy()
   901 with _api.suppress_matplotlib_deprecation_warning():
   902     # This also checks that all rcParams are indeed listed in the template.
   903     # Assigning to rcsetup.defaultParams is left only for backcompat.
   904     defaultParams = rcsetup.defaultParams = {
   905         # We want to resolve deprecated rcParams, but not backend...
   906         key: [(rcsetup._auto_backend_sentinel if key == "backend" else
   907                rcParamsDefault[key]),
   908               validator]
   909         for key, validator in rcsetup._validators.items()}
   910 if rcParams['axes.formatter.use_locale']:
   911     locale.setlocale(locale.LC_ALL, '')
   912 
   913 
   914 def rc(group, **kwargs):
   915 ... eliding lines 915-987 ...
   988 
   989 
   990 def rcdefaults():
   991 ... eliding lines 991-1012 ...
  1013 
  1014 
  1015 def rc_file_defaults():
  1016 ... eliding lines 1016-1027 ...
  1028 
  1029 
  1030 def rc_file(fname, *, use_default_template=True):
  1031 ... eliding lines 1031-1054 ...
  1055 
  1056 
  1057 @contextlib.contextmanager
  1058 def rc_context(rc=None, fname=None):
  1059 ... eliding lines 1059-1098 ...
  1099 
  1100 
  1101 def use(backend, *, force=True):
  1102 ... eliding lines 1102-1163 ...
  1164 
  1165 
  1166 if os.environ.get('MPLBACKEND'):
  1167     rcParams['backend'] = os.environ.get('MPLBACKEND')
  1168 
  1169 
  1170 def get_backend():
  1171 ... eliding lines 1171-1178 ...
  1179 
  1180 
  1181 def interactive(b):
  1182     """
  1183     Set whether to redraw after every plotting command (e.g. `.pyplot.xlabel`).
  1184     """
  1185     rcParams['interactive'] = b
  1186 
  1187 
  1188 def is_interactive():
  1189 ... eliding lines 1189-1197 ...
  1198 
  1199 
  1200 default_test_modules = [
  1201     'matplotlib.tests',
  1202     'mpl_toolkits.tests',
  1203 ]
  1204 
  1205 
  1206 def _init_tests():
  1207     # The version of FreeType to install locally for running the
  1208     # tests.  This must match the value in `setupext.py`
  1209 ... eliding lines 1209-1221 ...
  1222 
  1223 
  1224 @_api.deprecated("3.5", alternative='pytest')
  1225 def test(verbosity=None, coverage=False, **kwargs):
  1226 ... eliding lines 1226-1270 ...
  1271 
  1272 
  1273 test.__test__ = False  # pytest: this function is not a test
  1274 
  1275 
  1276 def _replacer(data, value):
  1277 ... eliding lines 1277-1289 ...
  1290 
  1291 
  1292 def _label_from_arg(y, default_name):
  1293 ... eliding lines 1293-1298 ...
  1299 
  1300 
  1301 def _add_data_doc(docstring, replace_names):
  1302 ... eliding lines 1302-1342 ...
  1343 
  1344 
  1345 def _preprocess_data(func=None, *, replace_names=None, label_namer=None):
  1346 ... eliding lines 1346-1449 ...
  1418 ... eliding lines 1418-1445 ...
  1450 
  1451 
  1452 _log.debug('interactive is %s', is_interactive())
  1453 _log.debug('platform is %s', sys.platform)
  1454 
  1455 
  1456 # workaround: we must defer colormaps import to after loading rcParams, because
  1457 # colormap creation depends on rcParams
  1458 from matplotlib.cm import _colormaps as colormaps
  1459 from matplotlib.colors import _color_sequences as color_sequences
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the `get_backend()` function in the `__init__.py` file:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/__init__.py --view_range 1170 1178
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/__init__.py:
  1170	def get_backend():
  1171	    """
  1172	    Return the name of the current backend.
  1173	
  1174	    See Also
  1175	    --------
  1176	    matplotlib.use
  1177	    """
  1178	    return rcParams['backend']
```

---

## STEP 5

### RESPONSE
```
Now let's look at the `_pylab_helpers.py` file which contains the `Gcf` class mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/_pylab_helpers.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/_pylab_helpers.py:
     1	"""
     2	Manage figures for the pyplot interface.
     3	"""
     4	
     5	import atexit
     6	from collections import OrderedDict
     7	import gc
     8	
     9	
    10	class Gcf:
    11	    """
    12	    Singleton to maintain the relation between figures and their managers, and
    13	    keep track of and "active" figure and manager.
    14	
    15	    The canvas of a figure created through pyplot is associated with a figure
    16	    manager, which handles the interaction between the figure and the backend.
    17	    pyplot keeps track of figure managers using an identifier, the "figure
    18	    number" or "manager number" (which can actually be any hashable value);
    19	    this number is available as the :attr:`number` attribute of the manager.
    20	
    21	    This class is never instantiated; it consists of an `OrderedDict` mapping
    22	    figure/manager numbers to managers, and a set of class methods that
    23	    manipulate this `OrderedDict`.
    24	
    25	    Attributes
    26	    ----------
    27	    figs : OrderedDict
    28	        `OrderedDict` mapping numbers to managers; the active manager is at the
    29	        end.
    30	    """
    31	
    32	    figs = OrderedDict()
    33	
    34	    @classmethod
    35	    def get_fig_manager(cls, num):
    36	        """
    37	        If manager number *num* exists, make it the active one and return it;
    38	        otherwise return *None*.
    39	        """
    40	        manager = cls.figs.get(num, None)
    41	        if manager is not None:
    42	            cls.set_active(manager)
    43	        return manager
    44	
    45	    @classmethod
    46	    def destroy(cls, num):
    47	        """
    48	        Destroy manager *num* -- either a manager instance or a manager number.
    49	
    50	        In the interactive backends, this is bound to the window "destroy" and
    51	        "delete" events.
    52	
    53	        It is recommended to pass a manager instance, to avoid confusion when
    54	        two managers share the same number.
    55	        """
    56	        if all(hasattr(num, attr) for attr in ["num", "destroy"]):
    57	            manager = num
    58	            if cls.figs.get(manager.num) is manager:
    59	                cls.figs.pop(manager.num)
    60	        else:
    61	            try:
    62	                manager = cls.figs.pop(num)
    63	            except KeyError:
    64	                return
    65	        if hasattr(manager, "_cidgcf"):
    66	            manager.canvas.mpl_disconnect(manager._cidgcf)
    67	        manager.destroy()
    68	        del manager, num
    69	        # Full cyclic garbage collection may be too expensive to do on every
    70	        # figure destruction, so we collect only the youngest two generations.
    71	        # see: https://github.com/matplotlib/matplotlib/pull/3045
    72	        gc.collect(1)
    73	
    74	    @classmethod
    75	    def destroy_fig(cls, fig):
    76	        """Destroy figure *fig*."""
    77	        num = next((manager.num for manager in cls.figs.values()
    78	                    if manager.canvas.figure == fig), None)
    79	        if num is not None:
    80	            cls.destroy(num)
    81	
    82	    @classmethod
    83	    def destroy_all(cls):
    84	        """Destroy all figures."""
    85	        # Reimport gc in case the module globals have already been removed
    86	        # during interpreter shutdown.
    87	        import gc
    88	        for manager in list(cls.figs.values()):
    89	            manager.canvas.mpl_disconnect(manager._cidgcf)
    90	            manager.destroy()
    91	        cls.figs.clear()
    92	        gc.collect(1)
    93	
    94	    @classmethod
    95	    def has_fignum(cls, num):
    96	        """Return whether figure number *num* exists."""
    97	        return num in cls.figs
    98	
    99	    @classmethod
   100	    def get_all_fig_managers(cls):
   101	        """Return a list of figure managers."""
   102	        return list(cls.figs.values())
   103	
   104	    @classmethod
   105	    def get_num_fig_managers(cls):
   106	        """Return the number of figures being managed."""
   107	        return len(cls.figs)
   108	
   109	    @classmethod
   110	    def get_active(cls):
   111	        """Return the active manager, or *None* if there is no manager."""
   112	        return next(reversed(cls.figs.values())) if cls.figs else None
   113	
   114	    @classmethod
   115	    def _set_new_active_manager(cls, manager):
   116	        """Adopt *manager* into pyplot and make it the active manager."""
   117	        if not hasattr(manager, "_cidgcf"):
   118	            manager._cidgcf = manager.canvas.mpl_connect(
   119	                "button_press_event", lambda event: cls.set_active(manager))
   120	        fig = manager.canvas.figure
   121	        fig.number = manager.num
   122	        label = fig.get_label()
   123	        if label:
   124	            manager.set_window_title(label)
   125	        cls.set_active(manager)
   126	
   127	    @classmethod
   128	    def set_active(cls, manager):
   129	        """Make *manager* the active manager."""
   130	        cls.figs[manager.num] = manager
   131	        cls.figs.move_to_end(manager.num)
   132	
   133	    @classmethod
   134	    def draw_all(cls, force=False):
   135	        """
   136	        Redraw all stale managed figures, or, if *force* is True, all managed
   137	        figures.
   138	        """
   139	        for manager in cls.get_all_fig_managers():
   140	            if force or manager.canvas.figure.stale:
   141	                manager.canvas.draw_idle()
   142	
   143	
   144	atexit.register(Gcf.destroy_all)
   145
```

---

## STEP 6

### RESPONSE
```
Let's also look at the `pyplot.py` file since it's mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
     1	# Note: The first part of this file can be modified in place, but the latter
     2	# part is autogenerated by the boilerplate.py script.
     3	
     4	"""
     5	`matplotlib.pyplot` is a state-based interface to matplotlib. It provides
     6	an implicit,  MATLAB-like, way of plotting.  It also opens figures on your
     7	screen, and acts as the figure GUI manager.
     8	
     9	pyplot is mainly intended for interactive plots and simple cases of
    10	programmatic plot generation::
    11	
    12	    import numpy as np
    13	    import matplotlib.pyplot as plt
    14	
    15	    x = np.arange(0, 5, 0.1)
    16	    y = np.sin(x)
    17	    plt.plot(x, y)
    18	
    19	The explicit object-oriented API is recommended for complex plots, though
    20	pyplot is still usually used to create the figure and often the axes in the
    21	figure. See `.pyplot.figure`, `.pyplot.subplots`, and
    22	`.pyplot.subplot_mosaic` to create figures, and
    23	:doc:`Axes API </api/axes_api>` for the plotting methods on an Axes::
    24	
    25	    import numpy as np
    26	    import matplotlib.pyplot as plt
    27	
    28	    x = np.arange(0, 5, 0.1)
    29	    y = np.sin(x)
    30	    fig, ax = plt.subplots()
    31	    ax.plot(x, y)
    32	
    33	
    34	See :ref:`api_interfaces` for an explanation of the tradeoffs between the
    35	implicit and explicit interfaces.
    36	"""
    37	
    38	from enum import Enum
    39	import functools
    40	import importlib
    41	import inspect
    42	import logging
    43	from numbers import Number
    44	import re
    45	import sys
    46	import threading
    47	import time
    48	
    49	from cycler import cycler
    50	import matplotlib
    51	import matplotlib.colorbar
    52	import matplotlib.image
    53	from matplotlib import _api
    54	from matplotlib import rcsetup, style
    55	from matplotlib import _pylab_helpers, interactive
    56	from matplotlib import cbook
    57	from matplotlib import _docstring
    58	from matplotlib.backend_bases import FigureCanvasBase, MouseButton
    59	from matplotlib.figure import Figure, FigureBase, figaspect
    60	from matplotlib.gridspec import GridSpec, SubplotSpec
    61	from matplotlib import rcParams, rcParamsDefault, get_backend, rcParamsOrig
    62	from matplotlib.rcsetup import interactive_bk as _interactive_bk
    63	from matplotlib.artist import Artist
    64	from matplotlib.axes import Axes, Subplot
    65	from matplotlib.projections import PolarAxes
    66	from matplotlib import mlab  # for detrend_none, window_hanning
    67	from matplotlib.scale import get_scale_names
    68	
    69	from matplotlib import cm
    70	from matplotlib.cm import _colormaps as colormaps, get_cmap, register_cmap
    71	from matplotlib.colors import _color_sequences as color_sequences
    72	
    73	import numpy as np
    74	
    75	# We may not need the following imports here:
    76	from matplotlib.colors import Normalize
    77	from matplotlib.lines import Line2D
    78	from matplotlib.text import Text, Annotation
    79	from matplotlib.patches import Polygon, Rectangle, Circle, Arrow
    80	from matplotlib.widgets import Button, Slider, Widget
    81	
    82	from .ticker import (
    83	    TickHelper, Formatter, FixedFormatter, NullFormatter, FuncFormatter,
    84	    FormatStrFormatter, ScalarFormatter, LogFormatter, LogFormatterExponent,
    85	    LogFormatterMathtext, Locator, IndexLocator, FixedLocator, NullLocator,
    86	    LinearLocator, LogLocator, AutoLocator, MultipleLocator, MaxNLocator)
    87	
    88	_log = logging.getLogger(__name__)
    89	
    90	
    91	def _copy_docstring_and_deprecators(method, func=None):
    92	    if func is None:
    93	        return functools.partial(_copy_docstring_and_deprecators, method)
    94	    decorators = [_docstring.copy(method)]
    95	    # Check whether the definition of *method* includes @_api.rename_parameter
    96	    # or @_api.make_keyword_only decorators; if so, propagate them to the
    97	    # pyplot wrapper as well.
    98	    while getattr(method, "__wrapped__", None) is not None:
    99	        decorator = _api.deprecation.DECORATORS.get(method)
   100	        if decorator:
```

---

## STEP 7

### RESPONSE
```
Let's look at the `figure` function in `pyplot.py` since it's related to figure creation:
```

### ACTION
```
grep -n "def figure" /testbed/lib/matplotlib/pyplot.py | head -1
```

### OBSERVATION
```
697:def figure(num=None,  # autoincrement if None, else integer from 1-N
```

---

## STEP 8

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 697 750
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
   697	def figure(num=None,  # autoincrement if None, else integer from 1-N
   698	           figsize=None,  # defaults to rc figure.figsize
   699	           dpi=None,  # defaults to rc figure.dpi
   700	           facecolor=None,  # defaults to rc figure.facecolor
   701	           edgecolor=None,  # defaults to rc figure.edgecolor
   702	           frameon=True,
   703	           FigureClass=Figure,
   704	           clear=False,
   705	           **kwargs
   706	           ):
   707	    """
   708	    Create a new figure, or activate an existing figure.
   709	
   710	    Parameters
   711	    ----------
   712	    num : int or str or `.Figure` or `.SubFigure`, optional
   713	        A unique identifier for the figure.
   714	
   715	        If a figure with that identifier already exists, this figure is made
   716	        active and returned. An integer refers to the ``Figure.number``
   717	        attribute, a string refers to the figure label.
   718	
   719	        If there is no figure with the identifier or *num* is not given, a new
   720	        figure is created, made active and returned.  If *num* is an int, it
   721	        will be used for the ``Figure.number`` attribute, otherwise, an
   722	        auto-generated integer value is used (starting at 1 and incremented
   723	        for each new figure). If *num* is a string, the figure label and the
   724	        window title is set to this value.  If num is a ``SubFigure``, its
   725	        parent ``Figure`` is activated.
   726	
   727	    figsize : (float, float), default: :rc:`figure.figsize`
   728	        Width, height in inches.
   729	
   730	    dpi : float, default: :rc:`figure.dpi`
   731	        The resolution of the figure in dots-per-inch.
   732	
   733	    facecolor : color, default: :rc:`figure.facecolor`
   734	        The background color.
   735	
   736	    edgecolor : color, default: :rc:`figure.edgecolor`
   737	        The border color.
   738	
   739	    frameon : bool, default: True
   740	        If False, suppress drawing the figure frame.
   741	
   742	    FigureClass : subclass of `~matplotlib.figure.Figure`
   743	        If set, an instance of this subclass will be created, rather than a
   744	        plain `.Figure`.
   745	
   746	    clear : bool, default: False
   747	        If True and the figure already exists, then it is cleared.
   748	
   749	    layout : {'constrained', 'tight', `.LayoutEngine`, None}, default: None
   750	        The layout mechanism for positioning of plot elements to avoid
```

---

## STEP 9

### RESPONSE
```
Let's continue looking at the `figure` function:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 750 800
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
   750	        The layout mechanism for positioning of plot elements to avoid
   751	        overlapping Axes decorations (labels, ticks, etc). Note that layout
   752	        managers can measurably slow down figure display. Defaults to *None*
   753	        (but see the documentation of the `.Figure` constructor regarding the
   754	        interaction with rcParams).
   755	
   756	    **kwargs
   757	        Additional keyword arguments are passed to the `.Figure` constructor.
   758	
   759	    Returns
   760	    -------
   761	    `~matplotlib.figure.Figure`
   762	
   763	    Notes
   764	    -----
   765	    Newly created figures will be passed to the
   766	    `~.backend_template.new_figure_manager` function provided by the current
   767	    backend, which will install a canvas and a manager on the figure.
   768	
   769	    If you are creating many figures, make sure you explicitly call
   770	    `.pyplot.close` on the figures you are not using, because this will
   771	    enable pyplot to properly clean up the memory.
   772	
   773	    `~matplotlib.rcParams` defines the default values, which can be modified
   774	    in the matplotlibrc file.
   775	    """
   776	    if isinstance(num, FigureBase):
   777	        if num.canvas.manager is None:
   778	            raise ValueError("The passed figure is not managed by pyplot")
   779	        _pylab_helpers.Gcf.set_active(num.canvas.manager)
   780	        return num.figure
   781	
   782	    allnums = get_fignums()
   783	    next_num = max(allnums) + 1 if allnums else 1
   784	    fig_label = ''
   785	    if num is None:
   786	        num = next_num
   787	    elif isinstance(num, str):
   788	        fig_label = num
   789	        all_labels = get_figlabels()
   790	        if fig_label not in all_labels:
   791	            if fig_label == 'all':
   792	                _api.warn_external("close('all') closes all existing figures.")
   793	            num = next_num
   794	        else:
   795	            inum = all_labels.index(fig_label)
   796	            num = allnums[inum]
   797	    else:
   798	        num = int(num)  # crude validation of num argument
   799	
   800	    manager = _pylab_helpers.Gcf.get_fig_manager(num)
```

---

## STEP 10

### RESPONSE
```
Let's continue looking at the `figure` function:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 800 850
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
   800	    manager = _pylab_helpers.Gcf.get_fig_manager(num)
   801	    if manager is None:
   802	        max_open_warning = rcParams['figure.max_open_warning']
   803	        if len(allnums) == max_open_warning >= 1:
   804	            _api.warn_external(
   805	                f"More than {max_open_warning} figures have been opened. "
   806	                f"Figures created through the pyplot interface "
   807	                f"(`matplotlib.pyplot.figure`) are retained until explicitly "
   808	                f"closed and may consume too much memory. (To control this "
   809	                f"warning, see the rcParam `figure.max_open_warning`).",
   810	                RuntimeWarning)
   811	
   812	        manager = new_figure_manager(
   813	            num, figsize=figsize, dpi=dpi,
   814	            facecolor=facecolor, edgecolor=edgecolor, frameon=frameon,
   815	            FigureClass=FigureClass, **kwargs)
   816	        fig = manager.canvas.figure
   817	        if fig_label:
   818	            fig.set_label(fig_label)
   819	
   820	        _pylab_helpers.Gcf._set_new_active_manager(manager)
   821	
   822	        # make sure backends (inline) that we don't ship that expect this
   823	        # to be called in plotting commands to make the figure call show
   824	        # still work.  There is probably a better way to do this in the
   825	        # FigureManager base class.
   826	        draw_if_interactive()
   827	
   828	        if _REPL_DISPLAYHOOK is _ReplDisplayHook.PLAIN:
   829	            fig.stale_callback = _auto_draw_if_interactive
   830	
   831	    if clear:
   832	        manager.canvas.figure.clear()
   833	
   834	    return manager.canvas.figure
   835	
   836	
   837	def _auto_draw_if_interactive(fig, val):
   838	    """
   839	    An internal helper function for making sure that auto-redrawing
   840	    works as intended in the plain python repl.
   841	
   842	    Parameters
   843	    ----------
   844	    fig : Figure
   845	        A figure object which is assumed to be associated with a canvas
   846	    """
   847	    if (val and matplotlib.is_interactive()
   848	            and not fig.canvas.is_saving()
   849	            and not fig.canvas._is_idle_drawing):
   850	        # Some artists can mark themselves as stale in the middle of drawing
```

---

## STEP 11

### RESPONSE
```
Now let's look at the `rc_context` function in `__init__.py` since it's mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/__init__.py --view_range 1058 1098
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/__init__.py:
  1058	def rc_context(rc=None, fname=None):
  1059	    """
  1060	    Return a context manager for temporarily changing rcParams.
  1061	
  1062	    Parameters
  1063	    ----------
  1064	    rc : dict
  1065	        The rcParams to temporarily set.
  1066	    fname : str or path-like
  1067	        A file with Matplotlib rc settings. If both *fname* and *rc* are given,
  1068	        settings from *rc* take precedence.
  1069	
  1070	    See Also
  1071	    --------
  1072	    :ref:`customizing-with-matplotlibrc-files`
  1073	
  1074	    Examples
  1075	    --------
  1076	    Passing explicit values via a dict::
  1077	
  1078	        with mpl.rc_context({'interactive': False}):
  1079	            fig, ax = plt.subplots()
  1080	            ax.plot(range(3), range(3))
  1081	            fig.savefig('example.png')
  1082	            plt.close(fig)
  1083	
  1084	    Loading settings from a file::
  1085	
  1086	         with mpl.rc_context(fname='print.rc'):
  1087	             plt.plot(x, y)  # uses 'print.rc'
  1088	
  1089	    """
  1090	    orig = rcParams.copy()
  1091	    try:
  1092	        if fname:
  1093	            rc_file(fname)
  1094	        if rc:
  1095	            rcParams.update(rc)
  1096	        yield
  1097	    finally:
  1098	        dict.update(rcParams, orig)  # Revert to the original rcs.
```

---

## STEP 12

### RESPONSE
```
Let's look at the backend resolution mechanism in `__init__.py`:
```

### ACTION
```
grep -n "def _get_backend_or_none" /testbed/lib/matplotlib/__init__.py
```

### OBSERVATION
```
681:    def _get_backend_or_none(self):
```

---

## STEP 13

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/__init__.py --view_range 681 684
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/__init__.py:
   681	    def _get_backend_or_none(self):
   682	        """Get the requested backend, if any, without triggering resolution."""
   683	        backend = dict.__getitem__(self, "backend")
   684	        return None if backend is rcsetup._auto_backend_sentinel else backend
```

---

## STEP 14

### RESPONSE
```
Let's look at the `use` function in `__init__.py` since it's related to backend selection:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/__init__.py --view_range 1101 1163
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/__init__.py:
  1101	def use(backend, *, force=True):
  1102	    """
  1103	    Select the backend used for rendering and GUI integration.
  1104	
  1105	    Parameters
  1106	    ----------
  1107	    backend : str
  1108	        The backend to switch to.  This can either be one of the standard
  1109	        backend names, which are case-insensitive:
  1110	
  1111	        - interactive backends:
  1112	          GTK3Agg, GTK3Cairo, GTK4Agg, GTK4Cairo, MacOSX, nbAgg, QtAgg,
  1113	          QtCairo, TkAgg, TkCairo, WebAgg, WX, WXAgg, WXCairo, Qt5Agg, Qt5Cairo
  1114	
  1115	        - non-interactive backends:
  1116	          agg, cairo, pdf, pgf, ps, svg, template
  1117	
  1118	        or a string of the form: ``module://my.module.name``.
  1119	
  1120	        Switching to an interactive backend is not possible if an unrelated
  1121	        event loop has already been started (e.g., switching to GTK3Agg if a
  1122	        TkAgg window has already been opened).  Switching to a non-interactive
  1123	        backend is always possible.
  1124	
  1125	    force : bool, default: True
  1126	        If True (the default), raise an `ImportError` if the backend cannot be
  1127	        set up (either because it fails to import, or because an incompatible
  1128	        GUI interactive framework is already running); if False, silently
  1129	        ignore the failure.
  1130	
  1131	    See Also
  1132	    --------
  1133	    :ref:`backends`
  1134	    matplotlib.get_backend
  1135	    """
  1136	    name = validate_backend(backend)
  1137	    # don't (prematurely) resolve the "auto" backend setting
  1138	    if rcParams._get_backend_or_none() == name:
  1139	        # Nothing to do if the requested backend is already set
  1140	        pass
  1141	    else:
  1142	        # if pyplot is not already imported, do not import it.  Doing
  1143	        # so may trigger a `plt.switch_backend` to the _default_ backend
  1144	        # before we get a chance to change to the one the user just requested
  1145	        plt = sys.modules.get('matplotlib.pyplot')
  1146	        # if pyplot is imported, then try to change backends
  1147	        if plt is not None:
  1148	            try:
  1149	                # we need this import check here to re-raise if the
  1150	                # user does not have the libraries to support their
  1151	                # chosen backend installed.
  1152	                plt.switch_backend(name)
  1153	            except ImportError:
  1154	                if force:
  1155	                    raise
  1156	        # if we have not imported pyplot, then we can set the rcParam
  1157	        # value which will be respected when the user finally imports
  1158	        # pyplot
  1159	        else:
  1160	            rcParams['backend'] = backend
  1161	    # if the user has asked for a given backend, do not helpfully
  1162	    # fallback
  1163	    rcParams['backend_fallback'] = False
```

---

## STEP 15

### RESPONSE
```
Let's look at the `switch_backend` function in `pyplot.py`:
```

### ACTION
```
grep -n "def switch_backend" /testbed/lib/matplotlib/pyplot.py
```

### OBSERVATION
```
209:def switch_backend(newbackend):
```

---

## STEP 16

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 209 260
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
   209	def switch_backend(newbackend):
   210	    """
   211	    Close all open figures and set the Matplotlib backend.
   212	
   213	    The argument is case-insensitive.  Switching to an interactive backend is
   214	    possible only if no event loop for another interactive backend has started.
   215	    Switching to and from non-interactive backends is always possible.
   216	
   217	    Parameters
   218	    ----------
   219	    newbackend : str
   220	        The name of the backend to use.
   221	    """
   222	    global _backend_mod
   223	    # make sure the init is pulled up so we can assign to it later
   224	    import matplotlib.backends
   225	    close("all")
   226	
   227	    if newbackend is rcsetup._auto_backend_sentinel:
   228	        current_framework = cbook._get_running_interactive_framework()
   229	        mapping = {'qt': 'qtagg',
   230	                   'gtk3': 'gtk3agg',
   231	                   'gtk4': 'gtk4agg',
   232	                   'wx': 'wxagg',
   233	                   'tk': 'tkagg',
   234	                   'macosx': 'macosx',
   235	                   'headless': 'agg'}
   236	
   237	        best_guess = mapping.get(current_framework, None)
   238	        if best_guess is not None:
   239	            candidates = [best_guess]
   240	        else:
   241	            candidates = []
   242	        candidates += [
   243	            "macosx", "qtagg", "gtk4agg", "gtk3agg", "tkagg", "wxagg"]
   244	
   245	        # Don't try to fallback on the cairo-based backends as they each have
   246	        # an additional dependency (pycairo) over the agg-based backend, and
   247	        # are of worse quality.
   248	        for candidate in candidates:
   249	            try:
   250	                switch_backend(candidate)
   251	            except ImportError:
   252	                continue
   253	            else:
   254	                rcParamsOrig['backend'] = candidate
   255	                return
   256	        else:
   257	            # Switching to Agg should always succeed; if it doesn't, let the
   258	            # exception propagate out.
   259	            switch_backend("agg")
   260	            rcParamsOrig["backend"] = "agg"
```

---

## STEP 17

### RESPONSE
```
Let's continue looking at the `switch_backend` function:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 260 310
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
   260	            rcParamsOrig["backend"] = "agg"
   261	            return
   262	
   263	    backend_mod = importlib.import_module(
   264	        cbook._backend_module_name(newbackend))
   265	    canvas_class = backend_mod.FigureCanvas
   266	
   267	    required_framework = _get_required_interactive_framework(backend_mod)
   268	    if required_framework is not None:
   269	        current_framework = cbook._get_running_interactive_framework()
   270	        if (current_framework and required_framework
   271	                and current_framework != required_framework):
   272	            raise ImportError(
   273	                "Cannot load backend {!r} which requires the {!r} interactive "
   274	                "framework, as {!r} is currently running".format(
   275	                    newbackend, required_framework, current_framework))
   276	
   277	    # Load the new_figure_manager(), draw_if_interactive(), and show()
   278	    # functions from the backend.
   279	
   280	    # Classically, backends can directly export these functions.  This should
   281	    # keep working for backcompat.
   282	    new_figure_manager = getattr(backend_mod, "new_figure_manager", None)
   283	    # draw_if_interactive = getattr(backend_mod, "draw_if_interactive", None)
   284	    # show = getattr(backend_mod, "show", None)
   285	    # In that classical approach, backends are implemented as modules, but
   286	    # "inherit" default method implementations from backend_bases._Backend.
   287	    # This is achieved by creating a "class" that inherits from
   288	    # backend_bases._Backend and whose body is filled with the module globals.
   289	    class backend_mod(matplotlib.backend_bases._Backend):
   290	        locals().update(vars(backend_mod))
   291	
   292	    # However, the newer approach for defining new_figure_manager (and, in
   293	    # the future, draw_if_interactive and show) is to derive them from canvas
   294	    # methods.  In that case, also update backend_mod accordingly.
   295	    if new_figure_manager is None:
   296	        def new_figure_manager_given_figure(num, figure):
   297	            return canvas_class.new_manager(figure, num)
   298	
   299	        def new_figure_manager(num, *args, FigureClass=Figure, **kwargs):
   300	            fig = FigureClass(*args, **kwargs)
   301	            return new_figure_manager_given_figure(num, fig)
   302	
   303	        backend_mod.new_figure_manager_given_figure = \
   304	            new_figure_manager_given_figure
   305	        backend_mod.new_figure_manager = new_figure_manager
   306	
   307	    _log.debug("Loaded backend %s version %s.",
   308	               newbackend, backend_mod.backend_version)
   309	
   310	    rcParams['backend'] = rcParamsDefault['backend'] = newbackend
```

---

## STEP 18

### RESPONSE
```
Let's continue looking at the `switch_backend` function:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/pyplot.py --view_range 310 360
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/pyplot.py:
   310	    rcParams['backend'] = rcParamsDefault['backend'] = newbackend
   311	    _backend_mod = backend_mod
   312	    for func_name in ["new_figure_manager", "draw_if_interactive", "show"]:
   313	        globals()[func_name].__signature__ = inspect.signature(
   314	            getattr(backend_mod, func_name))
   315	
   316	    # Need to keep a global reference to the backend for compatibility reasons.
   317	    # See https://github.com/matplotlib/matplotlib/issues/6092
   318	    matplotlib.backends.backend = newbackend
   319	
   320	    # make sure the repl display hook is installed in case we become
   321	    # interactive
   322	    install_repl_displayhook()
   323	
   324	
   325	def _warn_if_gui_out_of_main_thread():
   326	    if (_get_required_interactive_framework(_get_backend_mod())
   327	            and threading.current_thread() is not threading.main_thread()):
   328	        _api.warn_external(
   329	            "Starting a Matplotlib GUI outside of the main thread will likely "
   330	            "fail.")
   331	
   332	
   333	# This function's signature is rewritten upon backend-load by switch_backend.
   334	def new_figure_manager(*args, **kwargs):
   335	    """Create a new figure manager instance."""
   336	    _warn_if_gui_out_of_main_thread()
   337	    return _get_backend_mod().new_figure_manager(*args, **kwargs)
   338	
   339	
   340	# This function's signature is rewritten upon backend-load by switch_backend.
   341	def draw_if_interactive(*args, **kwargs):
   342	    """
   343	    Redraw the current figure if in interactive mode.
   344	
   345	    .. warning::
   346	
   347	        End users will typically not have to call this function because the
   348	        the interactive mode takes care of this.
   349	    """
   350	    return _get_backend_mod().draw_if_interactive(*args, **kwargs)
   351	
   352	
   353	# This function's signature is rewritten upon backend-load by switch_backend.
   354	def show(*args, **kwargs):
   355	    """
   356	    Display all open figures.
   357	
   358	    Parameters
   359	    ----------
   360	    block : bool, optional
```

---

## STEP 19

### RESPONSE
```
Based on my analysis of the code and the PR description, I've identified the issue. The bug occurs when `get_backend()` is called after creating a figure in an `rc_context`. 

The issue is in the `get_backend()` function in `__init__.py`. When it's called, it accesses `rcParams['backend']` which triggers backend resolution. This can cause figures created in an `rc_context` to be cleared from `Gcf.figs`.

The fix would need to be in the `get_backend()` function in `/testbed/lib/matplotlib/__init__.py`. Instead of directly accessing `rcParams['backend']`, it should use the `_get_backend_or_none` method to avoid triggering backend resolution that could clear figures created in an `rc_context`.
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
diff --git a/lib/matplotlib/__init__.py b/lib/matplotlib/__init__.py
--- a/lib/matplotlib/__init__.py
+++ b/lib/matplotlib/__init__.py
@@ -1059,6 +1059,8 @@ def rc_context(rc=None, fname=None):
     """
     Return a context manager for temporarily changing rcParams.
 
+    The :rc:`backend` will not be reset by the context manager.
+
     Parameters
     ----------
     rc : dict
@@ -1087,7 +1089,8 @@ def rc_context(rc=None, fname=None):
              plt.plot(x, y)  # uses 'print.rc'
 
     """
-    orig = rcParams.copy()
+    orig = dict(rcParams.copy())
+    del orig['backend']
     try:
         if fname:
             rc_file(fname)

```

