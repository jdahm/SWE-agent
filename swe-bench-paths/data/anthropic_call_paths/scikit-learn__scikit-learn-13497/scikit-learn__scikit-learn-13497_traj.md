# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-13497

## Problem Statement
```
Comparing string to array in _estimate_mi
In ``_estimate_mi`` there is ``discrete_features == 'auto'`` but discrete features can be an array of indices or a boolean mask.
This will error in future versions of numpy.
Also this means we never test this function with discrete features != 'auto', it seems?

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the `_estimate_mi` function mentioned in the PR description.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | sort
```

### OBSERVATION
```
/testbed/benchmarks/bench_20newsgroups.py
/testbed/benchmarks/bench_covertype.py
/testbed/benchmarks/bench_feature_expansions.py
/testbed/benchmarks/bench_glm.py
/testbed/benchmarks/bench_glmnet.py
/testbed/benchmarks/bench_isolation_forest.py
/testbed/benchmarks/bench_isotonic.py
/testbed/benchmarks/bench_lasso.py
/testbed/benchmarks/bench_lof.py
/testbed/benchmarks/bench_mnist.py
/testbed/benchmarks/bench_multilabel_metrics.py
/testbed/benchmarks/bench_plot_fastkmeans.py
/testbed/benchmarks/bench_plot_incremental_pca.py
/testbed/benchmarks/bench_plot_lasso_path.py
/testbed/benchmarks/bench_plot_neighbors.py
/testbed/benchmarks/bench_plot_nmf.py
/testbed/benchmarks/bench_plot_omp_lars.py
/testbed/benchmarks/bench_plot_parallel_pairwise.py
/testbed/benchmarks/bench_plot_randomized_svd.py
/testbed/benchmarks/bench_plot_svd.py
/testbed/benchmarks/bench_plot_ward.py
/testbed/benchmarks/bench_random_projections.py
/testbed/benchmarks/bench_rcv1_logreg_convergence.py
/testbed/benchmarks/bench_saga.py
/testbed/benchmarks/bench_sample_without_replacement.py
/testbed/benchmarks/bench_sgd_regression.py
/testbed/benchmarks/bench_sparsify.py
/testbed/benchmarks/bench_text_vectorizers.py
/testbed/benchmarks/bench_tree.py
/testbed/benchmarks/bench_tsne_mnist.py
/testbed/benchmarks/plot_tsne_mnist.py
/testbed/build_tools/circle/list_versions.py
/testbed/build_tools/generate_authors_table.py
/testbed/conftest.py
/testbed/doc/conf.py
/testbed/doc/conftest.py
/testbed/doc/sphinxext/custom_references_resolver.py
/testbed/doc/sphinxext/github_link.py
/testbed/doc/sphinxext/sphinx_issues.py
/testbed/doc/tutorial/machine_learning_map/parse_path.py
/testbed/doc/tutorial/machine_learning_map/pyparsing.py
/testbed/doc/tutorial/machine_learning_map/svg2imagemap.py
/testbed/doc/tutorial/text_analytics/data/languages/fetch_data.py
/testbed/doc/tutorial/text_analytics/data/movie_reviews/fetch_data.py
/testbed/doc/tutorial/text_analytics/data/twenty_newsgroups/fetch_data.py
/testbed/doc/tutorial/text_analytics/skeletons/exercise_01_language_train_model.py
/testbed/doc/tutorial/text_analytics/skeletons/exercise_02_sentiment.py
/testbed/doc/tutorial/text_analytics/solutions/exercise_01_language_train_model.py
/testbed/doc/tutorial/text_analytics/solutions/exercise_02_sentiment.py
/testbed/doc/tutorial/text_analytics/solutions/generate_skeletons.py
/testbed/examples/applications/plot_face_recognition.py
/testbed/examples/applications/plot_model_complexity_influence.py
/testbed/examples/applications/plot_out_of_core_classification.py
/testbed/examples/applications/plot_outlier_detection_housing.py
/testbed/examples/applications/plot_prediction_latency.py
/testbed/examples/applications/plot_species_distribution_modeling.py
/testbed/examples/applications/plot_stock_market.py
/testbed/examples/applications/plot_tomography_l1_reconstruction.py
/testbed/examples/applications/plot_topics_extraction_with_nmf_lda.py
/testbed/examples/applications/svm_gui.py
/testbed/examples/applications/wikipedia_principal_eigenvector.py
/testbed/examples/bicluster/plot_bicluster_newsgroups.py
/testbed/examples/bicluster/plot_spectral_biclustering.py
/testbed/examples/bicluster/plot_spectral_coclustering.py
/testbed/examples/calibration/plot_calibration.py
/testbed/examples/calibration/plot_calibration_curve.py
/testbed/examples/calibration/plot_calibration_multiclass.py
/testbed/examples/calibration/plot_compare_calibration.py
/testbed/examples/classification/plot_classification_probability.py
/testbed/examples/classification/plot_classifier_comparison.py
/testbed/examples/classification/plot_digits_classification.py
/testbed/examples/classification/plot_lda.py
/testbed/examples/classification/plot_lda_qda.py
/testbed/examples/cluster/plot_adjusted_for_chance_measures.py
/testbed/examples/cluster/plot_affinity_propagation.py
/testbed/examples/cluster/plot_agglomerative_clustering.py
/testbed/examples/cluster/plot_agglomerative_clustering_metrics.py
/testbed/examples/cluster/plot_birch_vs_minibatchkmeans.py
/testbed/examples/cluster/plot_cluster_comparison.py
/testbed/examples/cluster/plot_cluster_iris.py
/testbed/examples/cluster/plot_coin_segmentation.py
/testbed/examples/cluster/plot_coin_ward_segmentation.py
/testbed/examples/cluster/plot_color_quantization.py
/testbed/examples/cluster/plot_dbscan.py
/testbed/examples/cluster/plot_dict_face_patches.py
/testbed/examples/cluster/plot_digits_agglomeration.py
/testbed/examples/cluster/plot_digits_linkage.py
/testbed/examples/cluster/plot_face_compress.py
/testbed/examples/cluster/plot_feature_agglomeration_vs_univariate_selection.py
/testbed/examples/cluster/plot_inductive_clustering.py
/testbed/examples/cluster/plot_kmeans_assumptions.py
/testbed/examples/cluster/plot_kmeans_digits.py
/testbed/examples/cluster/plot_kmeans_silhouette_analysis.py
/testbed/examples/cluster/plot_kmeans_stability_low_dim_dense.py
/testbed/examples/cluster/plot_linkage_comparison.py
/testbed/examples/cluster/plot_mean_shift.py
/testbed/examples/cluster/plot_mini_batch_kmeans.py
/testbed/examples/cluster/plot_segmentation_toy.py
/testbed/examples/cluster/plot_ward_structured_vs_unstructured.py
/testbed/examples/compose/plot_column_transformer.py
/testbed/examples/compose/plot_column_transformer_mixed_types.py
/testbed/examples/compose/plot_compare_reduction.py
/testbed/examples/compose/plot_digits_pipe.py
/testbed/examples/compose/plot_feature_union.py
/testbed/examples/compose/plot_transformed_target.py
/testbed/examples/covariance/plot_covariance_estimation.py
/testbed/examples/covariance/plot_lw_vs_oas.py
/testbed/examples/covariance/plot_mahalanobis_distances.py
/testbed/examples/covariance/plot_robust_vs_empirical_covariance.py
/testbed/examples/covariance/plot_sparse_cov.py
/testbed/examples/cross_decomposition/plot_compare_cross_decomposition.py
/testbed/examples/datasets/plot_digits_last_image.py
/testbed/examples/datasets/plot_iris_dataset.py
/testbed/examples/datasets/plot_random_dataset.py
/testbed/examples/datasets/plot_random_multilabel_dataset.py
/testbed/examples/decomposition/plot_beta_divergence.py
/testbed/examples/decomposition/plot_faces_decomposition.py
/testbed/examples/decomposition/plot_ica_blind_source_separation.py
/testbed/examples/decomposition/plot_ica_vs_pca.py
/testbed/examples/decomposition/plot_image_denoising.py
/testbed/examples/decomposition/plot_incremental_pca.py
/testbed/examples/decomposition/plot_kernel_pca.py
/testbed/examples/decomposition/plot_pca_3d.py
/testbed/examples/decomposition/plot_pca_iris.py
/testbed/examples/decomposition/plot_pca_vs_fa_model_selection.py
/testbed/examples/decomposition/plot_pca_vs_lda.py
/testbed/examples/decomposition/plot_sparse_coding.py
/testbed/examples/ensemble/plot_adaboost_hastie_10_2.py
/testbed/examples/ensemble/plot_adaboost_multiclass.py
/testbed/examples/ensemble/plot_adaboost_regression.py
/testbed/examples/ensemble/plot_adaboost_twoclass.py
/testbed/examples/ensemble/plot_bias_variance.py
/testbed/examples/ensemble/plot_ensemble_oob.py
/testbed/examples/ensemble/plot_feature_transformation.py
/testbed/examples/ensemble/plot_forest_importances.py
/testbed/examples/ensemble/plot_forest_importances_faces.py
/testbed/examples/ensemble/plot_forest_iris.py
/testbed/examples/ensemble/plot_gradient_boosting_early_stopping.py
/testbed/examples/ensemble/plot_gradient_boosting_oob.py
/testbed/examples/ensemble/plot_gradient_boosting_quantile.py
/testbed/examples/ensemble/plot_gradient_boosting_regression.py
/testbed/examples/ensemble/plot_gradient_boosting_regularization.py
/testbed/examples/ensemble/plot_isolation_forest.py
/testbed/examples/ensemble/plot_partial_dependence.py
/testbed/examples/ensemble/plot_random_forest_embedding.py
/testbed/examples/ensemble/plot_random_forest_regression_multioutput.py
/testbed/examples/ensemble/plot_voting_decision_regions.py
/testbed/examples/ensemble/plot_voting_probas.py
/testbed/examples/exercises/plot_cv_diabetes.py
/testbed/examples/exercises/plot_cv_digits.py
/testbed/examples/exercises/plot_digits_classification_exercise.py
/testbed/examples/exercises/plot_iris_exercise.py
/testbed/examples/feature_selection/plot_feature_selection.py
/testbed/examples/feature_selection/plot_feature_selection_pipeline.py
/testbed/examples/feature_selection/plot_rfe_digits.py
/testbed/examples/feature_selection/plot_rfe_with_cross_validation.py
/testbed/examples/feature_selection/plot_select_from_model_boston.py
/testbed/examples/gaussian_process/plot_compare_gpr_krr.py
/testbed/examples/gaussian_process/plot_gpc.py
/testbed/examples/gaussian_process/plot_gpc_iris.py
/testbed/examples/gaussian_process/plot_gpc_isoprobability.py
/testbed/examples/gaussian_process/plot_gpc_xor.py
/testbed/examples/gaussian_process/plot_gpr_co2.py
/testbed/examples/gaussian_process/plot_gpr_noisy.py
/testbed/examples/gaussian_process/plot_gpr_noisy_targets.py
/testbed/examples/gaussian_process/plot_gpr_prior_posterior.py
/testbed/examples/impute/plot_iterative_imputer_variants_comparison.py
/testbed/examples/impute/plot_missing_values.py
/testbed/examples/linear_model/plot_ard.py
/testbed/examples/linear_model/plot_bayesian_ridge.py
/testbed/examples/linear_model/plot_huber_vs_ridge.py
/testbed/examples/linear_model/plot_iris_logistic.py
/testbed/examples/linear_model/plot_lasso_and_elasticnet.py
/testbed/examples/linear_model/plot_lasso_coordinate_descent_path.py
/testbed/examples/linear_model/plot_lasso_dense_vs_sparse_data.py
/testbed/examples/linear_model/plot_lasso_lars.py
/testbed/examples/linear_model/plot_lasso_model_selection.py
/testbed/examples/linear_model/plot_logistic.py
/testbed/examples/linear_model/plot_logistic_l1_l2_sparsity.py
/testbed/examples/linear_model/plot_logistic_multinomial.py
/testbed/examples/linear_model/plot_logistic_path.py
/testbed/examples/linear_model/plot_multi_task_lasso_support.py
/testbed/examples/linear_model/plot_ols.py
/testbed/examples/linear_model/plot_ols_3d.py
/testbed/examples/linear_model/plot_ols_ridge_variance.py
/testbed/examples/linear_model/plot_omp.py
/testbed/examples/linear_model/plot_polynomial_interpolation.py
/testbed/examples/linear_model/plot_ransac.py
/testbed/examples/linear_model/plot_ridge_coeffs.py
/testbed/examples/linear_model/plot_ridge_path.py
/testbed/examples/linear_model/plot_robust_fit.py
/testbed/examples/linear_model/plot_sgd_comparison.py
/testbed/examples/linear_model/plot_sgd_early_stopping.py
/testbed/examples/linear_model/plot_sgd_iris.py
/testbed/examples/linear_model/plot_sgd_loss_functions.py
/testbed/examples/linear_model/plot_sgd_penalties.py
/testbed/examples/linear_model/plot_sgd_separating_hyperplane.py
/testbed/examples/linear_model/plot_sgd_weighted_samples.py
/testbed/examples/linear_model/plot_sparse_logistic_regression_20newsgroups.py
/testbed/examples/linear_model/plot_sparse_logistic_regression_mnist.py
/testbed/examples/linear_model/plot_theilsen.py
/testbed/examples/manifold/plot_compare_methods.py
/testbed/examples/manifold/plot_lle_digits.py
/testbed/examples/manifold/plot_manifold_sphere.py
/testbed/examples/manifold/plot_mds.py
/testbed/examples/manifold/plot_swissroll.py
/testbed/examples/manifold/plot_t_sne_perplexity.py
/testbed/examples/mixture/plot_concentration_prior.py
/testbed/examples/mixture/plot_gmm.py
/testbed/examples/mixture/plot_gmm_covariances.py
/testbed/examples/mixture/plot_gmm_pdf.py
/testbed/examples/mixture/plot_gmm_selection.py
/testbed/examples/mixture/plot_gmm_sin.py
/testbed/examples/model_selection/grid_search_text_feature_extraction.py
/testbed/examples/model_selection/plot_confusion_matrix.py
/testbed/examples/model_selection/plot_cv_indices.py
/testbed/examples/model_selection/plot_cv_predict.py
/testbed/examples/model_selection/plot_grid_search_digits.py
/testbed/examples/model_selection/plot_grid_search_refit_callable.py
/testbed/examples/model_selection/plot_learning_curve.py
/testbed/examples/model_selection/plot_multi_metric_evaluation.py
/testbed/examples/model_selection/plot_nested_cross_validation_iris.py
/testbed/examples/model_selection/plot_precision_recall.py
/testbed/examples/model_selection/plot_randomized_search.py
/testbed/examples/model_selection/plot_roc.py
/testbed/examples/model_selection/plot_roc_crossval.py
/testbed/examples/model_selection/plot_underfitting_overfitting.py
/testbed/examples/model_selection/plot_validation_curve.py
/testbed/examples/multioutput/plot_classifier_chain_yeast.py
/testbed/examples/neighbors/plot_classification.py
/testbed/examples/neighbors/plot_digits_kde_sampling.py
/testbed/examples/neighbors/plot_kde_1d.py
/testbed/examples/neighbors/plot_lof_novelty_detection.py
/testbed/examples/neighbors/plot_lof_outlier_detection.py
/testbed/examples/neighbors/plot_nca_classification.py
/testbed/examples/neighbors/plot_nca_dim_reduction.py
/testbed/examples/neighbors/plot_nca_illustration.py
/testbed/examples/neighbors/plot_nearest_centroid.py
/testbed/examples/neighbors/plot_regression.py
/testbed/examples/neighbors/plot_species_kde.py
/testbed/examples/neural_networks/plot_mlp_alpha.py
/testbed/examples/neural_networks/plot_mlp_training_curves.py
/testbed/examples/neural_networks/plot_mnist_filters.py
/testbed/examples/neural_networks/plot_rbm_logistic_classification.py
/testbed/examples/plot_anomaly_comparison.py
/testbed/examples/plot_changed_only_pprint_parameter.py
/testbed/examples/plot_isotonic_regression.py
/testbed/examples/plot_johnson_lindenstrauss_bound.py
/testbed/examples/plot_kernel_approximation.py
/testbed/examples/plot_kernel_ridge_regression.py
/testbed/examples/plot_multilabel.py
/testbed/examples/plot_multioutput_face_completion.py
/testbed/examples/preprocessing/plot_all_scaling.py
/testbed/examples/preprocessing/plot_discretization.py
/testbed/examples/preprocessing/plot_discretization_classification.py
/testbed/examples/preprocessing/plot_discretization_strategies.py
/testbed/examples/preprocessing/plot_function_transformer.py
/testbed/examples/preprocessing/plot_map_data_to_normal.py
/testbed/examples/preprocessing/plot_scaling_importance.py
/testbed/examples/semi_supervised/plot_label_propagation_digits.py
/testbed/examples/semi_supervised/plot_label_propagation_digits_active_learning.py
/testbed/examples/semi_supervised/plot_label_propagation_structure.py
/testbed/examples/semi_supervised/plot_label_propagation_versus_svm_iris.py
/testbed/examples/svm/plot_custom_kernel.py
/testbed/examples/svm/plot_iris_svc.py
/testbed/examples/svm/plot_oneclass.py
/testbed/examples/svm/plot_rbf_parameters.py
/testbed/examples/svm/plot_separating_hyperplane.py
/testbed/examples/svm/plot_separating_hyperplane_unbalanced.py
/testbed/examples/svm/plot_svm_anova.py
/testbed/examples/svm/plot_svm_kernels.py
/testbed/examples/svm/plot_svm_margin.py
/testbed/examples/svm/plot_svm_nonlinear.py
/testbed/examples/svm/plot_svm_regression.py
/testbed/examples/svm/plot_svm_scale_c.py
/testbed/examples/svm/plot_weighted_samples.py
/testbed/examples/text/plot_document_classification_20newsgroups.py
/testbed/examples/text/plot_document_clustering.py
/testbed/examples/text/plot_hashing_vs_dict_vectorizer.py
/testbed/examples/tree/plot_iris_dtc.py
/testbed/examples/tree/plot_tree_regression.py
/testbed/examples/tree/plot_tree_regression_multioutput.py
/testbed/examples/tree/plot_unveil_tree_structure.py
/testbed/maint_tools/sort_whats_new.py
/testbed/setup.py
/testbed/sklearn/__check_build/__init__.py
/testbed/sklearn/__check_build/setup.py
/testbed/sklearn/__init__.py
/testbed/sklearn/_build_utils/__init__.py
/testbed/sklearn/_config.py
/testbed/sklearn/base.py
/testbed/sklearn/calibration.py
/testbed/sklearn/cluster/__init__.py
/testbed/sklearn/cluster/_feature_agglomeration.py
/testbed/sklearn/cluster/affinity_propagation_.py
/testbed/sklearn/cluster/bicluster.py
/testbed/sklearn/cluster/birch.py
/testbed/sklearn/cluster/dbscan_.py
/testbed/sklearn/cluster/hierarchical.py
/testbed/sklearn/cluster/k_means_.py
/testbed/sklearn/cluster/mean_shift_.py
/testbed/sklearn/cluster/optics_.py
/testbed/sklearn/cluster/setup.py
/testbed/sklearn/cluster/spectral.py
/testbed/sklearn/cluster/tests/__init__.py
/testbed/sklearn/cluster/tests/common.py
/testbed/sklearn/compose/__init__.py
/testbed/sklearn/compose/_column_transformer.py
/testbed/sklearn/compose/_target.py
/testbed/sklearn/compose/tests/__init__.py
/testbed/sklearn/covariance/__init__.py
/testbed/sklearn/covariance/elliptic_envelope.py
/testbed/sklearn/covariance/empirical_covariance_.py
/testbed/sklearn/covariance/graph_lasso_.py
/testbed/sklearn/covariance/robust_covariance.py
/testbed/sklearn/covariance/shrunk_covariance_.py
/testbed/sklearn/covariance/tests/__init__.py
/testbed/sklearn/cross_decomposition/__init__.py
/testbed/sklearn/cross_decomposition/cca_.py
/testbed/sklearn/cross_decomposition/pls_.py
/testbed/sklearn/cross_decomposition/tests/__init__.py
/testbed/sklearn/datasets/__init__.py
/testbed/sklearn/datasets/base.py
/testbed/sklearn/datasets/california_housing.py
/testbed/sklearn/datasets/covtype.py
/testbed/sklearn/datasets/kddcup99.py
/testbed/sklearn/datasets/lfw.py
/testbed/sklearn/datasets/mldata.py
/testbed/sklearn/datasets/olivetti_faces.py
/testbed/sklearn/datasets/openml.py
/testbed/sklearn/datasets/rcv1.py
/testbed/sklearn/datasets/samples_generator.py
/testbed/sklearn/datasets/setup.py
/testbed/sklearn/datasets/species_distributions.py
/testbed/sklearn/datasets/svmlight_format.py
/testbed/sklearn/datasets/tests/__init__.py
/testbed/sklearn/datasets/twenty_newsgroups.py
/testbed/sklearn/decomposition/__init__.py
/testbed/sklearn/decomposition/base.py
/testbed/sklearn/decomposition/dict_learning.py
/testbed/sklearn/decomposition/factor_analysis.py
/testbed/sklearn/decomposition/fastica_.py
/testbed/sklearn/decomposition/incremental_pca.py
/testbed/sklearn/decomposition/kernel_pca.py
/testbed/sklearn/decomposition/nmf.py
/testbed/sklearn/decomposition/online_lda.py
/testbed/sklearn/decomposition/pca.py
/testbed/sklearn/decomposition/setup.py
/testbed/sklearn/decomposition/sparse_pca.py
/testbed/sklearn/decomposition/tests/__init__.py
/testbed/sklearn/decomposition/truncated_svd.py
/testbed/sklearn/discriminant_analysis.py
/testbed/sklearn/dummy.py
/testbed/sklearn/ensemble/__init__.py
/testbed/sklearn/ensemble/_gb_losses.py
/testbed/sklearn/ensemble/bagging.py
/testbed/sklearn/ensemble/base.py
/testbed/sklearn/ensemble/forest.py
/testbed/sklearn/ensemble/gradient_boosting.py
/testbed/sklearn/ensemble/iforest.py
/testbed/sklearn/ensemble/partial_dependence.py
/testbed/sklearn/ensemble/setup.py
/testbed/sklearn/ensemble/tests/__init__.py
/testbed/sklearn/ensemble/voting_classifier.py
/testbed/sklearn/ensemble/weight_boosting.py
/testbed/sklearn/exceptions.py
/testbed/sklearn/externals/__init__.py
/testbed/sklearn/externals/_arff.py
/testbed/sklearn/externals/_pilutil.py
/testbed/sklearn/externals/conftest.py
/testbed/sklearn/externals/joblib/__init__.py
/testbed/sklearn/externals/joblib/_compat.py
/testbed/sklearn/externals/joblib/_dask.py
/testbed/sklearn/externals/joblib/_memmapping_reducer.py
/testbed/sklearn/externals/joblib/_memory_helpers.py
/testbed/sklearn/externals/joblib/_multiprocessing_helpers.py
/testbed/sklearn/externals/joblib/_parallel_backends.py
/testbed/sklearn/externals/joblib/_store_backends.py
/testbed/sklearn/externals/joblib/backports.py
/testbed/sklearn/externals/joblib/compressor.py
/testbed/sklearn/externals/joblib/disk.py
/testbed/sklearn/externals/joblib/executor.py
/testbed/sklearn/externals/joblib/externals/__init__.py
/testbed/sklearn/externals/joblib/externals/cloudpickle/__init__.py
/testbed/sklearn/externals/joblib/externals/cloudpickle/cloudpickle.py
/testbed/sklearn/externals/joblib/externals/loky/__init__.py
/testbed/sklearn/externals/joblib/externals/loky/_base.py
/testbed/sklearn/externals/joblib/externals/loky/backend/__init__.py
/testbed/sklearn/externals/joblib/externals/loky/backend/_posix_reduction.py
/testbed/sklearn/externals/joblib/externals/loky/backend/_posix_wait.py
/testbed/sklearn/externals/joblib/externals/loky/backend/_win_reduction.py
/testbed/sklearn/externals/joblib/externals/loky/backend/_win_wait.py
/testbed/sklearn/externals/joblib/externals/loky/backend/compat.py
/testbed/sklearn/externals/joblib/externals/loky/backend/compat_posix.py
/testbed/sklearn/externals/joblib/externals/loky/backend/compat_win32.py
/testbed/sklearn/externals/joblib/externals/loky/backend/context.py
/testbed/sklearn/externals/joblib/externals/loky/backend/fork_exec.py
/testbed/sklearn/externals/joblib/externals/loky/backend/managers.py
/testbed/sklearn/externals/joblib/externals/loky/backend/popen_loky_posix.py
/testbed/sklearn/externals/joblib/externals/loky/backend/popen_loky_win32.py
/testbed/sklearn/externals/joblib/externals/loky/backend/process.py
/testbed/sklearn/externals/joblib/externals/loky/backend/queues.py
/testbed/sklearn/externals/joblib/externals/loky/backend/reduction.py
/testbed/sklearn/externals/joblib/externals/loky/backend/semaphore_tracker.py
/testbed/sklearn/externals/joblib/externals/loky/backend/semlock.py
/testbed/sklearn/externals/joblib/externals/loky/backend/spawn.py
/testbed/sklearn/externals/joblib/externals/loky/backend/synchronize.py
/testbed/sklearn/externals/joblib/externals/loky/backend/utils.py
/testbed/sklearn/externals/joblib/externals/loky/cloudpickle_wrapper.py
/testbed/sklearn/externals/joblib/externals/loky/process_executor.py
/testbed/sklearn/externals/joblib/externals/loky/reusable_executor.py
/testbed/sklearn/externals/joblib/format_stack.py
/testbed/sklearn/externals/joblib/func_inspect.py
/testbed/sklearn/externals/joblib/hashing.py
/testbed/sklearn/externals/joblib/logger.py
/testbed/sklearn/externals/joblib/memory.py
/testbed/sklearn/externals/joblib/my_exceptions.py
/testbed/sklearn/externals/joblib/numpy_pickle.py
/testbed/sklearn/externals/joblib/numpy_pickle_compat.py
/testbed/sklearn/externals/joblib/numpy_pickle_utils.py
/testbed/sklearn/externals/joblib/parallel.py
/testbed/sklearn/externals/joblib/pool.py
/testbed/sklearn/externals/joblib/testing.py
/testbed/sklearn/externals/setup.py
/testbed/sklearn/externals/six.py
/testbed/sklearn/feature_extraction/__init__.py
/testbed/sklearn/feature_extraction/dict_vectorizer.py
/testbed/sklearn/feature_extraction/hashing.py
/testbed/sklearn/feature_extraction/image.py
/testbed/sklearn/feature_extraction/setup.py
/testbed/sklearn/feature_extraction/stop_words.py
/testbed/sklearn/feature_extraction/tests/__init__.py
/testbed/sklearn/feature_extraction/text.py
/testbed/sklearn/feature_selection/__init__.py
/testbed/sklearn/feature_selection/base.py
/testbed/sklearn/feature_selection/from_model.py
/testbed/sklearn/feature_selection/mutual_info_.py
/testbed/sklearn/feature_selection/rfe.py
/testbed/sklearn/feature_selection/tests/__init__.py
/testbed/sklearn/feature_selection/univariate_selection.py
/testbed/sklearn/feature_selection/variance_threshold.py
/testbed/sklearn/gaussian_process/__init__.py
/testbed/sklearn/gaussian_process/correlation_models.py
/testbed/sklearn/gaussian_process/gpc.py
/testbed/sklearn/gaussian_process/gpr.py
/testbed/sklearn/gaussian_process/kernels.py
/testbed/sklearn/gaussian_process/regression_models.py
/testbed/sklearn/gaussian_process/tests/__init__.py
/testbed/sklearn/impute.py
/testbed/sklearn/isotonic.py
/testbed/sklearn/kernel_approximation.py
/testbed/sklearn/kernel_ridge.py
/testbed/sklearn/linear_model/__init__.py
/testbed/sklearn/linear_model/base.py
/testbed/sklearn/linear_model/bayes.py
/testbed/sklearn/linear_model/coordinate_descent.py
/testbed/sklearn/linear_model/huber.py
/testbed/sklearn/linear_model/least_angle.py
/testbed/sklearn/linear_model/logistic.py
/testbed/sklearn/linear_model/omp.py
/testbed/sklearn/linear_model/passive_aggressive.py
/testbed/sklearn/linear_model/perceptron.py
/testbed/sklearn/linear_model/ransac.py
/testbed/sklearn/linear_model/ridge.py
/testbed/sklearn/linear_model/sag.py
/testbed/sklearn/linear_model/setup.py
/testbed/sklearn/linear_model/stochastic_gradient.py
/testbed/sklearn/linear_model/tests/__init__.py
/testbed/sklearn/linear_model/theil_sen.py
/testbed/sklearn/manifold/__init__.py
/testbed/sklearn/manifold/isomap.py
/testbed/sklearn/manifold/locally_linear.py
/testbed/sklearn/manifold/mds.py
/testbed/sklearn/manifold/setup.py
/testbed/sklearn/manifold/spectral_embedding_.py
/testbed/sklearn/manifold/t_sne.py
/testbed/sklearn/manifold/tests/__init__.py
/testbed/sklearn/metrics/__init__.py
/testbed/sklearn/metrics/base.py
/testbed/sklearn/metrics/classification.py
/testbed/sklearn/metrics/cluster/__init__.py
/testbed/sklearn/metrics/cluster/bicluster.py
/testbed/sklearn/metrics/cluster/setup.py
/testbed/sklearn/metrics/cluster/supervised.py
/testbed/sklearn/metrics/cluster/tests/__init__.py
/testbed/sklearn/metrics/cluster/unsupervised.py
/testbed/sklearn/metrics/pairwise.py
/testbed/sklearn/metrics/ranking.py
/testbed/sklearn/metrics/regression.py
/testbed/sklearn/metrics/scorer.py
/testbed/sklearn/metrics/setup.py
/testbed/sklearn/metrics/tests/__init__.py
/testbed/sklearn/mixture/__init__.py
/testbed/sklearn/mixture/base.py
/testbed/sklearn/mixture/bayesian_mixture.py
/testbed/sklearn/mixture/gaussian_mixture.py
/testbed/sklearn/mixture/tests/__init__.py
/testbed/sklearn/model_selection/__init__.py
/testbed/sklearn/model_selection/_search.py
/testbed/sklearn/model_selection/_split.py
/testbed/sklearn/model_selection/_validation.py
/testbed/sklearn/model_selection/tests/__init__.py
/testbed/sklearn/model_selection/tests/common.py
/testbed/sklearn/multiclass.py
/testbed/sklearn/multioutput.py
/testbed/sklearn/naive_bayes.py
/testbed/sklearn/neighbors/__init__.py
/testbed/sklearn/neighbors/base.py
/testbed/sklearn/neighbors/classification.py
/testbed/sklearn/neighbors/graph.py
/testbed/sklearn/neighbors/kde.py
/testbed/sklearn/neighbors/lof.py
/testbed/sklearn/neighbors/nca.py
/testbed/sklearn/neighbors/nearest_centroid.py
/testbed/sklearn/neighbors/regression.py
/testbed/sklearn/neighbors/setup.py
/testbed/sklearn/neighbors/tests/__init__.py
/testbed/sklearn/neighbors/unsupervised.py
/testbed/sklearn/neural_network/__init__.py
/testbed/sklearn/neural_network/_base.py
/testbed/sklearn/neural_network/_stochastic_optimizers.py
/testbed/sklearn/neural_network/multilayer_perceptron.py
/testbed/sklearn/neural_network/rbm.py
/testbed/sklearn/neural_network/tests/__init__.py
/testbed/sklearn/pipeline.py
/testbed/sklearn/preprocessing/__init__.py
/testbed/sklearn/preprocessing/_discretization.py
/testbed/sklearn/preprocessing/_encoders.py
/testbed/sklearn/preprocessing/_function_transformer.py
/testbed/sklearn/preprocessing/base.py
/testbed/sklearn/preprocessing/data.py
/testbed/sklearn/preprocessing/imputation.py
/testbed/sklearn/preprocessing/label.py
/testbed/sklearn/preprocessing/setup.py
/testbed/sklearn/preprocessing/tests/__init__.py
/testbed/sklearn/random_projection.py
/testbed/sklearn/semi_supervised/__init__.py
/testbed/sklearn/semi_supervised/label_propagation.py
/testbed/sklearn/semi_supervised/tests/__init__.py
/testbed/sklearn/setup.py
/testbed/sklearn/svm/__init__.py
/testbed/sklearn/svm/base.py
/testbed/sklearn/svm/bounds.py
/testbed/sklearn/svm/classes.py
/testbed/sklearn/svm/setup.py
/testbed/sklearn/svm/tests/__init__.py
/testbed/sklearn/tests/__init__.py
/testbed/sklearn/tree/__init__.py
/testbed/sklearn/tree/_reingold_tilford.py
/testbed/sklearn/tree/export.py
/testbed/sklearn/tree/setup.py
/testbed/sklearn/tree/tests/__init__.py
/testbed/sklearn/tree/tree.py
/testbed/sklearn/utils/__init__.py
/testbed/sklearn/utils/_joblib.py
/testbed/sklearn/utils/_pprint.py
/testbed/sklearn/utils/_scipy_sparse_lsqr_backport.py
/testbed/sklearn/utils/_show_versions.py
/testbed/sklearn/utils/class_weight.py
/testbed/sklearn/utils/deprecation.py
/testbed/sklearn/utils/estimator_checks.py
/testbed/sklearn/utils/extmath.py
/testbed/sklearn/utils/fixes.py
/testbed/sklearn/utils/graph.py
/testbed/sklearn/utils/linear_assignment_.py
/testbed/sklearn/utils/metaestimators.py
/testbed/sklearn/utils/mocking.py
/testbed/sklearn/utils/multiclass.py
/testbed/sklearn/utils/optimize.py
/testbed/sklearn/utils/random.py
/testbed/sklearn/utils/setup.py
/testbed/sklearn/utils/sparsefuncs.py
/testbed/sklearn/utils/stats.py
/testbed/sklearn/utils/testing.py
/testbed/sklearn/utils/tests/__init__.py
/testbed/sklearn/utils/validation.py
```

---

## STEP 2

### RESPONSE
```
Now let's search for the `_estimate_mi` function mentioned in the PR description:
```

### ACTION
```
grep -r "_estimate_mi" /testbed --include="*.py"
```

### OBSERVATION
```
/testbed/sklearn/feature_selection/mutual_info_.py:def _estimate_mi(X, y, discrete_features='auto', discrete_target=False,
/testbed/sklearn/feature_selection/mutual_info_.py:    return _estimate_mi(X, y, discrete_features, False, n_neighbors,
/testbed/sklearn/feature_selection/mutual_info_.py:    return _estimate_mi(X, y, discrete_features, True, n_neighbors,
```

---

## STEP 3

### RESPONSE
```
Great! I found the `_estimate_mi` function in `/testbed/sklearn/feature_selection/mutual_info_.py`. Let's examine this file to understand the issue:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # Author: Nikolay Mayorov <n59_ru@hotmail.com>
     2 # License: 3-clause BSD
     3 
     4 import numpy as np
     5 from scipy.sparse import issparse
     6 from scipy.special import digamma
     7 
     8 from ..metrics.cluster.supervised import mutual_info_score
     9 from ..neighbors import NearestNeighbors
    10 from ..preprocessing import scale
    11 from ..utils import check_random_state
    12 from ..utils.fixes import _astype_copy_false
    13 from ..utils.validation import check_X_y
    14 from ..utils.multiclass import check_classification_targets
    15 
    16 
    17 def _compute_mi_cc(x, y, n_neighbors):
    18 ... eliding lines 18-75 ...
    76 
    77 
    78 def _compute_mi_cd(c, d, n_neighbors):
    79 ... eliding lines 79-146 ...
   147 
   148 
   149 def _compute_mi(x, y, x_discrete, y_discrete, n_neighbors=3):
   150 ... eliding lines 150-162 ...
   163 
   164 
   165 def _iterate_columns(X, columns=None):
   166 ... eliding lines 166-192 ...
   193 
   194 
   195 def _estimate_mi(X, y, discrete_features='auto', discrete_target=False,
   196                  n_neighbors=3, copy=True, random_state=None):
   197 ... eliding lines 197-290 ...
   291 
   292 
   293 def mutual_info_regression(X, y, discrete_features='auto', n_neighbors=3,
   294                            copy=True, random_state=None):
   295 ... eliding lines 295-369 ...
   370 
   371 
   372 def mutual_info_classif(X, y, discrete_features='auto', n_neighbors=3,
   373                         copy=True, random_state=None):
   374 ... eliding lines 374-449 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the `_estimate_mi` function specifically:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 195 220
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   195	def _estimate_mi(X, y, discrete_features='auto', discrete_target=False,
   196	                 n_neighbors=3, copy=True, random_state=None):
   197	    """Estimate mutual information between the features and the target.
   198	
   199	    Parameters
   200	    ----------
   201	    X : array_like or sparse matrix, shape (n_samples, n_features)
   202	        Feature matrix.
   203	
   204	    y : array_like, shape (n_samples,)
   205	        Target vector.
   206	
   207	    discrete_features : {'auto', bool, array_like}, default 'auto'
   208	        If bool, then determines whether to consider all features discrete
   209	        or continuous. If array, then it should be either a boolean mask
   210	        with shape (n_features,) or array with indices of discrete features.
   211	        If 'auto', it is assigned to False for dense `X` and to True for
   212	        sparse `X`.
   213	
   214	    discrete_target : bool, default False
   215	        Whether to consider `y` as a discrete variable.
   216	
   217	    n_neighbors : int, default 3
   218	        Number of neighbors to use for MI estimation for continuous variables,
   219	        see [1]_ and [2]_. Higher values reduce variance of the estimation, but
   220	        could introduce a bias.
```

---

## STEP 5

### RESPONSE
```
Let's continue reading the function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 220 250
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   220	        could introduce a bias.
   221	
   222	    copy : bool, default True
   223	        Whether to make a copy of the given data. If set to False, the initial
   224	        data will be overwritten.
   225	
   226	    random_state : int, RandomState instance or None, optional, default None
   227	        The seed of the pseudo random number generator for adding small noise
   228	        to continuous variables in order to remove repeated values.  If int,
   229	        random_state is the seed used by the random number generator; If
   230	        RandomState instance, random_state is the random number generator; If
   231	        None, the random number generator is the RandomState instance used by
   232	        `np.random`.
   233	
   234	    Returns
   235	    -------
   236	    mi : ndarray, shape (n_features,)
   237	        Estimated mutual information between each feature and the target.
   238	        A negative value will be replaced by 0.
   239	
   240	    References
   241	    ----------
   242	    .. [1] A. Kraskov, H. Stogbauer and P. Grassberger, "Estimating mutual
   243	           information". Phys. Rev. E 69, 2004.
   244	    .. [2] B. C. Ross "Mutual Information between Discrete and Continuous
   245	           Data Sets". PLoS ONE 9(2), 2014.
   246	    """
   247	    X, y = check_X_y(X, y, accept_sparse='csc', y_numeric=not discrete_target)
   248	    n_samples, n_features = X.shape
   249	
   250	    if discrete_features == 'auto':
```

---

## STEP 6

### RESPONSE
```
Let's continue to see the problematic part:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 250 280
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   250	    if discrete_features == 'auto':
   251	        discrete_features = issparse(X)
   252	
   253	    if isinstance(discrete_features, bool):
   254	        discrete_mask = np.empty(n_features, dtype=bool)
   255	        discrete_mask.fill(discrete_features)
   256	    else:
   257	        discrete_features = np.asarray(discrete_features)
   258	        if discrete_features.dtype != 'bool':
   259	            discrete_mask = np.zeros(n_features, dtype=bool)
   260	            discrete_mask[discrete_features] = True
   261	        else:
   262	            discrete_mask = discrete_features
   263	
   264	    continuous_mask = ~discrete_mask
   265	    if np.any(continuous_mask) and issparse(X):
   266	        raise ValueError("Sparse matrix `X` can't have continuous features.")
   267	
   268	    rng = check_random_state(random_state)
   269	    if np.any(continuous_mask):
   270	        if copy:
   271	            X = X.copy()
   272	
   273	        if not discrete_target:
   274	            X[:, continuous_mask] = scale(X[:, continuous_mask],
   275	                                          with_mean=False, copy=False)
   276	
   277	        # Add small noise to continuous features as advised in Kraskov et. al.
   278	        X = X.astype(float, **_astype_copy_false(X))
   279	        means = np.maximum(1, np.mean(np.abs(X[:, continuous_mask]), axis=0))
   280	        X[:, continuous_mask] += 1e-10 * means * rng.randn(
```

---

## STEP 7

### RESPONSE
```
Let's continue to see the rest of the function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 280 290
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   280	        X[:, continuous_mask] += 1e-10 * means * rng.randn(
   281	                n_samples, np.sum(continuous_mask))
   282	
   283	    if not discrete_target:
   284	        y = scale(y, with_mean=False)
   285	        y += 1e-10 * np.maximum(1, np.mean(np.abs(y))) * rng.randn(n_samples)
   286	
   287	    mi = [_compute_mi(x, y, discrete_feature, discrete_target, n_neighbors) for
   288	          x, discrete_feature in zip(_iterate_columns(X), discrete_mask)]
   289	
   290	    return np.array(mi)
```

---

## STEP 8

### RESPONSE
```
Now let's look at how this function is called:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 290 310
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   290	    return np.array(mi)
   291	
   292	
   293	def mutual_info_regression(X, y, discrete_features='auto', n_neighbors=3,
   294	                           copy=True, random_state=None):
   295	    """Estimate mutual information for a continuous target variable.
   296	
   297	    Mutual information (MI) [1]_ between two random variables is a non-negative
   298	    value, which measures the dependency between the variables. It is equal
   299	    to zero if and only if two random variables are independent, and higher
   300	    values mean higher dependency.
   301	
   302	    The function relies on nonparametric methods based on entropy estimation
   303	    from k-nearest neighbors distances as described in [2]_ and [3]_. Both
   304	    methods are based on the idea originally proposed in [4]_.
   305	
   306	    It can be used for univariate features selection, read more in the
   307	    :ref:`User Guide <univariate_feature_selection>`.
   308	
   309	    Parameters
   310	    ----------
```

---

## STEP 9

### RESPONSE
```
Let's look at the function calls to `_estimate_mi`:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 350 370
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   350	       For example, pixel intensities of an image are discrete features
   351	       (but hardly categorical) and you will get better results if mark them
   352	       as such. Also note, that treating a continuous variable as discrete and
   353	       vice versa will usually give incorrect results, so be attentive about that.
   354	    2. True mutual information can't be negative. If its estimate turns out
   355	       to be negative, it is replaced by zero.
   356	
   357	    References
   358	    ----------
   359	    .. [1] `Mutual Information <https://en.wikipedia.org/wiki/Mutual_information>`_
   360	           on Wikipedia.
   361	    .. [2] A. Kraskov, H. Stogbauer and P. Grassberger, "Estimating mutual
   362	           information". Phys. Rev. E 69, 2004.
   363	    .. [3] B. C. Ross "Mutual Information between Discrete and Continuous
   364	           Data Sets". PLoS ONE 9(2), 2014.
   365	    .. [4] L. F. Kozachenko, N. N. Leonenko, "Sample Estimate of the Entropy
   366	           of a Random Vector", Probl. Peredachi Inf., 23:2 (1987), 9-16
   367	    """
   368	    return _estimate_mi(X, y, discrete_features, False, n_neighbors,
   369	                        copy, random_state)
   370
```

---

## STEP 10

### RESPONSE
```
Let's look at the other call to `_estimate_mi`:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/feature_selection/mutual_info_.py --view_range 430 450
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/feature_selection/mutual_info_.py:
   430	       (but hardly categorical) and you will get better results if mark them
   431	       as such. Also note, that treating a continuous variable as discrete and
   432	       vice versa will usually give incorrect results, so be attentive about that.
   433	    2. True mutual information can't be negative. If its estimate turns out
   434	       to be negative, it is replaced by zero.
   435	
   436	    References
   437	    ----------
   438	    .. [1] `Mutual Information <https://en.wikipedia.org/wiki/Mutual_information>`_
   439	           on Wikipedia.
   440	    .. [2] A. Kraskov, H. Stogbauer and P. Grassberger, "Estimating mutual
   441	           information". Phys. Rev. E 69, 2004.
   442	    .. [3] B. C. Ross "Mutual Information between Discrete and Continuous
   443	           Data Sets". PLoS ONE 9(2), 2014.
   444	    .. [4] L. F. Kozachenko, N. N. Leonenko, "Sample Estimate of the Entropy
   445	           of a Random Vector:, Probl. Peredachi Inf., 23:2 (1987), 9-16
   446	    """
   447	    check_classification_targets(y)
   448	    return _estimate_mi(X, y, discrete_features, True, n_neighbors,
   449	                        copy, random_state)
   450
```

---

## STEP 11

### RESPONSE
```
Based on my analysis, I've identified the issue mentioned in the PR description. In the `_estimate_mi` function, there's a comparison `discrete_features == 'auto'` on line 250, but as the PR description points out, `discrete_features` can be an array of indices or a boolean mask, not just the string 'auto'. 

This comparison will cause an error in future versions of NumPy when comparing a string to an array. The issue is in the `/testbed/sklearn/feature_selection/mutual_info_.py` file, specifically in the `_estimate_mi` function around line 250.

The necessary change would be to modify the comparison to properly handle the case when `discrete_features` is an array, likely by using `isinstance(discrete_features, str)` instead of direct equality comparison.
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

## STEP 12

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/feature_selection/mutual_info_.py b/sklearn/feature_selection/mutual_info_.py
--- a/sklearn/feature_selection/mutual_info_.py
+++ b/sklearn/feature_selection/mutual_info_.py
@@ -10,7 +10,7 @@
 from ..preprocessing import scale
 from ..utils import check_random_state
 from ..utils.fixes import _astype_copy_false
-from ..utils.validation import check_X_y
+from ..utils.validation import check_array, check_X_y
 from ..utils.multiclass import check_classification_targets
 
 
@@ -247,14 +247,16 @@ def _estimate_mi(X, y, discrete_features='auto', discrete_target=False,
     X, y = check_X_y(X, y, accept_sparse='csc', y_numeric=not discrete_target)
     n_samples, n_features = X.shape
 
-    if discrete_features == 'auto':
-        discrete_features = issparse(X)
-
-    if isinstance(discrete_features, bool):
+    if isinstance(discrete_features, (str, bool)):
+        if isinstance(discrete_features, str):
+            if discrete_features == 'auto':
+                discrete_features = issparse(X)
+            else:
+                raise ValueError("Invalid string value for discrete_features.")
         discrete_mask = np.empty(n_features, dtype=bool)
         discrete_mask.fill(discrete_features)
     else:
-        discrete_features = np.asarray(discrete_features)
+        discrete_features = check_array(discrete_features, ensure_2d=False)
         if discrete_features.dtype != 'bool':
             discrete_mask = np.zeros(n_features, dtype=bool)
             discrete_mask[discrete_features] = True

```

