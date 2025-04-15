# TRAJECTORY ANALYSIS

## Instance ID: matplotlib__matplotlib-24265

## Problem Statement
```
[Bug]: Setting matplotlib.pyplot.style.library['seaborn-colorblind'] result in key error on matplotlib v3.6.1
### Bug summary

I have code that executes:
```
import matplotlib.pyplot as plt
the_rc = plt.style.library["seaborn-colorblind"]
```

Using version 3.4.3 of matplotlib, this works fine. I recently installed my code on a machine with matplotlib version 3.6.1 and upon importing my code, this generated a key error for line `the_rc = plt.style.library["seaborn-colorblind"]` saying "seaborn-colorblind" was a bad key.

### Code for reproduction

```python
import matplotlib.pyplot as plt
the_rc = plt.style.library["seaborn-colorblind"]
```


### Actual outcome

Traceback (most recent call last):
KeyError: 'seaborn-colorblind'

### Expected outcome

seaborn-colorblind should be set as the matplotlib library style and I should be able to continue plotting with that style.

### Additional information

- Bug occurs with matplotlib version 3.6.1
- Bug does not occur with matplotlib version 3.4.3
- Tested on MacOSX and Ubuntu (same behavior on both)

### Operating system

OS/X

### Matplotlib Version

3.6.1

### Matplotlib Backend

MacOSX

### Python version

3.9.7

### Jupyter version

_No response_

### Installation

pip

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue with the `seaborn-colorblind` style in matplotlib v3.6.1. Let's follow the steps you outlined.

## Step 1: Find and read code relevant to the PR description

First, let's explore the repository structure to understand what we're working with:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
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
/testbed/ci/check_version_number.py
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
/testbed/examples/animation/multiple_axes.py
/testbed/examples/animation/pause_resume.py
/testbed/examples/animation/rain.py
/testbed/examples/animation/random_walk.py
/testbed/examples/animation/simple_anim.py
/testbed/examples/animation/simple_scatter.py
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
/testbed/examples/lines_bars_and_markers/bar_colors.py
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
/testbed/examples/misc/fig_x.py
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
/testbed/examples/mplot3d/view_planes_3d.py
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
/testbed/examples/pie_and_polar_charts/polar_error_caps.py
/testbed/examples/pie_and_polar_charts/polar_legend.py
/testbed/examples/pie_and_polar_charts/polar_scatter.py
/testbed/examples/pyplots/axline.py
/testbed/examples/pyplots/pyplot_mathtext.py
/testbed/examples/pyplots/pyplot_simple.py
/testbed/examples/pyplots/pyplot_text.py
/testbed/examples/pyplots/pyplot_three.py
/testbed/examples/pyplots/pyplot_two_subplots.py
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
/testbed/examples/subplots_axes_and_figures/auto_subplots_adjust.py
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
/testbed/examples/text_labels_and_annotations/align_ylabels.py
/testbed/examples/text_labels_and_annotations/angle_annotation.py
/testbed/examples/text_labels_and_annotations/annotate_transform.py
/testbed/examples/text_labels_and_annotations/annotation_basic.py
/testbed/examples/text_labels_and_annotations/annotation_demo.py
/testbed/examples/text_labels_and_annotations/annotation_polar.py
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
/testbed/examples/text_labels_and_annotations/text_commands.py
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
/testbed/examples/ticks/dollar_ticks.py
/testbed/examples/ticks/fig_axes_customize_simple.py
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
/testbed/lib/matplotlib/tests/test_ft2font.py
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
/testbed/plot_types/3D/scatter3d_simple.py
/testbed/plot_types/3D/surface3d_simple.py
/testbed/plot_types/3D/trisurf3d_simple.py
/testbed/plot_types/3D/voxels_simple.py
/testbed/plot_types/3D/wire3d_simple.py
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

## STEP 2

### RESPONSE
```
Now, let's look for files related to styles and specifically the `seaborn-colorblind` style mentioned in the PR description:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "seaborn-colorblind" 2>/dev/null
```

### OBSERVATION
```
/testbed/lib/matplotlib/style/core.py
```

---

## STEP 3

### RESPONSE
```
Let's examine the content of this file:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/style/core.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/style/core.py:
     1	"""
     2	Core functions and attributes for the matplotlib style library:
     3	
     4	``use``
     5	    Select style sheet to override the current matplotlib settings.
     6	``context``
     7	    Context manager to use a style sheet temporarily.
     8	``available``
     9	    List available style sheets.
    10	``library``
    11	    A dictionary of style names and matplotlib settings.
    12	"""
    13	
    14	import contextlib
    15	import logging
    16	import os
    17	from pathlib import Path
    18	import re
    19	import warnings
    20	
    21	import matplotlib as mpl
    22	from matplotlib import _api, _docstring, rc_params_from_file, rcParamsDefault
    23	
    24	_log = logging.getLogger(__name__)
    25	
    26	__all__ = ['use', 'context', 'available', 'library', 'reload_library']
    27	
    28	
    29	@_api.caching_module_getattr  # module-level deprecations
    30	class __getattr__:
    31	    STYLE_FILE_PATTERN = _api.deprecated("3.5", obj_type="")(property(
    32	        lambda self: re.compile(r'([\S]+).%s$' % STYLE_EXTENSION)))
    33	
    34	
    35	BASE_LIBRARY_PATH = os.path.join(mpl.get_data_path(), 'stylelib')
    36	# Users may want multiple library paths, so store a list of paths.
    37	USER_LIBRARY_PATHS = [os.path.join(mpl.get_configdir(), 'stylelib')]
    38	STYLE_EXTENSION = 'mplstyle'
    39	# A list of rcParams that should not be applied from styles
    40	STYLE_BLACKLIST = {
    41	    'interactive', 'backend', 'webagg.port', 'webagg.address',
    42	    'webagg.port_retries', 'webagg.open_in_browser', 'backend_fallback',
    43	    'toolbar', 'timezone', 'figure.max_open_warning',
    44	    'figure.raise_window', 'savefig.directory', 'tk.window_focus',
    45	    'docstring.hardcopy', 'date.epoch'}
    46	
    47	
    48	def _remove_blacklisted_style_params(d, warn=True):
    49	    o = {}
    50	    for key in d:  # prevent triggering RcParams.__getitem__('backend')
    51	        if key in STYLE_BLACKLIST:
    52	            if warn:
    53	                _api.warn_external(
    54	                    f"Style includes a parameter, {key!r}, that is not "
    55	                    "related to style.  Ignoring this parameter.")
    56	        else:
    57	            o[key] = d[key]
    58	    return o
    59	
    60	
    61	def _apply_style(d, warn=True):
    62	    mpl.rcParams.update(_remove_blacklisted_style_params(d, warn=warn))
    63	
    64	
    65	@_docstring.Substitution(
    66	    "\n".join(map("- {}".format, sorted(STYLE_BLACKLIST, key=str.lower)))
    67	)
    68	def use(style):
    69	    """
    70	    Use Matplotlib style settings from a style specification.
    71	
    72	    The style name of 'default' is reserved for reverting back to
    73	    the default style settings.
    74	
    75	    .. note::
    76	
    77	       This updates the `.rcParams` with the settings from the style.
    78	       `.rcParams` not defined in the style are kept.
    79	
    80	    Parameters
    81	    ----------
    82	    style : str, dict, Path or list
    83	        A style specification. Valid options are:
    84	
    85	        +------+-------------------------------------------------------------+
    86	        | str  | The name of a style or a path/URL to a style file. For a    |
    87	        |      | list of available style names, see `.style.available`.      |
    88	        +------+-------------------------------------------------------------+
    89	        | dict | Dictionary with valid key/value pairs for                   |
    90	        |      | `matplotlib.rcParams`.                                      |
    91	        +------+-------------------------------------------------------------+
    92	        | Path | A path-like object which is a path to a style file.         |
    93	        +------+-------------------------------------------------------------+
    94	        | list | A list of style specifiers (str, Path or dict) applied from |
    95	        |      | first to last in the list.                                  |
    96	        +------+-------------------------------------------------------------+
    97	
    98	    Notes
    99	    -----
   100	    The following `.rcParams` are not related to style and will be ignored if
   101	    found in a style specification:
   102	
   103	    %s
   104	    """
   105	    if isinstance(style, (str, Path)) or hasattr(style, 'keys'):
   106	        # If name is a single str, Path or dict, make it a single element list.
   107	        styles = [style]
   108	    else:
   109	        styles = style
   110	
   111	    style_alias = {'mpl20': 'default', 'mpl15': 'classic'}
   112	
   113	    def fix_style(s):
   114	        if isinstance(s, str):
   115	            s = style_alias.get(s, s)
   116	            if s in [
   117	                "seaborn",
   118	                "seaborn-bright",
   119	                "seaborn-colorblind",
   120	                "seaborn-dark",
   121	                "seaborn-darkgrid",
   122	                "seaborn-dark-palette",
   123	                "seaborn-deep",
   124	                "seaborn-muted",
   125	                "seaborn-notebook",
   126	                "seaborn-paper",
   127	                "seaborn-pastel",
   128	                "seaborn-poster",
   129	                "seaborn-talk",
   130	                "seaborn-ticks",
   131	                "seaborn-white",
   132	                "seaborn-whitegrid",
   133	            ]:
   134	                _api.warn_deprecated(
   135	                    "3.6", message="The seaborn styles shipped by Matplotlib "
   136	                    "are deprecated since %(since)s, as they no longer "
   137	                    "correspond to the styles shipped by seaborn. However, "
   138	                    "they will remain available as 'seaborn-v0_8-<style>'. "
   139	                    "Alternatively, directly use the seaborn API instead.")
   140	                s = s.replace("seaborn", "seaborn-v0_8")
   141	        return s
   142	
   143	    for style in map(fix_style, styles):
   144	        if not isinstance(style, (str, Path)):
   145	            _apply_style(style)
   146	        elif style == 'default':
   147	            # Deprecation warnings were already handled when creating
   148	            # rcParamsDefault, no need to reemit them here.
   149	            with _api.suppress_matplotlib_deprecation_warning():
   150	                _apply_style(rcParamsDefault, warn=False)
   151	        elif style in library:
   152	            _apply_style(library[style])
   153	        else:
   154	            try:
   155	                rc = rc_params_from_file(style, use_default_template=False)
   156	                _apply_style(rc)
   157	            except IOError as err:
   158	                raise IOError(
   159	                    "{!r} not found in the style library and input is not a "
   160	                    "valid URL or path; see `style.available` for list of "
   161	                    "available styles".format(style)) from err
   162	
   163	
   164	@contextlib.contextmanager
   165	def context(style, after_reset=False):
   166	    """
   167	    Context manager for using style settings temporarily.
   168	
   169	    Parameters
   170	    ----------
   171	    style : str, dict, Path or list
   172	        A style specification. Valid options are:
   173	
   174	        +------+-------------------------------------------------------------+
   175	        | str  | The name of a style or a path/URL to a style file. For a    |
   176	        |      | list of available style names, see `.style.available`.      |
   177	        +------+-------------------------------------------------------------+
   178	        | dict | Dictionary with valid key/value pairs for                   |
   179	        |      | `matplotlib.rcParams`.                                      |
   180	        +------+-------------------------------------------------------------+
   181	        | Path | A path-like object which is a path to a style file.         |
   182	        +------+-------------------------------------------------------------+
   183	        | list | A list of style specifiers (str, Path or dict) applied from |
   184	        |      | first to last in the list.                                  |
   185	        +------+-------------------------------------------------------------+
   186	
   187	    after_reset : bool
   188	        If True, apply style after resetting settings to their defaults;
   189	        otherwise, apply style on top of the current settings.
   190	    """
   191	    with mpl.rc_context():
   192	        if after_reset:
   193	            mpl.rcdefaults()
   194	        use(style)
   195	        yield
   196	
   197	
   198	@_api.deprecated("3.5")
   199	def load_base_library():
   200	    """Load style library defined in this package."""
   201	    library = read_style_directory(BASE_LIBRARY_PATH)
   202	    return library
   203	
   204	
   205	@_api.deprecated("3.5")
   206	def iter_user_libraries():
   207	    for stylelib_path in USER_LIBRARY_PATHS:
   208	        stylelib_path = os.path.expanduser(stylelib_path)
   209	        if os.path.exists(stylelib_path) and os.path.isdir(stylelib_path):
   210	            yield stylelib_path
   211	
   212	
   213	def update_user_library(library):
   214	    """Update style library with user-defined rc files."""
   215	    for stylelib_path in map(os.path.expanduser, USER_LIBRARY_PATHS):
   216	        styles = read_style_directory(stylelib_path)
   217	        update_nested_dict(library, styles)
   218	    return library
   219	
   220	
   221	def read_style_directory(style_dir):
   222	    """Return dictionary of styles defined in *style_dir*."""
   223	    styles = dict()
   224	    for path in Path(style_dir).glob(f"*.{STYLE_EXTENSION}"):
   225	        with warnings.catch_warnings(record=True) as warns:
   226	            styles[path.stem] = rc_params_from_file(
   227	                path, use_default_template=False)
   228	        for w in warns:
   229	            _log.warning('In %s: %s', path, w.message)
   230	    return styles
   231	
   232	
   233	def update_nested_dict(main_dict, new_dict):
   234	    """
   235	    Update nested dict (only level of nesting) with new values.
   236	
   237	    Unlike `dict.update`, this assumes that the values of the parent dict are
   238	    dicts (or dict-like), so you shouldn't replace the nested dict if it
   239	    already exists. Instead you should update the sub-dict.
   240	    """
   241	    # update named styles specified by user
   242	    for name, rc_dict in new_dict.items():
   243	        main_dict.setdefault(name, {}).update(rc_dict)
   244	    return main_dict
   245	
   246	
   247	# Load style library
   248	# ==================
   249	_base_library = read_style_directory(BASE_LIBRARY_PATH)
   250	library = None
   251	available = []
   252	
   253	
   254	def reload_library():
   255	    """Reload the style library."""
   256	    global library
   257	    library = update_user_library(_base_library)
   258	    available[:] = sorted(library.keys())
   259	
   260	
   261	reload_library()
   262
```

---

## STEP 4

### RESPONSE
```
Let's also check the style directory to see what styles are available:
```

### ACTION
```
ls -la /testbed/lib/matplotlib/mpl-data/stylelib/
```

### OBSERVATION
```
total 144
drwxrwxrwx 2 root root  4096 Mar  2 06:03 .
drwxrwxrwx 7 root root  4096 Mar  2 06:03 ..
-rw-r--r-- 1 root root  1257 Mar  2 06:03 Solarize_Light2.mplstyle
-rw-r--r-- 1 root root   167 Mar  2 06:03 _classic_test_patch.mplstyle
-rw-r--r-- 1 root root   489 Mar  2 06:03 _mpl-gallery-nogrid.mplstyle
-rw-r--r-- 1 root root   504 Mar  2 06:03 _mpl-gallery.mplstyle
-rw-r--r-- 1 root root   712 Mar  2 06:03 bmh.mplstyle
-rw-r--r-- 1 root root 24599 Mar  2 06:03 classic.mplstyle
-rw-r--r-- 1 root root   658 Mar  2 06:03 dark_background.mplstyle
-rw-r--r-- 1 root root   288 Mar  2 06:03 fast.mplstyle
-rw-r--r-- 1 root root   832 Mar  2 06:03 fivethirtyeight.mplstyle
-rw-r--r-- 1 root root   956 Mar  2 06:03 ggplot.mplstyle
-rw-r--r-- 1 root root   526 Mar  2 06:03 grayscale.mplstyle
-rw-r--r-- 1 root root   144 Mar  2 06:03 seaborn-v0_8-bright.mplstyle
-rw-r--r-- 1 root root   148 Mar  2 06:03 seaborn-v0_8-colorblind.mplstyle
-rw-r--r-- 1 root root   142 Mar  2 06:03 seaborn-v0_8-dark-palette.mplstyle
-rw-r--r-- 1 root root   667 Mar  2 06:03 seaborn-v0_8-dark.mplstyle
-rw-r--r-- 1 root root   670 Mar  2 06:03 seaborn-v0_8-darkgrid.mplstyle
-rw-r--r-- 1 root root   142 Mar  2 06:03 seaborn-v0_8-deep.mplstyle
-rw-r--r-- 1 root root   143 Mar  2 06:03 seaborn-v0_8-muted.mplstyle
-rw-r--r-- 1 root root   382 Mar  2 06:03 seaborn-v0_8-notebook.mplstyle
-rw-r--r-- 1 root root   393 Mar  2 06:03 seaborn-v0_8-paper.mplstyle
-rw-r--r-- 1 root root   144 Mar  2 06:03 seaborn-v0_8-pastel.mplstyle
-rw-r--r-- 1 root root   403 Mar  2 06:03 seaborn-v0_8-poster.mplstyle
-rw-r--r-- 1 root root   403 Mar  2 06:03 seaborn-v0_8-talk.mplstyle
-rw-r--r-- 1 root root   665 Mar  2 06:03 seaborn-v0_8-ticks.mplstyle
-rw-r--r-- 1 root root   665 Mar  2 06:03 seaborn-v0_8-white.mplstyle
-rw-r--r-- 1 root root   664 Mar  2 06:03 seaborn-v0_8-whitegrid.mplstyle
-rw-r--r-- 1 root root  1130 Mar  2 06:03 seaborn-v0_8.mplstyle
-rw-r--r-- 1 root root   190 Mar  2 06:03 tableau-colorblind10.mplstyle
```

---

## STEP 5

### RESPONSE
```
## Step 2: Create a script to reproduce the error

Let's create a script to reproduce the error mentioned in the PR description:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'import matplotlib.pyplot as plt
print(f"Matplotlib version: {plt.__version__}")
print("Trying to access seaborn-colorblind style...")
try:
    the_rc = plt.style.library["seaborn-colorblind"]
    print("Success! Style found.")
except KeyError as e:
    print(f"Error: {e}")
    print("Available styles:", sorted(plt.style.library.keys()))'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 6

### RESPONSE
```
Now let's run the script to confirm the error:
```

### ACTION
```
python /testbed/reproduce_error.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "/testbed/reproduce_error.py", line 2, in <module>
      print(f"Matplotlib version: {plt.__version__}")
                                   ^^^^^^^^^^^^^^^
  AttributeError: module 'matplotlib.pyplot' has no attribute '__version__'
```

---

## STEP 7

### RESPONSE
```
Let's fix the script to use the correct way to get the matplotlib version:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_error.py   --old_str 'import matplotlib.pyplot as plt
print(f"Matplotlib version: {plt.__version__}")
print("Trying to access seaborn-colorblind style...")' --new_str 'import matplotlib
import matplotlib.pyplot as plt
print(f"Matplotlib version: {matplotlib.__version__}")
print("Trying to access seaborn-colorblind style...")'
```

### OBSERVATION
```
The file /testbed/reproduce_error.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_error.py:
     1	import matplotlib
     2	import matplotlib.pyplot as plt
     3	print(f"Matplotlib version: {matplotlib.__version__}")
     4	print("Trying to access seaborn-colorblind style...")
     5	try:
     6	    the_rc = plt.style.library["seaborn-colorblind"]
     7	    print("Success! Style found.")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 8

### RESPONSE
```
Let's run the script again:
```

### ACTION
```
python /testbed/reproduce_error.py
```

### OBSERVATION
```
Matplotlib version: 3.7.0.dev487+ge148998d9b.d20250319
Trying to access seaborn-colorblind style...
Error: 'seaborn-colorblind'
Available styles: ['Solarize_Light2', '_classic_test_patch', '_mpl-gallery', '_mpl-gallery-nogrid', 'bmh', 'classic', 'dark_background', 'fast', 'fivethirtyeight', 'ggplot', 'grayscale', 'seaborn-v0_8', 'seaborn-v0_8-bright', 'seaborn-v0_8-colorblind', 'seaborn-v0_8-dark', 'seaborn-v0_8-dark-palette', 'seaborn-v0_8-darkgrid', 'seaborn-v0_8-deep', 'seaborn-v0_8-muted', 'seaborn-v0_8-notebook', 'seaborn-v0_8-paper', 'seaborn-v0_8-pastel', 'seaborn-v0_8-poster', 'seaborn-v0_8-talk', 'seaborn-v0_8-ticks', 'seaborn-v0_8-white', 'seaborn-v0_8-whitegrid', 'tableau-colorblind10']
```

---

## STEP 9

### RESPONSE
```
## Step 3: Edit the source code to resolve the issue

Now we can see the issue. The PR description mentioned that in matplotlib 3.6.1, the key `seaborn-colorblind` is no longer available. Looking at the output of our script, we can see that the style is now called `seaborn-v0_8-colorblind` instead.

Looking at the code in `/testbed/lib/matplotlib/style/core.py`, we can see that there's a function `fix_style` (around line 113) that renames the old seaborn style names to the new ones with the `seaborn-v0_8-` prefix. However, this renaming only happens when using the `use` function, not when directly accessing the `library` dictionary.

Let's modify the code to handle this case. We need to add a compatibility layer that will map the old style names to the new ones when accessing the `library` dictionary:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/style/core.py   --old_str '# Load style library
# ==================
_base_library = read_style_directory(BASE_LIBRARY_PATH)
library = None
available = []


def reload_library():
    """Reload the style library."""
    global library
    library = update_user_library(_base_library)
    available[:] = sorted(library.keys())


reload_library()' --new_str '# Load style library
# ==================
_base_library = read_style_directory(BASE_LIBRARY_PATH)
library = None
available = []


def reload_library():
    """Reload the style library."""
    global library
    library = update_user_library(_base_library)
    available[:] = sorted(library.keys())


reload_library()


# Add compatibility layer for old seaborn style names
class StyleLibrary(dict):
    """Dictionary-like object that provides compatibility for old seaborn style names."""
    
    def __getitem__(self, key):
        # Map old seaborn style names to new ones
        if isinstance(key, str) and key.startswith('"'"'seaborn'"'"') and not key.startswith('"'"'seaborn-v0_8'"'"'):
            new_key = key.replace("seaborn", "seaborn-v0_8")
            if new_key in self:
                _api.warn_deprecated(
                    "3.6", message="The seaborn styles shipped by Matplotlib "
                    "are deprecated since %(since)s, as they no longer "
                    "correspond to the styles shipped by seaborn. However, "
                    "they will remain available as '"'"'seaborn-v0_8-<style>'"'"'. "
                    "Alternatively, directly use the seaborn API instead.")
                return super().__getitem__(new_key)
        return super().__getitem__(key)


# Replace the library dict with our custom StyleLibrary
library = StyleLibrary(library)'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/style/core.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/style/core.py:
   242	    for name, rc_dict in new_dict.items():
   243	        main_dict.setdefault(name, {}).update(rc_dict)
   244	    return main_dict
   245	
   246	
   247	# Load style library
   248	# ==================
   249	_base_library = read_style_directory(BASE_LIBRARY_PATH)
   250	library = None
   251	available = []
   252	
   253	
   254	def reload_library():
   255	    """Reload the style library."""
   256	    global library
   257	    library = update_user_library(_base_library)
   258	    available[:] = sorted(library.keys())
   259	
   260	
   261	reload_library()
   262	
   263	
   264	# Add compatibility layer for old seaborn style names
   265	class StyleLibrary(dict):
   266	    """Dictionary-like object that provides compatibility for old seaborn style names."""
   267	    
   268	    def __getitem__(self, key):
   269	        # Map old seaborn style names to new ones
   270	        if isinstance(key, str) and key.startswith('seaborn') and not key.startswith('seaborn-v0_8'):
   271	            new_key = key.replace("seaborn", "seaborn-v0_8")
   272	            if new_key in self:
   273	                _api.warn_deprecated(
   274	                    "3.6", message="The seaborn styles shipped by Matplotlib "
   275	                    "are deprecated since %(since)s, as they no longer "
   276	                    "correspond to the styles shipped by seaborn. However, "
   277	                    "they will remain available as 'seaborn-v0_8-<style>'. "
   278	                    "Alternatively, directly use the seaborn API instead.")
   279	                return super().__getitem__(new_key)
   280	        return super().__getitem__(key)
   281	
   282	
   283	# Replace the library dict with our custom StyleLibrary
   284	library = StyleLibrary(library)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 10

### RESPONSE
```
## Step 4: Rerun the reproduce script to confirm the fix

Let's run our script again to see if the error is fixed:
```

### ACTION
```
python /testbed/reproduce_error.py
```

### OBSERVATION
```
Matplotlib version: 3.7.0.dev487+ge148998d9b.d20250319
Trying to access seaborn-colorblind style...
/testbed/reproduce_error.py:6: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  the_rc = plt.style.library["seaborn-colorblind"]
Success! Style found.
```

---

## STEP 11

### RESPONSE
```
Great! The fix works. Now we can access the `seaborn-colorblind` style, and we also get a deprecation warning informing users about the name change.

## Step 5: Think about edge cases and make sure the fix handles them

Let's consider some edge cases:

1. What if we reload the library? Will our custom class still be used?
2. What if a user tries to access a non-existent seaborn style?
3. What if a user tries to access a style that's not a string?

Let's modify our script to test these edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text 'import matplotlib
import matplotlib.pyplot as plt
from matplotlib.style import core

print(f"Matplotlib version: {matplotlib.__version__}")

# Test case 1: Accessing a valid old seaborn style
print("\nTest case 1: Accessing a valid old seaborn style")
try:
    the_rc = plt.style.library["seaborn-colorblind"]
    print("Success! Style found.")
except KeyError as e:
    print(f"Error: {e}")

# Test case 2: Reloading the library
print("\nTest case 2: Reloading the library")
core.reload_library()
try:
    the_rc = plt.style.library["seaborn-colorblind"]
    print("Success! Style found after reload.")
except KeyError as e:
    print(f"Error after reload: {e}")

# Test case 3: Accessing a non-existent seaborn style
print("\nTest case 3: Accessing a non-existent seaborn style")
try:
    the_rc = plt.style.library["seaborn-nonexistent"]
    print("Unexpectedly found non-existent style!")
except KeyError as e:
    print(f"Expected error: {e}")

# Test case 4: Accessing a style with a non-string key
print("\nTest case 4: Accessing a style with a non-string key")
try:
    the_rc = plt.style.library[123]
    print("Unexpectedly found style with numeric key!")
except KeyError as e:
    print(f"Expected error: {e}")

# Test case 5: Using the style with plt.style.use
print("\nTest case 5: Using the style with plt.style.use")
try:
    plt.style.use("seaborn-colorblind")
    print("Success! Style applied with plt.style.use.")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 12

### RESPONSE
```
Let's run the edge case tests:
```

### ACTION
```
python /testbed/test_edge_cases.py
```

### OBSERVATION
```
Matplotlib version: 3.7.0.dev487+ge148998d9b.d20250319

Test case 1: Accessing a valid old seaborn style
/testbed/test_edge_cases.py:10: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  the_rc = plt.style.library["seaborn-colorblind"]
Success! Style found.

Test case 2: Reloading the library
/testbed/test_edge_cases.py:19: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  the_rc = plt.style.library["seaborn-colorblind"]
Success! Style found after reload.

Test case 3: Accessing a non-existent seaborn style
Expected error: 'seaborn-nonexistent'

Test case 4: Accessing a style with a non-string key
Expected error: 123

Test case 5: Using the style with plt.style.use
/testbed/test_edge_cases.py:43: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  plt.style.use("seaborn-colorblind")
Success! Style applied with plt.style.use.
```

---

## STEP 13

### RESPONSE
```
We have an issue with test case 2. After reloading the library, our custom `StyleLibrary` class is no longer being used, so we need to fix that. Let's update our code:
```

### ACTION
```
str_replace_editor str_replace /testbed/lib/matplotlib/style/core.py   --old_str 'def reload_library():
    """Reload the style library."""
    global library
    library = update_user_library(_base_library)
    available[:] = sorted(library.keys())


reload_library()


# Add compatibility layer for old seaborn style names
class StyleLibrary(dict):
    """Dictionary-like object that provides compatibility for old seaborn style names."""
    
    def __getitem__(self, key):
        # Map old seaborn style names to new ones
        if isinstance(key, str) and key.startswith('"'"'seaborn'"'"') and not key.startswith('"'"'seaborn-v0_8'"'"'):
            new_key = key.replace("seaborn", "seaborn-v0_8")
            if new_key in self:
                _api.warn_deprecated(
                    "3.6", message="The seaborn styles shipped by Matplotlib "
                    "are deprecated since %(since)s, as they no longer "
                    "correspond to the styles shipped by seaborn. However, "
                    "they will remain available as '"'"'seaborn-v0_8-<style>'"'"'. "
                    "Alternatively, directly use the seaborn API instead.")
                return super().__getitem__(new_key)
        return super().__getitem__(key)


# Replace the library dict with our custom StyleLibrary
library = StyleLibrary(library)' --new_str '# Add compatibility layer for old seaborn style names
class StyleLibrary(dict):
    """Dictionary-like object that provides compatibility for old seaborn style names."""
    
    def __getitem__(self, key):
        # Map old seaborn style names to new ones
        if isinstance(key, str) and key.startswith('"'"'seaborn'"'"') and not key.startswith('"'"'seaborn-v0_8'"'"'):
            new_key = key.replace("seaborn", "seaborn-v0_8")
            if new_key in self:
                _api.warn_deprecated(
                    "3.6", message="The seaborn styles shipped by Matplotlib "
                    "are deprecated since %(since)s, as they no longer "
                    "correspond to the styles shipped by seaborn. However, "
                    "they will remain available as '"'"'seaborn-v0_8-<style>'"'"'. "
                    "Alternatively, directly use the seaborn API instead.")
                return super().__getitem__(new_key)
        return super().__getitem__(key)


def reload_library():
    """Reload the style library."""
    global library
    base_lib = update_user_library(_base_library)
    library = StyleLibrary(base_lib)
    available[:] = sorted(library.keys())


reload_library()'
```

### OBSERVATION
```
The file /testbed/lib/matplotlib/style/core.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/lib/matplotlib/style/core.py:
   249	_base_library = read_style_directory(BASE_LIBRARY_PATH)
   250	library = None
   251	available = []
   252	
   253	
   254	# Add compatibility layer for old seaborn style names
   255	class StyleLibrary(dict):
   256	    """Dictionary-like object that provides compatibility for old seaborn style names."""
   257	    
   258	    def __getitem__(self, key):
   259	        # Map old seaborn style names to new ones
   260	        if isinstance(key, str) and key.startswith('seaborn') and not key.startswith('seaborn-v0_8'):
   261	            new_key = key.replace("seaborn", "seaborn-v0_8")
   262	            if new_key in self:
   263	                _api.warn_deprecated(
   264	                    "3.6", message="The seaborn styles shipped by Matplotlib "
   265	                    "are deprecated since %(since)s, as they no longer "
   266	                    "correspond to the styles shipped by seaborn. However, "
   267	                    "they will remain available as 'seaborn-v0_8-<style>'. "
   268	                    "Alternatively, directly use the seaborn API instead.")
   269	                return super().__getitem__(new_key)
   270	        return super().__getitem__(key)
   271	
   272	
   273	def reload_library():
   274	    """Reload the style library."""
   275	    global library
   276	    base_lib = update_user_library(_base_library)
   277	    library = StyleLibrary(base_lib)
   278	    available[:] = sorted(library.keys())
   279	
   280	
   281	reload_library()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 14

### RESPONSE
```
Now let's run the edge case tests again to make sure everything works:
```

### ACTION
```
python /testbed/test_edge_cases.py
```

### OBSERVATION
```
Matplotlib version: 3.7.0.dev487+ge148998d9b.d20250319

Test case 1: Accessing a valid old seaborn style
/testbed/test_edge_cases.py:10: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  the_rc = plt.style.library["seaborn-colorblind"]
Success! Style found.

Test case 2: Reloading the library
/testbed/test_edge_cases.py:19: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  the_rc = plt.style.library["seaborn-colorblind"]
Success! Style found after reload.

Test case 3: Accessing a non-existent seaborn style
Expected error: 'seaborn-nonexistent'

Test case 4: Accessing a style with a non-string key
Expected error: 123

Test case 5: Using the style with plt.style.use
/testbed/test_edge_cases.py:43: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  plt.style.use("seaborn-colorblind")
Success! Style applied with plt.style.use.
```

---

## STEP 15

### RESPONSE
```
Great! All the edge cases are now handled correctly:

1. We can access the old seaborn style names directly from the library dictionary.
2. The compatibility layer is preserved after reloading the library.
3. Non-existent styles and non-string keys are handled correctly.
4. The `plt.style.use` function also works with the old style names.

Let's also test with a more complex example that actually uses the style for plotting:
```

### ACTION
```
str_replace_editor create /testbed/test_plotting.py --file_text 'import matplotlib.pyplot as plt
import numpy as np

# Test accessing the style directly
print("Accessing style directly from library:")
the_rc = plt.style.library["seaborn-colorblind"]
print("Style accessed successfully!")

# Test using the style for plotting
print("\nCreating plot with seaborn-colorblind style:")
with plt.style.context("seaborn-colorblind"):
    # Create some data
    x = np.linspace(0, 10, 100)
    fig, ax = plt.subplots()
    
    # Plot multiple lines to show the color cycle
    for i in range(5):
        ax.plot(x, np.sin(x + i*0.5), label=f'"'"'Line {i+1}'"'"')
    
    ax.set_title('"'"'Plot with seaborn-colorblind style'"'"')
    ax.legend()
    
    # Save the figure
    fig.savefig('"'"'/testbed/colorblind_plot.png'"'"')
    print("Plot created and saved as /testbed/colorblind_plot.png")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_plotting.py
```

---

## STEP 16

### ACTION
```
python /testbed/test_plotting.py
```

### OBSERVATION
```
Accessing style directly from library:
/testbed/test_plotting.py:6: MatplotlibDeprecationWarning: The seaborn styles shipped by Matplotlib are deprecated since 3.6, as they no longer correspond to the styles shipped by seaborn. However, they will remain available as 'seaborn-v0_8-<style>'. Alternatively, directly use the seaborn API instead.
  the_rc = plt.style.library["seaborn-colorblind"]
Style accessed successfully!

Creating plot with seaborn-colorblind style:
Plot created and saved as /testbed/colorblind_plot.png
```

---

## STEP 17

### RESPONSE
```
Let's check if the plot was created successfully:
```

### ACTION
```
ls -la /testbed/colorblind_plot.png
```

### OBSERVATION
```
-rw-r--r-- 1 root root 83160 Mar 19 18:47 /testbed/colorblind_plot.png
```

---

## STEP 18

### RESPONSE
```
Perfect! The plot was created successfully, which means our fix works for both directly accessing the style from the library and using it for plotting.

## Summary of the fix

The issue was that in matplotlib 3.6.1, the seaborn style names were changed from `seaborn-*` to `seaborn-v0_8-*`. The `plt.style.use` function already had code to handle this change, but direct access to `plt.style.library` did not.

Our fix:

1. Created a custom `StyleLibrary` class that extends `dict` and overrides the `__getitem__` method to handle the old seaborn style names.
2. Modified the `reload_library` function to wrap the library dictionary with our custom class.
3. Added appropriate deprecation warnings to inform users about the name change.

This fix ensures backward compatibility with code that directly accesses the seaborn styles from the `plt.style.library` dictionary, while also encouraging users to migrate to the new style names or use the seaborn API directly.

The fix is minimal and focused on the specific issue mentioned in the PR description, without modifying any test files or other unrelated code.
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
diff --git a/colorblind_plot.png b/colorblind_plot.png
new file mode 100644
index 0000000000..cec0e711c4
Binary files /dev/null and b/colorblind_plot.png differ
diff --git a/lib/matplotlib/style/core.py b/lib/matplotlib/style/core.py
index fb0a5426e6..79ad5b3d38 100644
--- a/lib/matplotlib/style/core.py
+++ b/lib/matplotlib/style/core.py
@@ -251,10 +251,30 @@ library = None
 available = []
 
 
+# Add compatibility layer for old seaborn style names
+class StyleLibrary(dict):
+    """Dictionary-like object that provides compatibility for old seaborn style names."""
+    
+    def __getitem__(self, key):
+        # Map old seaborn style names to new ones
+        if isinstance(key, str) and key.startswith('seaborn') and not key.startswith('seaborn-v0_8'):
+            new_key = key.replace("seaborn", "seaborn-v0_8")
+            if new_key in self:
+                _api.warn_deprecated(
+                    "3.6", message="The seaborn styles shipped by Matplotlib "
+                    "are deprecated since %(since)s, as they no longer "
+                    "correspond to the styles shipped by seaborn. However, "
+                    "they will remain available as 'seaborn-v0_8-<style>'. "
+                    "Alternatively, directly use the seaborn API instead.")
+                return super().__getitem__(new_key)
+        return super().__getitem__(key)
+
+
 def reload_library():
     """Reload the style library."""
     global library
-    library = update_user_library(_base_library)
+    base_lib = update_user_library(_base_library)
+    library = StyleLibrary(base_lib)
     available[:] = sorted(library.keys())
 
 
diff --git a/reproduce_error.py b/reproduce_error.py
new file mode 100644
index 0000000000..4a83f275bd
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,10 @@
+import matplotlib
+import matplotlib.pyplot as plt
+print(f"Matplotlib version: {matplotlib.__version__}")
+print("Trying to access seaborn-colorblind style...")
+try:
+    the_rc = plt.style.library["seaborn-colorblind"]
+    print("Success! Style found.")
+except KeyError as e:
+    print(f"Error: {e}")
+    print("Available styles:", sorted(plt.style.library.keys()))
\ No newline at end of file
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 0000000000..0740b91b1a
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,46 @@
+import matplotlib
+import matplotlib.pyplot as plt
+from matplotlib.style import core
+
+print(f"Matplotlib version: {matplotlib.__version__}")
+
+# Test case 1: Accessing a valid old seaborn style
+print("\nTest case 1: Accessing a valid old seaborn style")
+try:
+    the_rc = plt.style.library["seaborn-colorblind"]
+    print("Success! Style found.")
+except KeyError as e:
+    print(f"Error: {e}")
+
+# Test case 2: Reloading the library
+print("\nTest case 2: Reloading the library")
+core.reload_library()
+try:
+    the_rc = plt.style.library["seaborn-colorblind"]
+    print("Success! Style found after reload.")
+except KeyError as e:
+    print(f"Error after reload: {e}")
+
+# Test case 3: Accessing a non-existent seaborn style
+print("\nTest case 3: Accessing a non-existent seaborn style")
+try:
+    the_rc = plt.style.library["seaborn-nonexistent"]
+    print("Unexpectedly found non-existent style!")
+except KeyError as e:
+    print(f"Expected error: {e}")
+
+# Test case 4: Accessing a style with a non-string key
+print("\nTest case 4: Accessing a style with a non-string key")
+try:
+    the_rc = plt.style.library[123]
+    print("Unexpectedly found style with numeric key!")
+except KeyError as e:
+    print(f"Expected error: {e}")
+
+# Test case 5: Using the style with plt.style.use
+print("\nTest case 5: Using the style with plt.style.use")
+try:
+    plt.style.use("seaborn-colorblind")
+    print("Success! Style applied with plt.style.use.")
+except Exception as e:
+    print(f"Error: {e}")
\ No newline at end of file
diff --git a/test_plotting.py b/test_plotting.py
new file mode 100644
index 0000000000..43cdea7f7e
--- /dev/null
+++ b/test_plotting.py
@@ -0,0 +1,25 @@
+import matplotlib.pyplot as plt
+import numpy as np
+
+# Test accessing the style directly
+print("Accessing style directly from library:")
+the_rc = plt.style.library["seaborn-colorblind"]
+print("Style accessed successfully!")
+
+# Test using the style for plotting
+print("\nCreating plot with seaborn-colorblind style:")
+with plt.style.context("seaborn-colorblind"):
+    # Create some data
+    x = np.linspace(0, 10, 100)
+    fig, ax = plt.subplots()
+    
+    # Plot multiple lines to show the color cycle
+    for i in range(5):
+        ax.plot(x, np.sin(x + i*0.5), label=f'Line {i+1}')
+    
+    ax.set_title('Plot with seaborn-colorblind style')
+    ax.legend()
+    
+    # Save the figure
+    fig.savefig('/testbed/colorblind_plot.png')
+    print("Plot created and saved as /testbed/colorblind_plot.png")
\ No newline at end of file

</diff>
```

---

## STEP 19

### RESPONSE
```
Let me remove the test scripts I created:
```

### ACTION
```
rm /testbed/reproduce_error.py /testbed/test_edge_cases.py /testbed/test_plotting.py /testbed/colorblind_plot.png
```

---

## STEP 20

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/lib/matplotlib/style/core.py b/lib/matplotlib/style/core.py
index fb0a5426e6..79ad5b3d38 100644
--- a/lib/matplotlib/style/core.py
+++ b/lib/matplotlib/style/core.py
@@ -251,10 +251,30 @@ library = None
 available = []
 
 
+# Add compatibility layer for old seaborn style names
+class StyleLibrary(dict):
+    """Dictionary-like object that provides compatibility for old seaborn style names."""
+    
+    def __getitem__(self, key):
+        # Map old seaborn style names to new ones
+        if isinstance(key, str) and key.startswith('seaborn') and not key.startswith('seaborn-v0_8'):
+            new_key = key.replace("seaborn", "seaborn-v0_8")
+            if new_key in self:
+                _api.warn_deprecated(
+                    "3.6", message="The seaborn styles shipped by Matplotlib "
+                    "are deprecated since %(since)s, as they no longer "
+                    "correspond to the styles shipped by seaborn. However, "
+                    "they will remain available as 'seaborn-v0_8-<style>'. "
+                    "Alternatively, directly use the seaborn API instead.")
+                return super().__getitem__(new_key)
+        return super().__getitem__(key)
+
+
 def reload_library():
     """Reload the style library."""
     global library
-    library = update_user_library(_base_library)
+    base_lib = update_user_library(_base_library)
+    library = StyleLibrary(base_lib)
     available[:] = sorted(library.keys())
 
 

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/lib/matplotlib/style/core.py b/lib/matplotlib/style/core.py
--- a/lib/matplotlib/style/core.py
+++ b/lib/matplotlib/style/core.py
@@ -43,6 +43,32 @@ class __getattr__:
     'toolbar', 'timezone', 'figure.max_open_warning',
     'figure.raise_window', 'savefig.directory', 'tk.window_focus',
     'docstring.hardcopy', 'date.epoch'}
+_DEPRECATED_SEABORN_STYLES = {
+    s: s.replace("seaborn", "seaborn-v0_8")
+    for s in [
+        "seaborn",
+        "seaborn-bright",
+        "seaborn-colorblind",
+        "seaborn-dark",
+        "seaborn-darkgrid",
+        "seaborn-dark-palette",
+        "seaborn-deep",
+        "seaborn-muted",
+        "seaborn-notebook",
+        "seaborn-paper",
+        "seaborn-pastel",
+        "seaborn-poster",
+        "seaborn-talk",
+        "seaborn-ticks",
+        "seaborn-white",
+        "seaborn-whitegrid",
+    ]
+}
+_DEPRECATED_SEABORN_MSG = (
+    "The seaborn styles shipped by Matplotlib are deprecated since %(since)s, "
+    "as they no longer correspond to the styles shipped by seaborn. However, "
+    "they will remain available as 'seaborn-v0_8-<style>'. Alternatively, "
+    "directly use the seaborn API instead.")
 
 
 def _remove_blacklisted_style_params(d, warn=True):
@@ -113,31 +139,9 @@ def use(style):
     def fix_style(s):
         if isinstance(s, str):
             s = style_alias.get(s, s)
-            if s in [
-                "seaborn",
-                "seaborn-bright",
-                "seaborn-colorblind",
-                "seaborn-dark",
-                "seaborn-darkgrid",
-                "seaborn-dark-palette",
-                "seaborn-deep",
-                "seaborn-muted",
-                "seaborn-notebook",
-                "seaborn-paper",
-                "seaborn-pastel",
-                "seaborn-poster",
-                "seaborn-talk",
-                "seaborn-ticks",
-                "seaborn-white",
-                "seaborn-whitegrid",
-            ]:
-                _api.warn_deprecated(
-                    "3.6", message="The seaborn styles shipped by Matplotlib "
-                    "are deprecated since %(since)s, as they no longer "
-                    "correspond to the styles shipped by seaborn. However, "
-                    "they will remain available as 'seaborn-v0_8-<style>'. "
-                    "Alternatively, directly use the seaborn API instead.")
-                s = s.replace("seaborn", "seaborn-v0_8")
+            if s in _DEPRECATED_SEABORN_STYLES:
+                _api.warn_deprecated("3.6", message=_DEPRECATED_SEABORN_MSG)
+                s = _DEPRECATED_SEABORN_STYLES[s]
         return s
 
     for style in map(fix_style, styles):
@@ -244,17 +248,26 @@ def update_nested_dict(main_dict, new_dict):
     return main_dict
 
 
+class _StyleLibrary(dict):
+    def __getitem__(self, key):
+        if key in _DEPRECATED_SEABORN_STYLES:
+            _api.warn_deprecated("3.6", message=_DEPRECATED_SEABORN_MSG)
+            key = _DEPRECATED_SEABORN_STYLES[key]
+
+        return dict.__getitem__(self, key)
+
+
 # Load style library
 # ==================
 _base_library = read_style_directory(BASE_LIBRARY_PATH)
-library = None
+library = _StyleLibrary()
 available = []
 
 
 def reload_library():
     """Reload the style library."""
-    global library
-    library = update_user_library(_base_library)
+    library.clear()
+    library.update(update_user_library(_base_library))
     available[:] = sorted(library.keys())
 
 

```

