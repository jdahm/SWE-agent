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
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the Legend class and understand how it's currently implemented.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let me try a broader search to find Python files:
```

### ACTION
```
find /testbed -type f -name "*.py" | sort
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
Now let's look for the Legend class implementation:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "class Legend" | head -5
```

### OBSERVATION
```
/testbed/lib/matplotlib/legend.py
```

---

## STEP 4

### RESPONSE
```
Great! Let's examine the Legend class in the legend.py file:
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

## STEP 5

### RESPONSE
```
Let's search for the draggable functionality in the Legend class:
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

## STEP 6

### RESPONSE
```
Now let's look at the `set_draggable` method in more detail:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py --view_range 1079 1112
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

## STEP 7

### RESPONSE
```
Now let's look at the `__init__` method of the Legend class to see where we need to add the draggable parameter:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py --view_range 305 346
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/legend.py:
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
   344	        *,
   345	        ncol=1  # synonym for ncols (backward compatibility)
   346	    ):
```

---

## STEP 8

### RESPONSE
```
Let's also look at the initialization part of the Legend class to see where the draggable property is set:
```

### ACTION
```
grep -n "_draggable" /testbed/lib/matplotlib/legend.py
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
1115:        return self._draggable is not None
```

---

## STEP 9

### RESPONSE
```
Let's see where in the initialization the `_draggable` attribute is set:
```

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/legend.py --view_range 535 545
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/legend.py:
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
```

---

## STEP 10

### RESPONSE
```
Now let's look at the Axes.legend method to see how it creates a Legend instance:
```

### ACTION
```
grep -n "def legend" /testbed/lib/matplotlib/axes/_axes.py
```

### OBSERVATION
```
187:    def legend(self, *args, **kwargs):
```

---

## STEP 11

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/axes/_axes.py --view_range 187 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/axes/_axes.py:
   187	    def legend(self, *args, **kwargs):
   188	        """
   189	        Place a legend on the Axes.
   190	
   191	        Call signatures::
   192	
   193	            legend()
   194	            legend(handles, labels)
   195	            legend(handles=handles)
   196	            legend(labels)
   197	
   198	        The call signatures correspond to the following different ways to use
   199	        this method:
   200
```

---

## STEP 12

### RESPONSE
```
Let's look at the end of the legend method to see how it creates the Legend instance:
```

### ACTION
```
grep -n "return legend" /testbed/lib/matplotlib/axes/_axes.py
```

---

## STEP 13

### RESPONSE
```
Let's look at more of the legend method:
```

### ACTION
```
grep -n "Legend(" /testbed/lib/matplotlib/axes/_axes.py
```

### OBSERVATION
```
307:        self.legend_ = mlegend.Legend(self, handles, labels, **kwargs)
```

---

## STEP 14

### ACTION
```
str_replace_editor view /testbed/lib/matplotlib/axes/_axes.py --view_range 300 310
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/lib/matplotlib/axes/_axes.py:
   300	        """
   301	        handles, labels, extra_args, kwargs = mlegend._parse_legend_args(
   302	                [self],
   303	                *args,
   304	                **kwargs)
   305	        if len(extra_args):
   306	            raise TypeError('legend only accepts two non-keyword arguments')
   307	        self.legend_ = mlegend.Legend(self, handles, labels, **kwargs)
   308	        self.legend_._remove_method = self._remove_legend
   309	        return self.legend_
   310
```

---

## STEP 15

### RESPONSE
```
Based on my analysis, I've identified the necessary changes to implement the feature requested in the PR description. The changes would involve:

1. Adding a `draggable` parameter to the `__init__` method of the `Legend` class in `/testbed/lib/matplotlib/legend.py`
2. Modifying the initialization code to call `set_draggable()` if the `draggable` parameter is True

This would allow users to create a draggable legend directly at creation time by passing `draggable=True` as a keyword argument, rather than having to call `set_draggable()` after legend creation.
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

