# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-15512

## Problem Statement
```
Return values of non converged affinity propagation clustering
The affinity propagation Documentation states: 
"When the algorithm does not converge, it returns an empty array as cluster_center_indices and -1 as label for each training sample."

Example:
```python
from sklearn.cluster import AffinityPropagation
import pandas as pd

data = pd.DataFrame([[1,0,0,0,0,0],[0,1,1,1,0,0],[0,0,1,0,0,1]])
af = AffinityPropagation(affinity='euclidean', verbose=True, copy=False, max_iter=2).fit(data)

print(af.cluster_centers_indices_)
print(af.labels_)

```
I would expect that the clustering here (which does not converge) prints first an empty List and then [-1,-1,-1], however, I get [2] as cluster center and [0,0,0] as cluster labels. 
The only way I currently know if the clustering fails is if I use the verbose option, however that is very unhandy. A hacky solution is to check if max_iter == n_iter_ but it could have converged exactly 15 iterations before max_iter (although unlikely).
I am not sure if this is intended behavior and the documentation is wrong?

For my use-case within a bigger script, I would prefer to get back -1 values or have a property to check if it has converged, as otherwise, a user might not be aware that the clustering never converged.


#### Versions
System:
    python: 3.6.7 | packaged by conda-forge | (default, Nov 21 2018, 02:32:25)  [GCC 4.8.2 20140120 (Red Hat 4.8.2-15)]
executable: /home/jenniferh/Programs/anaconda3/envs/TF_RDKit_1_19/bin/python
   machine: Linux-4.15.0-52-generic-x86_64-with-debian-stretch-sid
BLAS:
    macros: SCIPY_MKL_H=None, HAVE_CBLAS=None
  lib_dirs: /home/jenniferh/Programs/anaconda3/envs/TF_RDKit_1_19/lib
cblas_libs: mkl_rt, pthread
Python deps:
    pip: 18.1
   setuptools: 40.6.3
   sklearn: 0.20.3
   numpy: 1.15.4
   scipy: 1.2.0
   Cython: 0.29.2
   pandas: 0.23.4



```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files for affinity propagation clustering.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let me try a more general search to find Python files:
```

### ACTION
```
find /testbed -type f -name "*.py" | sort
```

### OBSERVATION
```
/testbed/benchmarks/bench_20newsgroups.py
/testbed/benchmarks/bench_covertype.py
/testbed/benchmarks/bench_feature_expansions.py
/testbed/benchmarks/bench_glm.py
/testbed/benchmarks/bench_glmnet.py
/testbed/benchmarks/bench_hist_gradient_boosting.py
/testbed/benchmarks/bench_hist_gradient_boosting_higgsboson.py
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
/testbed/examples/cluster/plot_agglomerative_dendrogram.py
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
/testbed/examples/cluster/plot_optics.py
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
/testbed/examples/ensemble/plot_random_forest_embedding.py
/testbed/examples/ensemble/plot_random_forest_regression_multioutput.py
/testbed/examples/ensemble/plot_stack_predictors.py
/testbed/examples/ensemble/plot_voting_decision_regions.py
/testbed/examples/ensemble/plot_voting_probas.py
/testbed/examples/ensemble/plot_voting_regressor.py
/testbed/examples/exercises/plot_cv_diabetes.py
/testbed/examples/exercises/plot_cv_digits.py
/testbed/examples/exercises/plot_digits_classification_exercise.py
/testbed/examples/exercises/plot_iris_exercise.py
/testbed/examples/feature_selection/plot_f_test_vs_mi.py
/testbed/examples/feature_selection/plot_feature_selection.py
/testbed/examples/feature_selection/plot_feature_selection_pipeline.py
/testbed/examples/feature_selection/plot_permutation_test_for_classification.py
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
/testbed/examples/inspection/plot_partial_dependence.py
/testbed/examples/inspection/plot_permutation_importance.py
/testbed/examples/inspection/plot_permutation_importance_multicollinear.py
/testbed/examples/linear_model/plot_ard.py
/testbed/examples/linear_model/plot_bayesian_ridge.py
/testbed/examples/linear_model/plot_bayesian_ridge_curvefit.py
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
/testbed/examples/model_selection/plot_train_error_vs_test_error.py
/testbed/examples/model_selection/plot_underfitting_overfitting.py
/testbed/examples/model_selection/plot_validation_curve.py
/testbed/examples/multioutput/plot_classifier_chain_yeast.py
/testbed/examples/neighbors/approximate_nearest_neighbors.py
/testbed/examples/neighbors/plot_caching_nearest_neighbors.py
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
/testbed/examples/plot_partial_dependence_visualization_api.py
/testbed/examples/plot_roc_curve_visualization_api.py
/testbed/examples/preprocessing/plot_all_scaling.py
/testbed/examples/preprocessing/plot_discretization.py
/testbed/examples/preprocessing/plot_discretization_classification.py
/testbed/examples/preprocessing/plot_discretization_strategies.py
/testbed/examples/preprocessing/plot_function_transformer.py
/testbed/examples/preprocessing/plot_map_data_to_normal.py
/testbed/examples/preprocessing/plot_scaling_importance.py
/testbed/examples/release_highlights/plot_release_highlights_0_22_0.py
/testbed/examples/semi_supervised/plot_label_propagation_digits.py
/testbed/examples/semi_supervised/plot_label_propagation_digits_active_learning.py
/testbed/examples/semi_supervised/plot_label_propagation_structure.py
/testbed/examples/semi_supervised/plot_label_propagation_versus_svm_iris.py
/testbed/examples/svm/plot_custom_kernel.py
/testbed/examples/svm/plot_iris_svc.py
/testbed/examples/svm/plot_linearsvc_support_vectors.py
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
/testbed/examples/svm/plot_svm_tie_breaking.py
/testbed/examples/svm/plot_weighted_samples.py
/testbed/examples/text/plot_document_classification_20newsgroups.py
/testbed/examples/text/plot_document_clustering.py
/testbed/examples/text/plot_hashing_vs_dict_vectorizer.py
/testbed/examples/tree/plot_cost_complexity_pruning.py
/testbed/examples/tree/plot_iris_dtc.py
/testbed/examples/tree/plot_tree_regression.py
/testbed/examples/tree/plot_tree_regression_multioutput.py
/testbed/examples/tree/plot_unveil_tree_structure.py
/testbed/maint_tools/sort_whats_new.py
/testbed/maint_tools/test_docstrings.py
/testbed/setup.py
/testbed/sklearn/__check_build/__init__.py
/testbed/sklearn/__check_build/setup.py
/testbed/sklearn/__init__.py
/testbed/sklearn/_build_utils/__init__.py
/testbed/sklearn/_build_utils/deprecated_modules.py
/testbed/sklearn/_build_utils/openmp_helpers.py
/testbed/sklearn/_config.py
/testbed/sklearn/base.py
/testbed/sklearn/calibration.py
/testbed/sklearn/cluster/__init__.py
/testbed/sklearn/cluster/_affinity_propagation.py
/testbed/sklearn/cluster/_bicluster.py
/testbed/sklearn/cluster/_birch.py
/testbed/sklearn/cluster/_dbscan.py
/testbed/sklearn/cluster/_feature_agglomeration.py
/testbed/sklearn/cluster/_hierarchical.py
/testbed/sklearn/cluster/_k_means.py
/testbed/sklearn/cluster/_mean_shift.py
/testbed/sklearn/cluster/_optics.py
/testbed/sklearn/cluster/_spectral.py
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
/testbed/sklearn/cluster/tests/test_affinity_propagation.py
/testbed/sklearn/cluster/tests/test_bicluster.py
/testbed/sklearn/cluster/tests/test_birch.py
/testbed/sklearn/cluster/tests/test_dbscan.py
/testbed/sklearn/cluster/tests/test_feature_agglomeration.py
/testbed/sklearn/cluster/tests/test_hierarchical.py
/testbed/sklearn/cluster/tests/test_k_means.py
/testbed/sklearn/cluster/tests/test_mean_shift.py
/testbed/sklearn/cluster/tests/test_optics.py
/testbed/sklearn/cluster/tests/test_spectral.py
/testbed/sklearn/compose/__init__.py
/testbed/sklearn/compose/_column_transformer.py
/testbed/sklearn/compose/_target.py
/testbed/sklearn/compose/tests/__init__.py
/testbed/sklearn/compose/tests/test_column_transformer.py
/testbed/sklearn/compose/tests/test_target.py
/testbed/sklearn/conftest.py
/testbed/sklearn/covariance/__init__.py
/testbed/sklearn/covariance/_elliptic_envelope.py
/testbed/sklearn/covariance/_empirical_covariance.py
/testbed/sklearn/covariance/_graph_lasso.py
/testbed/sklearn/covariance/_robust_covariance.py
/testbed/sklearn/covariance/_shrunk_covariance.py
/testbed/sklearn/covariance/elliptic_envelope.py
/testbed/sklearn/covariance/empirical_covariance_.py
/testbed/sklearn/covariance/graph_lasso_.py
/testbed/sklearn/covariance/robust_covariance.py
/testbed/sklearn/covariance/shrunk_covariance_.py
/testbed/sklearn/covariance/tests/__init__.py
/testbed/sklearn/covariance/tests/test_covariance.py
/testbed/sklearn/covariance/tests/test_elliptic_envelope.py
/testbed/sklearn/covariance/tests/test_graphical_lasso.py
/testbed/sklearn/covariance/tests/test_robust_covariance.py
/testbed/sklearn/cross_decomposition/__init__.py
/testbed/sklearn/cross_decomposition/_cca.py
/testbed/sklearn/cross_decomposition/_pls.py
/testbed/sklearn/cross_decomposition/cca_.py
/testbed/sklearn/cross_decomposition/pls_.py
/testbed/sklearn/cross_decomposition/tests/__init__.py
/testbed/sklearn/cross_decomposition/tests/test_pls.py
/testbed/sklearn/datasets/__init__.py
/testbed/sklearn/datasets/_base.py
/testbed/sklearn/datasets/_california_housing.py
/testbed/sklearn/datasets/_covtype.py
/testbed/sklearn/datasets/_kddcup99.py
/testbed/sklearn/datasets/_lfw.py
/testbed/sklearn/datasets/_olivetti_faces.py
/testbed/sklearn/datasets/_openml.py
/testbed/sklearn/datasets/_rcv1.py
/testbed/sklearn/datasets/_samples_generator.py
/testbed/sklearn/datasets/_species_distributions.py
/testbed/sklearn/datasets/_svmlight_format.py
/testbed/sklearn/datasets/_twenty_newsgroups.py
/testbed/sklearn/datasets/base.py
/testbed/sklearn/datasets/california_housing.py
/testbed/sklearn/datasets/covtype.py
/testbed/sklearn/datasets/kddcup99.py
/testbed/sklearn/datasets/lfw.py
/testbed/sklearn/datasets/olivetti_faces.py
/testbed/sklearn/datasets/openml.py
/testbed/sklearn/datasets/rcv1.py
/testbed/sklearn/datasets/samples_generator.py
/testbed/sklearn/datasets/setup.py
/testbed/sklearn/datasets/species_distributions.py
/testbed/sklearn/datasets/svmlight_format.py
/testbed/sklearn/datasets/tests/__init__.py
/testbed/sklearn/datasets/tests/test_20news.py
/testbed/sklearn/datasets/tests/test_base.py
/testbed/sklearn/datasets/tests/test_california_housing.py
/testbed/sklearn/datasets/tests/test_common.py
/testbed/sklearn/datasets/tests/test_covtype.py
/testbed/sklearn/datasets/tests/test_kddcup99.py
/testbed/sklearn/datasets/tests/test_lfw.py
/testbed/sklearn/datasets/tests/test_olivetti_faces.py
/testbed/sklearn/datasets/tests/test_openml.py
/testbed/sklearn/datasets/tests/test_rcv1.py
/testbed/sklearn/datasets/tests/test_samples_generator.py
/testbed/sklearn/datasets/tests/test_svmlight_format.py
/testbed/sklearn/datasets/twenty_newsgroups.py
/testbed/sklearn/decomposition/__init__.py
/testbed/sklearn/decomposition/_base.py
/testbed/sklearn/decomposition/_dict_learning.py
/testbed/sklearn/decomposition/_factor_analysis.py
/testbed/sklearn/decomposition/_fastica.py
/testbed/sklearn/decomposition/_incremental_pca.py
/testbed/sklearn/decomposition/_kernel_pca.py
/testbed/sklearn/decomposition/_nmf.py
/testbed/sklearn/decomposition/_online_lda.py
/testbed/sklearn/decomposition/_pca.py
/testbed/sklearn/decomposition/_sparse_pca.py
/testbed/sklearn/decomposition/_truncated_svd.py
/testbed/sklearn/decomposition/base.py
/testbed/sklearn/decomposition/cdnmf_fast.py
/testbed/sklearn/decomposition/dict_learning.py
/testbed/sklearn/decomposition/factor_analysis.py
/testbed/sklearn/decomposition/fastica_.py
/testbed/sklearn/decomposition/incremental_pca.py
/testbed/sklearn/decomposition/kernel_pca.py
/testbed/sklearn/decomposition/nmf.py
/testbed/sklearn/decomposition/online_lda.py
/testbed/sklearn/decomposition/online_lda_fast.py
/testbed/sklearn/decomposition/pca.py
/testbed/sklearn/decomposition/setup.py
/testbed/sklearn/decomposition/sparse_pca.py
/testbed/sklearn/decomposition/tests/__init__.py
/testbed/sklearn/decomposition/tests/test_dict_learning.py
/testbed/sklearn/decomposition/tests/test_factor_analysis.py
/testbed/sklearn/decomposition/tests/test_fastica.py
/testbed/sklearn/decomposition/tests/test_incremental_pca.py
/testbed/sklearn/decomposition/tests/test_kernel_pca.py
/testbed/sklearn/decomposition/tests/test_nmf.py
/testbed/sklearn/decomposition/tests/test_online_lda.py
/testbed/sklearn/decomposition/tests/test_pca.py
/testbed/sklearn/decomposition/tests/test_sparse_pca.py
/testbed/sklearn/decomposition/tests/test_truncated_svd.py
/testbed/sklearn/decomposition/truncated_svd.py
/testbed/sklearn/discriminant_analysis.py
/testbed/sklearn/dummy.py
/testbed/sklearn/ensemble/__init__.py
/testbed/sklearn/ensemble/_bagging.py
/testbed/sklearn/ensemble/_base.py
/testbed/sklearn/ensemble/_forest.py
/testbed/sklearn/ensemble/_gb.py
/testbed/sklearn/ensemble/_gb_losses.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/__init__.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/binning.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/gradient_boosting.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/grower.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/loss.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/predictor.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/__init__.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_binning.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_compare_lightgbm.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_gradient_boosting.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_grower.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_histogram.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_loss.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_predictor.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_splitting.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/test_warm_start.py
/testbed/sklearn/ensemble/_iforest.py
/testbed/sklearn/ensemble/_stacking.py
/testbed/sklearn/ensemble/_voting.py
/testbed/sklearn/ensemble/_weight_boosting.py
/testbed/sklearn/ensemble/bagging.py
/testbed/sklearn/ensemble/base.py
/testbed/sklearn/ensemble/forest.py
/testbed/sklearn/ensemble/gradient_boosting.py
/testbed/sklearn/ensemble/iforest.py
/testbed/sklearn/ensemble/partial_dependence.py
/testbed/sklearn/ensemble/setup.py
/testbed/sklearn/ensemble/tests/__init__.py
/testbed/sklearn/ensemble/tests/test_bagging.py
/testbed/sklearn/ensemble/tests/test_base.py
/testbed/sklearn/ensemble/tests/test_forest.py
/testbed/sklearn/ensemble/tests/test_gradient_boosting.py
/testbed/sklearn/ensemble/tests/test_gradient_boosting_loss_functions.py
/testbed/sklearn/ensemble/tests/test_iforest.py
/testbed/sklearn/ensemble/tests/test_partial_dependence.py
/testbed/sklearn/ensemble/tests/test_stacking.py
/testbed/sklearn/ensemble/tests/test_voting.py
/testbed/sklearn/ensemble/tests/test_weight_boosting.py
/testbed/sklearn/ensemble/voting.py
/testbed/sklearn/ensemble/weight_boosting.py
/testbed/sklearn/exceptions.py
/testbed/sklearn/experimental/__init__.py
/testbed/sklearn/experimental/enable_hist_gradient_boosting.py
/testbed/sklearn/experimental/enable_iterative_imputer.py
/testbed/sklearn/experimental/tests/__init__.py
/testbed/sklearn/experimental/tests/test_enable_hist_gradient_boosting.py
/testbed/sklearn/experimental/tests/test_enable_iterative_imputer.py
/testbed/sklearn/externals/__init__.py
/testbed/sklearn/externals/_arff.py
/testbed/sklearn/externals/_lobpcg.py
/testbed/sklearn/externals/_pilutil.py
/testbed/sklearn/externals/_scipy_linalg.py
/testbed/sklearn/externals/conftest.py
/testbed/sklearn/externals/joblib/__init__.py
/testbed/sklearn/externals/joblib/numpy_pickle.py
/testbed/sklearn/externals/setup.py
/testbed/sklearn/externals/six.py
/testbed/sklearn/feature_extraction/__init__.py
/testbed/sklearn/feature_extraction/_dict_vectorizer.py
/testbed/sklearn/feature_extraction/_hashing.py
/testbed/sklearn/feature_extraction/_stop_words.py
/testbed/sklearn/feature_extraction/dict_vectorizer.py
/testbed/sklearn/feature_extraction/hashing.py
/testbed/sklearn/feature_extraction/image.py
/testbed/sklearn/feature_extraction/setup.py
/testbed/sklearn/feature_extraction/stop_words.py
/testbed/sklearn/feature_extraction/tests/__init__.py
/testbed/sklearn/feature_extraction/tests/test_dict_vectorizer.py
/testbed/sklearn/feature_extraction/tests/test_feature_hasher.py
/testbed/sklearn/feature_extraction/tests/test_image.py
/testbed/sklearn/feature_extraction/tests/test_text.py
/testbed/sklearn/feature_extraction/text.py
/testbed/sklearn/feature_selection/__init__.py
/testbed/sklearn/feature_selection/_base.py
/testbed/sklearn/feature_selection/_from_model.py
/testbed/sklearn/feature_selection/_mutual_info.py
/testbed/sklearn/feature_selection/_rfe.py
/testbed/sklearn/feature_selection/_univariate_selection.py
/testbed/sklearn/feature_selection/_variance_threshold.py
/testbed/sklearn/feature_selection/base.py
/testbed/sklearn/feature_selection/from_model.py
/testbed/sklearn/feature_selection/mutual_info.py
/testbed/sklearn/feature_selection/rfe.py
/testbed/sklearn/feature_selection/tests/__init__.py
/testbed/sklearn/feature_selection/tests/test_base.py
/testbed/sklearn/feature_selection/tests/test_chi2.py
/testbed/sklearn/feature_selection/tests/test_feature_select.py
/testbed/sklearn/feature_selection/tests/test_from_model.py
/testbed/sklearn/feature_selection/tests/test_mutual_info.py
/testbed/sklearn/feature_selection/tests/test_rfe.py
/testbed/sklearn/feature_selection/tests/test_variance_threshold.py
/testbed/sklearn/feature_selection/univariate_selection.py
/testbed/sklearn/feature_selection/variance_threshold.py
/testbed/sklearn/gaussian_process/__init__.py
/testbed/sklearn/gaussian_process/_gpc.py
/testbed/sklearn/gaussian_process/_gpr.py
/testbed/sklearn/gaussian_process/gpc.py
/testbed/sklearn/gaussian_process/gpr.py
/testbed/sklearn/gaussian_process/kernels.py
/testbed/sklearn/gaussian_process/tests/__init__.py
/testbed/sklearn/gaussian_process/tests/test_gpc.py
/testbed/sklearn/gaussian_process/tests/test_gpr.py
/testbed/sklearn/gaussian_process/tests/test_kernels.py
/testbed/sklearn/impute/__init__.py
/testbed/sklearn/impute/_base.py
/testbed/sklearn/impute/_iterative.py
/testbed/sklearn/impute/_knn.py
/testbed/sklearn/impute/tests/__init__.py
/testbed/sklearn/impute/tests/test_base.py
/testbed/sklearn/impute/tests/test_common.py
/testbed/sklearn/impute/tests/test_impute.py
/testbed/sklearn/impute/tests/test_knn.py
/testbed/sklearn/inspection/__init__.py
/testbed/sklearn/inspection/_partial_dependence.py
/testbed/sklearn/inspection/_permutation_importance.py
/testbed/sklearn/inspection/partial_dependence.py
/testbed/sklearn/inspection/tests/__init__.py
/testbed/sklearn/inspection/tests/test_partial_dependence.py
/testbed/sklearn/inspection/tests/test_permutation_importance.py
/testbed/sklearn/inspection/tests/test_plot_partial_dependence.py
/testbed/sklearn/isotonic.py
/testbed/sklearn/kernel_approximation.py
/testbed/sklearn/kernel_ridge.py
/testbed/sklearn/linear_model/__init__.py
/testbed/sklearn/linear_model/_base.py
/testbed/sklearn/linear_model/_bayes.py
/testbed/sklearn/linear_model/_coordinate_descent.py
/testbed/sklearn/linear_model/_huber.py
/testbed/sklearn/linear_model/_least_angle.py
/testbed/sklearn/linear_model/_logistic.py
/testbed/sklearn/linear_model/_omp.py
/testbed/sklearn/linear_model/_passive_aggressive.py
/testbed/sklearn/linear_model/_perceptron.py
/testbed/sklearn/linear_model/_ransac.py
/testbed/sklearn/linear_model/_ridge.py
/testbed/sklearn/linear_model/_sag.py
/testbed/sklearn/linear_model/_stochastic_gradient.py
/testbed/sklearn/linear_model/_theil_sen.py
/testbed/sklearn/linear_model/base.py
/testbed/sklearn/linear_model/bayes.py
/testbed/sklearn/linear_model/cd_fast.py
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
/testbed/sklearn/linear_model/sag_fast.py
/testbed/sklearn/linear_model/setup.py
/testbed/sklearn/linear_model/sgd_fast.py
/testbed/sklearn/linear_model/stochastic_gradient.py
/testbed/sklearn/linear_model/tests/__init__.py
/testbed/sklearn/linear_model/tests/test_base.py
/testbed/sklearn/linear_model/tests/test_bayes.py
/testbed/sklearn/linear_model/tests/test_coordinate_descent.py
/testbed/sklearn/linear_model/tests/test_huber.py
/testbed/sklearn/linear_model/tests/test_least_angle.py
/testbed/sklearn/linear_model/tests/test_logistic.py
/testbed/sklearn/linear_model/tests/test_omp.py
/testbed/sklearn/linear_model/tests/test_passive_aggressive.py
/testbed/sklearn/linear_model/tests/test_perceptron.py
/testbed/sklearn/linear_model/tests/test_ransac.py
/testbed/sklearn/linear_model/tests/test_ridge.py
/testbed/sklearn/linear_model/tests/test_sag.py
/testbed/sklearn/linear_model/tests/test_sgd.py
/testbed/sklearn/linear_model/tests/test_sparse_coordinate_descent.py
/testbed/sklearn/linear_model/tests/test_theil_sen.py
/testbed/sklearn/linear_model/theil_sen.py
/testbed/sklearn/manifold/__init__.py
/testbed/sklearn/manifold/_isomap.py
/testbed/sklearn/manifold/_locally_linear.py
/testbed/sklearn/manifold/_mds.py
/testbed/sklearn/manifold/_spectral_embedding.py
/testbed/sklearn/manifold/_t_sne.py
/testbed/sklearn/manifold/isomap.py
/testbed/sklearn/manifold/locally_linear.py
/testbed/sklearn/manifold/mds.py
/testbed/sklearn/manifold/setup.py
/testbed/sklearn/manifold/spectral_embedding_.py
/testbed/sklearn/manifold/t_sne.py
/testbed/sklearn/manifold/tests/__init__.py
/testbed/sklearn/manifold/tests/test_isomap.py
/testbed/sklearn/manifold/tests/test_locally_linear.py
/testbed/sklearn/manifold/tests/test_mds.py
/testbed/sklearn/manifold/tests/test_spectral_embedding.py
/testbed/sklearn/manifold/tests/test_t_sne.py
/testbed/sklearn/metrics/__init__.py
/testbed/sklearn/metrics/_base.py
/testbed/sklearn/metrics/_classification.py
/testbed/sklearn/metrics/_plot/__init__.py
/testbed/sklearn/metrics/_plot/roc_curve.py
/testbed/sklearn/metrics/_plot/tests/__init__.py
/testbed/sklearn/metrics/_plot/tests/test_plot_roc_curve.py
/testbed/sklearn/metrics/_ranking.py
/testbed/sklearn/metrics/_regression.py
/testbed/sklearn/metrics/_scorer.py
/testbed/sklearn/metrics/base.py
/testbed/sklearn/metrics/classification.py
/testbed/sklearn/metrics/cluster/__init__.py
/testbed/sklearn/metrics/cluster/_bicluster.py
/testbed/sklearn/metrics/cluster/_supervised.py
/testbed/sklearn/metrics/cluster/_unsupervised.py
/testbed/sklearn/metrics/cluster/bicluster.py
/testbed/sklearn/metrics/cluster/expected_mutual_info_fast.py
/testbed/sklearn/metrics/cluster/setup.py
/testbed/sklearn/metrics/cluster/supervised.py
/testbed/sklearn/metrics/cluster/tests/__init__.py
/testbed/sklearn/metrics/cluster/tests/test_bicluster.py
/testbed/sklearn/metrics/cluster/tests/test_common.py
/testbed/sklearn/metrics/cluster/tests/test_supervised.py
/testbed/sklearn/metrics/cluster/tests/test_unsupervised.py
/testbed/sklearn/metrics/cluster/unsupervised.py
/testbed/sklearn/metrics/pairwise.py
/testbed/sklearn/metrics/pairwise_fast.py
/testbed/sklearn/metrics/ranking.py
/testbed/sklearn/metrics/regression.py
/testbed/sklearn/metrics/scorer.py
/testbed/sklearn/metrics/setup.py
/testbed/sklearn/metrics/tests/__init__.py
/testbed/sklearn/metrics/tests/test_classification.py
/testbed/sklearn/metrics/tests/test_common.py
/testbed/sklearn/metrics/tests/test_pairwise.py
/testbed/sklearn/metrics/tests/test_ranking.py
/testbed/sklearn/metrics/tests/test_regression.py
/testbed/sklearn/metrics/tests/test_score_objects.py
/testbed/sklearn/mixture/__init__.py
/testbed/sklearn/mixture/_base.py
/testbed/sklearn/mixture/_bayesian_mixture.py
/testbed/sklearn/mixture/_gaussian_mixture.py
/testbed/sklearn/mixture/base.py
/testbed/sklearn/mixture/bayesian_mixture.py
/testbed/sklearn/mixture/gaussian_mixture.py
/testbed/sklearn/mixture/tests/__init__.py
/testbed/sklearn/mixture/tests/test_bayesian_mixture.py
/testbed/sklearn/mixture/tests/test_gaussian_mixture.py
/testbed/sklearn/mixture/tests/test_mixture.py
/testbed/sklearn/model_selection/__init__.py
/testbed/sklearn/model_selection/_search.py
/testbed/sklearn/model_selection/_split.py
/testbed/sklearn/model_selection/_validation.py
/testbed/sklearn/model_selection/tests/__init__.py
/testbed/sklearn/model_selection/tests/common.py
/testbed/sklearn/model_selection/tests/test_search.py
/testbed/sklearn/model_selection/tests/test_split.py
/testbed/sklearn/model_selection/tests/test_validation.py
/testbed/sklearn/multiclass.py
/testbed/sklearn/multioutput.py
/testbed/sklearn/naive_bayes.py
/testbed/sklearn/neighbors/__init__.py
/testbed/sklearn/neighbors/_base.py
/testbed/sklearn/neighbors/_classification.py
/testbed/sklearn/neighbors/_graph.py
/testbed/sklearn/neighbors/_kde.py
/testbed/sklearn/neighbors/_lof.py
/testbed/sklearn/neighbors/_nca.py
/testbed/sklearn/neighbors/_nearest_centroid.py
/testbed/sklearn/neighbors/_regression.py
/testbed/sklearn/neighbors/_unsupervised.py
/testbed/sklearn/neighbors/ball_tree.py
/testbed/sklearn/neighbors/base.py
/testbed/sklearn/neighbors/classification.py
/testbed/sklearn/neighbors/dist_metrics.py
/testbed/sklearn/neighbors/graph.py
/testbed/sklearn/neighbors/kd_tree.py
/testbed/sklearn/neighbors/kde.py
/testbed/sklearn/neighbors/lof.py
/testbed/sklearn/neighbors/nca.py
/testbed/sklearn/neighbors/nearest_centroid.py
/testbed/sklearn/neighbors/quad_tree.py
/testbed/sklearn/neighbors/regression.py
/testbed/sklearn/neighbors/setup.py
/testbed/sklearn/neighbors/tests/__init__.py
/testbed/sklearn/neighbors/tests/test_ball_tree.py
/testbed/sklearn/neighbors/tests/test_dist_metrics.py
/testbed/sklearn/neighbors/tests/test_graph.py
/testbed/sklearn/neighbors/tests/test_kd_tree.py
/testbed/sklearn/neighbors/tests/test_kde.py
/testbed/sklearn/neighbors/tests/test_lof.py
/testbed/sklearn/neighbors/tests/test_nca.py
/testbed/sklearn/neighbors/tests/test_nearest_centroid.py
/testbed/sklearn/neighbors/tests/test_neighbors.py
/testbed/sklearn/neighbors/tests/test_neighbors_pipeline.py
/testbed/sklearn/neighbors/tests/test_neighbors_tree.py
/testbed/sklearn/neighbors/tests/test_quad_tree.py
/testbed/sklearn/neighbors/typedefs.py
/testbed/sklearn/neighbors/unsupervised.py
/testbed/sklearn/neural_network/__init__.py
/testbed/sklearn/neural_network/_base.py
/testbed/sklearn/neural_network/_multilayer_perceptron.py
/testbed/sklearn/neural_network/_rbm.py
/testbed/sklearn/neural_network/_stochastic_optimizers.py
/testbed/sklearn/neural_network/multilayer_perceptron.py
/testbed/sklearn/neural_network/rbm.py
/testbed/sklearn/neural_network/tests/__init__.py
/testbed/sklearn/neural_network/tests/test_mlp.py
/testbed/sklearn/neural_network/tests/test_rbm.py
/testbed/sklearn/neural_network/tests/test_stochastic_optimizers.py
/testbed/sklearn/pipeline.py
/testbed/sklearn/preprocessing/__init__.py
/testbed/sklearn/preprocessing/_data.py
/testbed/sklearn/preprocessing/_discretization.py
/testbed/sklearn/preprocessing/_encoders.py
/testbed/sklearn/preprocessing/_function_transformer.py
/testbed/sklearn/preprocessing/_label.py
/testbed/sklearn/preprocessing/data.py
/testbed/sklearn/preprocessing/label.py
/testbed/sklearn/preprocessing/setup.py
/testbed/sklearn/preprocessing/tests/__init__.py
/testbed/sklearn/preprocessing/tests/test_common.py
/testbed/sklearn/preprocessing/tests/test_data.py
/testbed/sklearn/preprocessing/tests/test_discretization.py
/testbed/sklearn/preprocessing/tests/test_encoders.py
/testbed/sklearn/preprocessing/tests/test_function_transformer.py
/testbed/sklearn/preprocessing/tests/test_label.py
/testbed/sklearn/random_projection.py
/testbed/sklearn/semi_supervised/__init__.py
/testbed/sklearn/semi_supervised/_label_propagation.py
/testbed/sklearn/semi_supervised/label_propagation.py
/testbed/sklearn/semi_supervised/tests/__init__.py
/testbed/sklearn/semi_supervised/tests/test_label_propagation.py
/testbed/sklearn/setup.py
/testbed/sklearn/svm/__init__.py
/testbed/sklearn/svm/_base.py
/testbed/sklearn/svm/_bounds.py
/testbed/sklearn/svm/_classes.py
/testbed/sklearn/svm/base.py
/testbed/sklearn/svm/bounds.py
/testbed/sklearn/svm/classes.py
/testbed/sklearn/svm/liblinear.py
/testbed/sklearn/svm/libsvm.py
/testbed/sklearn/svm/libsvm_sparse.py
/testbed/sklearn/svm/setup.py
/testbed/sklearn/svm/tests/__init__.py
/testbed/sklearn/svm/tests/test_bounds.py
/testbed/sklearn/svm/tests/test_sparse.py
/testbed/sklearn/svm/tests/test_svm.py
/testbed/sklearn/tests/__init__.py
/testbed/sklearn/tests/test_base.py
/testbed/sklearn/tests/test_calibration.py
/testbed/sklearn/tests/test_check_build.py
/testbed/sklearn/tests/test_common.py
/testbed/sklearn/tests/test_config.py
/testbed/sklearn/tests/test_discriminant_analysis.py
/testbed/sklearn/tests/test_docstring_parameters.py
/testbed/sklearn/tests/test_dummy.py
/testbed/sklearn/tests/test_import_deprecations.py
/testbed/sklearn/tests/test_init.py
/testbed/sklearn/tests/test_isotonic.py
/testbed/sklearn/tests/test_kernel_approximation.py
/testbed/sklearn/tests/test_kernel_ridge.py
/testbed/sklearn/tests/test_metaestimators.py
/testbed/sklearn/tests/test_multiclass.py
/testbed/sklearn/tests/test_multioutput.py
/testbed/sklearn/tests/test_naive_bayes.py
/testbed/sklearn/tests/test_pipeline.py
/testbed/sklearn/tests/test_random_projection.py
/testbed/sklearn/tests/test_site_joblib.py
/testbed/sklearn/tree/__init__.py
/testbed/sklearn/tree/_classes.py
/testbed/sklearn/tree/_export.py
/testbed/sklearn/tree/_reingold_tilford.py
/testbed/sklearn/tree/export.py
/testbed/sklearn/tree/setup.py
/testbed/sklearn/tree/tests/__init__.py
/testbed/sklearn/tree/tests/test_export.py
/testbed/sklearn/tree/tests/test_reingold_tilford.py
/testbed/sklearn/tree/tests/test_tree.py
/testbed/sklearn/tree/tree.py
/testbed/sklearn/utils/__init__.py
/testbed/sklearn/utils/_joblib.py
/testbed/sklearn/utils/_mask.py
/testbed/sklearn/utils/_mocking.py
/testbed/sklearn/utils/_pprint.py
/testbed/sklearn/utils/_show_versions.py
/testbed/sklearn/utils/_testing.py
/testbed/sklearn/utils/class_weight.py
/testbed/sklearn/utils/deprecation.py
/testbed/sklearn/utils/estimator_checks.py
/testbed/sklearn/utils/extmath.py
/testbed/sklearn/utils/fast_dict.py
/testbed/sklearn/utils/fixes.py
/testbed/sklearn/utils/graph.py
/testbed/sklearn/utils/linear_assignment_.py
/testbed/sklearn/utils/metaestimators.py
/testbed/sklearn/utils/mocking.py
/testbed/sklearn/utils/multiclass.py
/testbed/sklearn/utils/optimize.py
/testbed/sklearn/utils/random.py
/testbed/sklearn/utils/seq_dataset.py
/testbed/sklearn/utils/setup.py
/testbed/sklearn/utils/sparsefuncs.py
/testbed/sklearn/utils/stats.py
/testbed/sklearn/utils/testing.py
/testbed/sklearn/utils/tests/__init__.py
/testbed/sklearn/utils/tests/test_class_weight.py
/testbed/sklearn/utils/tests/test_cython_blas.py
/testbed/sklearn/utils/tests/test_deprecated_utils.py
/testbed/sklearn/utils/tests/test_deprecation.py
/testbed/sklearn/utils/tests/test_estimator_checks.py
/testbed/sklearn/utils/tests/test_extmath.py
/testbed/sklearn/utils/tests/test_fast_dict.py
/testbed/sklearn/utils/tests/test_fixes.py
/testbed/sklearn/utils/tests/test_linear_assignment.py
/testbed/sklearn/utils/tests/test_metaestimators.py
/testbed/sklearn/utils/tests/test_multiclass.py
/testbed/sklearn/utils/tests/test_murmurhash.py
/testbed/sklearn/utils/tests/test_optimize.py
/testbed/sklearn/utils/tests/test_pprint.py
/testbed/sklearn/utils/tests/test_random.py
/testbed/sklearn/utils/tests/test_seq_dataset.py
/testbed/sklearn/utils/tests/test_shortest_path.py
/testbed/sklearn/utils/tests/test_show_versions.py
/testbed/sklearn/utils/tests/test_sparsefuncs.py
/testbed/sklearn/utils/tests/test_testing.py
/testbed/sklearn/utils/tests/test_utils.py
/testbed/sklearn/utils/tests/test_validation.py
/testbed/sklearn/utils/validation.py
/testbed/sklearn/utils/weight_vector.py
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the affinity propagation implementation. Based on the PR description, we need to focus on the affinity propagation clustering algorithm in the sklearn.cluster module.
```

### ACTION
```
str_replace_editor view /testbed/sklearn/cluster/_affinity_propagation.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/cluster/_affinity_propagation.py:
     1	"""Affinity Propagation clustering algorithm."""
     2	
     3	# Author: Alexandre Gramfort alexandre.gramfort@inria.fr
     4	#        Gael Varoquaux gael.varoquaux@normalesup.org
     5	
     6	# License: BSD 3 clause
     7	
     8	import numpy as np
     9	import warnings
    10	
    11	from ..exceptions import ConvergenceWarning
    12	from ..base import BaseEstimator, ClusterMixin
    13	from ..utils import as_float_array, check_array
    14	from ..utils.validation import check_is_fitted
    15	from ..metrics import euclidean_distances
    16	from ..metrics import pairwise_distances_argmin
    17	
    18	
    19	def _equal_similarities_and_preferences(S, preference):
    20	    def all_equal_preferences():
    21	        return np.all(preference == preference.flat[0])
    22	
    23	    def all_equal_similarities():
    24	        # Create mask to ignore diagonal of S
    25	        mask = np.ones(S.shape, dtype=bool)
    26	        np.fill_diagonal(mask, 0)
    27	
    28	        return np.all(S[mask].flat == S[mask].flat[0])
    29	
    30	    return all_equal_preferences() and all_equal_similarities()
    31	
    32	
    33	def affinity_propagation(S, preference=None, convergence_iter=15, max_iter=200,
    34	                         damping=0.5, copy=True, verbose=False,
    35	                         return_n_iter=False):
    36	    """Perform Affinity Propagation Clustering of data
    37	
    38	    Read more in the :ref:`User Guide <affinity_propagation>`.
    39	
    40	    Parameters
    41	    ----------
    42	
    43	    S : array-like, shape (n_samples, n_samples)
    44	        Matrix of similarities between points
    45	
    46	    preference : array-like, shape (n_samples,) or float, optional
    47	        Preferences for each point - points with larger values of
    48	        preferences are more likely to be chosen as exemplars. The number of
    49	        exemplars, i.e. of clusters, is influenced by the input preferences
    50	        value. If the preferences are not passed as arguments, they will be
    51	        set to the median of the input similarities (resulting in a moderate
    52	        number of clusters). For a smaller amount of clusters, this can be set
    53	        to the minimum value of the similarities.
    54	
    55	    convergence_iter : int, optional, default: 15
    56	        Number of iterations with no change in the number
    57	        of estimated clusters that stops the convergence.
    58	
    59	    max_iter : int, optional, default: 200
    60	        Maximum number of iterations
    61	
    62	    damping : float, optional, default: 0.5
    63	        Damping factor between 0.5 and 1.
    64	
    65	    copy : boolean, optional, default: True
    66	        If copy is False, the affinity matrix is modified inplace by the
    67	        algorithm, for memory efficiency
    68	
    69	    verbose : boolean, optional, default: False
    70	        The verbosity level
    71	
    72	    return_n_iter : bool, default False
    73	        Whether or not to return the number of iterations.
    74	
    75	    Returns
    76	    -------
    77	
    78	    cluster_centers_indices : array, shape (n_clusters,)
    79	        index of clusters centers
    80	
    81	    labels : array, shape (n_samples,)
    82	        cluster labels for each point
    83	
    84	    n_iter : int
    85	        number of iterations run. Returned only if `return_n_iter` is
    86	        set to True.
    87	
    88	    Notes
    89	    -----
    90	    For an example, see :ref:`examples/cluster/plot_affinity_propagation.py
    91	    <sphx_glr_auto_examples_cluster_plot_affinity_propagation.py>`.
    92	
    93	    When the algorithm does not converge, it returns an empty array as
    94	    ``cluster_center_indices`` and ``-1`` as label for each training sample.
    95	
    96	    When all training samples have equal similarities and equal preferences,
    97	    the assignment of cluster centers and labels depends on the preference.
    98	    If the preference is smaller than the similarities, a single cluster center
    99	    and label ``0`` for every sample will be returned. Otherwise, every
   100	    training sample becomes its own cluster center and is assigned a unique
   101	    label.
   102	
   103	    References
   104	    ----------
   105	    Brendan J. Frey and Delbert Dueck, "Clustering by Passing Messages
   106	    Between Data Points", Science Feb. 2007
   107	    """
   108	    S = as_float_array(S, copy=copy)
   109	    n_samples = S.shape[0]
   110	
   111	    if S.shape[0] != S.shape[1]:
   112	        raise ValueError("S must be a square array (shape=%s)" % repr(S.shape))
   113	
   114	    if preference is None:
   115	        preference = np.median(S)
   116	    if damping < 0.5 or damping >= 1:
   117	        raise ValueError('damping must be >= 0.5 and < 1')
   118	
   119	    preference = np.array(preference)
   120	
   121	    if (n_samples == 1 or
   122	            _equal_similarities_and_preferences(S, preference)):
   123	        # It makes no sense to run the algorithm in this case, so return 1 or
   124	        # n_samples clusters, depending on preferences
   125	        warnings.warn("All samples have mutually equal similarities. "
   126	                      "Returning arbitrary cluster center(s).")
   127	        if preference.flat[0] >= S.flat[n_samples - 1]:
   128	            return ((np.arange(n_samples), np.arange(n_samples), 0)
   129	                    if return_n_iter
   130	                    else (np.arange(n_samples), np.arange(n_samples)))
   131	        else:
   132	            return ((np.array([0]), np.array([0] * n_samples), 0)
   133	                    if return_n_iter
   134	                    else (np.array([0]), np.array([0] * n_samples)))
   135	
   136	    random_state = np.random.RandomState(0)
   137	
   138	    # Place preference on the diagonal of S
   139	    S.flat[::(n_samples + 1)] = preference
   140	
   141	    A = np.zeros((n_samples, n_samples))
   142	    R = np.zeros((n_samples, n_samples))  # Initialize messages
   143	    # Intermediate results
   144	    tmp = np.zeros((n_samples, n_samples))
   145	
   146	    # Remove degeneracies
   147	    S += ((np.finfo(np.double).eps * S + np.finfo(np.double).tiny * 100) *
   148	          random_state.randn(n_samples, n_samples))
   149	
   150	    # Execute parallel affinity propagation updates
   151	    e = np.zeros((n_samples, convergence_iter))
   152	
   153	    ind = np.arange(n_samples)
   154	
   155	    for it in range(max_iter):
   156	        # tmp = A + S; compute responsibilities
   157	        np.add(A, S, tmp)
   158	        I = np.argmax(tmp, axis=1)
   159	        Y = tmp[ind, I]  # np.max(A + S, axis=1)
   160	        tmp[ind, I] = -np.inf
   161	        Y2 = np.max(tmp, axis=1)
   162	
   163	        # tmp = Rnew
   164	        np.subtract(S, Y[:, None], tmp)
   165	        tmp[ind, I] = S[ind, I] - Y2
   166	
   167	        # Damping
   168	        tmp *= 1 - damping
   169	        R *= damping
   170	        R += tmp
   171	
   172	        # tmp = Rp; compute availabilities
   173	        np.maximum(R, 0, tmp)
   174	        tmp.flat[::n_samples + 1] = R.flat[::n_samples + 1]
   175	
   176	        # tmp = -Anew
   177	        tmp -= np.sum(tmp, axis=0)
   178	        dA = np.diag(tmp).copy()
   179	        tmp.clip(0, np.inf, tmp)
   180	        tmp.flat[::n_samples + 1] = dA
   181	
   182	        # Damping
   183	        tmp *= 1 - damping
   184	        A *= damping
   185	        A -= tmp
   186	
   187	        # Check for convergence
   188	        E = (np.diag(A) + np.diag(R)) > 0
   189	        e[:, it % convergence_iter] = E
   190	        K = np.sum(E, axis=0)
   191	
   192	        if it >= convergence_iter:
   193	            se = np.sum(e, axis=1)
   194	            unconverged = (np.sum((se == convergence_iter) + (se == 0))
   195	                           != n_samples)
   196	            if (not unconverged and (K > 0)) or (it == max_iter):
   197	                if verbose:
   198	                    print("Converged after %d iterations." % it)
   199	                break
   200	    else:
   201	        if verbose:
   202	            print("Did not converge")
   203	
   204	    I = np.flatnonzero(E)
   205	    K = I.size  # Identify exemplars
   206	
   207	    if K > 0:
   208	        c = np.argmax(S[:, I], axis=1)
   209	        c[I] = np.arange(K)  # Identify clusters
   210	        # Refine the final set of exemplars and clusters and return results
   211	        for k in range(K):
   212	            ii = np.where(c == k)[0]
   213	            j = np.argmax(np.sum(S[ii[:, np.newaxis], ii], axis=0))
   214	            I[k] = ii[j]
   215	
   216	        c = np.argmax(S[:, I], axis=1)
   217	        c[I] = np.arange(K)
   218	        labels = I[c]
   219	        # Reduce labels to a sorted, gapless, list
   220	        cluster_centers_indices = np.unique(labels)
   221	        labels = np.searchsorted(cluster_centers_indices, labels)
   222	    else:
   223	        warnings.warn("Affinity propagation did not converge, this model "
   224	                      "will not have any cluster centers.", ConvergenceWarning)
   225	        labels = np.array([-1] * n_samples)
   226	        cluster_centers_indices = []
   227	
   228	    if return_n_iter:
   229	        return cluster_centers_indices, labels, it + 1
   230	    else:
   231	        return cluster_centers_indices, labels
   232	
   233	
   234	###############################################################################
   235	
   236	class AffinityPropagation(ClusterMixin, BaseEstimator):
   237	    """Perform Affinity Propagation Clustering of data.
   238	
   239	    Read more in the :ref:`User Guide <affinity_propagation>`.
   240	
   241	    Parameters
   242	    ----------
   243	    damping : float, optional, default: 0.5
   244	        Damping factor (between 0.5 and 1) is the extent to
   245	        which the current value is maintained relative to
   246	        incoming values (weighted 1 - damping). This in order
   247	        to avoid numerical oscillations when updating these
   248	        values (messages).
   249	
   250	    max_iter : int, optional, default: 200
   251	        Maximum number of iterations.
   252	
   253	    convergence_iter : int, optional, default: 15
   254	        Number of iterations with no change in the number
   255	        of estimated clusters that stops the convergence.
   256	
   257	    copy : boolean, optional, default: True
   258	        Make a copy of input data.
   259	
   260	    preference : array-like, shape (n_samples,) or float, optional
   261	        Preferences for each point - points with larger values of
   262	        preferences are more likely to be chosen as exemplars. The number
   263	        of exemplars, ie of clusters, is influenced by the input
   264	        preferences value. If the preferences are not passed as arguments,
   265	        they will be set to the median of the input similarities.
   266	
   267	    affinity : string, optional, default=``euclidean``
   268	        Which affinity to use. At the moment ``precomputed`` and
   269	        ``euclidean`` are supported. ``euclidean`` uses the
   270	        negative squared euclidean distance between points.
   271	
   272	    verbose : boolean, optional, default: False
   273	        Whether to be verbose.
   274	
   275	
   276	    Attributes
   277	    ----------
   278	    cluster_centers_indices_ : array, shape (n_clusters,)
   279	        Indices of cluster centers
   280	
   281	    cluster_centers_ : array, shape (n_clusters, n_features)
   282	        Cluster centers (if affinity != ``precomputed``).
   283	
   284	    labels_ : array, shape (n_samples,)
   285	        Labels of each point
   286	
   287	    affinity_matrix_ : array, shape (n_samples, n_samples)
   288	        Stores the affinity matrix used in ``fit``.
   289	
   290	    n_iter_ : int
   291	        Number of iterations taken to converge.
   292	
   293	    Examples
   294	    --------
   295	    >>> from sklearn.cluster import AffinityPropagation
   296	    >>> import numpy as np
   297	    >>> X = np.array([[1, 2], [1, 4], [1, 0],
   298	    ...               [4, 2], [4, 4], [4, 0]])
   299	    >>> clustering = AffinityPropagation().fit(X)
   300	    >>> clustering
   301	    AffinityPropagation()
   302	    >>> clustering.labels_
   303	    array([0, 0, 0, 1, 1, 1])
   304	    >>> clustering.predict([[0, 0], [4, 4]])
   305	    array([0, 1])
   306	    >>> clustering.cluster_centers_
   307	    array([[1, 2],
   308	           [4, 2]])
   309	
   310	    Notes
   311	    -----
   312	    For an example, see :ref:`examples/cluster/plot_affinity_propagation.py
   313	    <sphx_glr_auto_examples_cluster_plot_affinity_propagation.py>`.
   314	
   315	    The algorithmic complexity of affinity propagation is quadratic
   316	    in the number of points.
   317	
   318	    When ``fit`` does not converge, ``cluster_centers_`` becomes an empty
   319	    array and all training samples will be labelled as ``-1``. In addition,
   320	    ``predict`` will then label every sample as ``-1``.
   321	
   322	    When all training samples have equal similarities and equal preferences,
   323	    the assignment of cluster centers and labels depends on the preference.
   324	    If the preference is smaller than the similarities, ``fit`` will result in
   325	    a single cluster center and label ``0`` for every sample. Otherwise, every
   326	    training sample becomes its own cluster center and is assigned a unique
   327	    label.
   328	
   329	    References
   330	    ----------
   331	
   332	    Brendan J. Frey and Delbert Dueck, "Clustering by Passing Messages
   333	    Between Data Points", Science Feb. 2007
   334	    """
   335	
   336	    def __init__(self, damping=.5, max_iter=200, convergence_iter=15,
   337	                 copy=True, preference=None, affinity='euclidean',
   338	                 verbose=False):
   339	
   340	        self.damping = damping
   341	        self.max_iter = max_iter
   342	        self.convergence_iter = convergence_iter
   343	        self.copy = copy
   344	        self.verbose = verbose
   345	        self.preference = preference
   346	        self.affinity = affinity
   347	
   348	    @property
   349	    def _pairwise(self):
   350	        return self.affinity == "precomputed"
   351	
   352	    def fit(self, X, y=None):
   353	        """Fit the clustering from features, or affinity matrix.
   354	
   355	        Parameters
   356	        ----------
   357	        X : array-like or sparse matrix, shape (n_samples, n_features), or \
   358	            array-like, shape (n_samples, n_samples)
   359	            Training instances to cluster, or similarities / affinities between
   360	            instances if ``affinity='precomputed'``. If a sparse feature matrix
   361	            is provided, it will be converted into a sparse ``csr_matrix``.
   362	
   363	        y : Ignored
   364	            Not used, present here for API consistency by convention.
   365	
   366	        Returns
   367	        -------
   368	        self
   369	
   370	        """
   371	        if self.affinity == "precomputed":
   372	            accept_sparse = False
   373	        else:
   374	            accept_sparse = 'csr'
   375	        X = check_array(X, accept_sparse=accept_sparse)
   376	        if self.affinity == "precomputed":
   377	            self.affinity_matrix_ = X
   378	        elif self.affinity == "euclidean":
   379	            self.affinity_matrix_ = -euclidean_distances(X, squared=True)
   380	        else:
   381	            raise ValueError("Affinity must be 'precomputed' or "
   382	                             "'euclidean'. Got %s instead"
   383	                             % str(self.affinity))
   384	
   385	        self.cluster_centers_indices_, self.labels_, self.n_iter_ = \
   386	            affinity_propagation(
   387	                self.affinity_matrix_, self.preference, max_iter=self.max_iter,
   388	                convergence_iter=self.convergence_iter, damping=self.damping,
   389	                copy=self.copy, verbose=self.verbose, return_n_iter=True)
   390	
   391	        if self.affinity != "precomputed":
   392	            self.cluster_centers_ = X[self.cluster_centers_indices_].copy()
   393	
   394	        return self
   395	
   396	    def predict(self, X):
   397	        """Predict the closest cluster each sample in X belongs to.
   398	
   399	        Parameters
   400	        ----------
   401	        X : array-like or sparse matrix, shape (n_samples, n_features)
   402	            New data to predict. If a sparse matrix is provided, it will be
   403	            converted into a sparse ``csr_matrix``.
   404	
   405	        Returns
   406	        -------
   407	        labels : ndarray, shape (n_samples,)
   408	            Cluster labels.
   409	        """
   410	        check_is_fitted(self)
   411	        if not hasattr(self, "cluster_centers_"):
   412	            raise ValueError("Predict method is not supported when "
   413	                             "affinity='precomputed'.")
   414	
   415	        if self.cluster_centers_.shape[0] > 0:
   416	            return pairwise_distances_argmin(X, self.cluster_centers_)
   417	        else:
   418	            warnings.warn("This model does not have any cluster centers "
   419	                          "because affinity propagation did not converge. "
   420	                          "Labeling every sample as '-1'.", ConvergenceWarning)
   421	            return np.array([-1] * X.shape[0])
   422	
   423	    def fit_predict(self, X, y=None):
   424	        """Fit the clustering from features or affinity matrix, and return
   425	        cluster labels.
   426	
   427	        Parameters
   428	        ----------
   429	        X : array-like or sparse matrix, shape (n_samples, n_features), or \
   430	            array-like, shape (n_samples, n_samples)
   431	            Training instances to cluster, or similarities / affinities between
   432	            instances if ``affinity='precomputed'``. If a sparse feature matrix
   433	            is provided, it will be converted into a sparse ``csr_matrix``.
   434	
   435	        y : Ignored
   436	            Not used, present here for API consistency by convention.
   437	
   438	        Returns
   439	        -------
   440	        labels : ndarray, shape (n_samples,)
   441	            Cluster labels.
   442	        """
   443	        return super().fit_predict(X, y)
   444
```

---

## STEP 4

### RESPONSE
```
Let's also check the affinity propagation test file to understand how it's currently being tested:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/cluster/tests/test_affinity_propagation.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/cluster/tests/test_affinity_propagation.py:
     1	"""
     2	Testing for Clustering methods
     3	
     4	"""
     5	
     6	import numpy as np
     7	import pytest
     8	from scipy.sparse import csr_matrix
     9	
    10	from sklearn.exceptions import ConvergenceWarning
    11	from sklearn.utils._testing import (
    12	    assert_array_equal, assert_warns,
    13	    assert_warns_message, assert_no_warnings)
    14	
    15	from sklearn.cluster import AffinityPropagation
    16	from sklearn.cluster._affinity_propagation import (
    17	    _equal_similarities_and_preferences
    18	)
    19	from sklearn.cluster import affinity_propagation
    20	from sklearn.datasets import make_blobs
    21	from sklearn.metrics import euclidean_distances
    22	
    23	n_clusters = 3
    24	centers = np.array([[1, 1], [-1, -1], [1, -1]]) + 10
    25	X, _ = make_blobs(n_samples=60, n_features=2, centers=centers,
    26	                  cluster_std=0.4, shuffle=True, random_state=0)
    27	
    28	
    29	def test_affinity_propagation():
    30	    # Affinity Propagation algorithm
    31	    # Compute similarities
    32	    S = -euclidean_distances(X, squared=True)
    33	    preference = np.median(S) * 10
    34	    # Compute Affinity Propagation
    35	    cluster_centers_indices, labels = affinity_propagation(
    36	        S, preference=preference)
    37	
    38	    n_clusters_ = len(cluster_centers_indices)
    39	
    40	    assert n_clusters == n_clusters_
    41	
    42	    af = AffinityPropagation(preference=preference, affinity="precomputed")
    43	    labels_precomputed = af.fit(S).labels_
    44	
    45	    af = AffinityPropagation(preference=preference, verbose=True)
    46	    labels = af.fit(X).labels_
    47	
    48	    assert_array_equal(labels, labels_precomputed)
    49	
    50	    cluster_centers_indices = af.cluster_centers_indices_
    51	
    52	    n_clusters_ = len(cluster_centers_indices)
    53	    assert np.unique(labels).size == n_clusters_
    54	    assert n_clusters == n_clusters_
    55	
    56	    # Test also with no copy
    57	    _, labels_no_copy = affinity_propagation(S, preference=preference,
    58	                                             copy=False)
    59	    assert_array_equal(labels, labels_no_copy)
    60	
    61	    # Test input validation
    62	    with pytest.raises(ValueError):
    63	        affinity_propagation(S[:, :-1])
    64	    with pytest.raises(ValueError):
    65	        affinity_propagation(S, damping=0)
    66	    af = AffinityPropagation(affinity="unknown")
    67	    with pytest.raises(ValueError):
    68	        af.fit(X)
    69	    af_2 = AffinityPropagation(affinity='precomputed')
    70	    with pytest.raises(TypeError):
    71	        af_2.fit(csr_matrix((3, 3)))
    72	
    73	def test_affinity_propagation_predict():
    74	    # Test AffinityPropagation.predict
    75	    af = AffinityPropagation(affinity="euclidean")
    76	    labels = af.fit_predict(X)
    77	    labels2 = af.predict(X)
    78	    assert_array_equal(labels, labels2)
    79	
    80	
    81	def test_affinity_propagation_predict_error():
    82	    # Test exception in AffinityPropagation.predict
    83	    # Not fitted.
    84	    af = AffinityPropagation(affinity="euclidean")
    85	    with pytest.raises(ValueError):
    86	        af.predict(X)
    87	
    88	    # Predict not supported when affinity="precomputed".
    89	    S = np.dot(X, X.T)
    90	    af = AffinityPropagation(affinity="precomputed")
    91	    af.fit(S)
    92	    with pytest.raises(ValueError):
    93	        af.predict(X)
    94	
    95	
    96	def test_affinity_propagation_fit_non_convergence():
    97	    # In case of non-convergence of affinity_propagation(), the cluster
    98	    # centers should be an empty array and training samples should be labelled
    99	    # as noise (-1)
   100	    X = np.array([[0, 0], [1, 1], [-2, -2]])
   101	
   102	    # Force non-convergence by allowing only a single iteration
   103	    af = AffinityPropagation(preference=-10, max_iter=1)
   104	
   105	    assert_warns(ConvergenceWarning, af.fit, X)
   106	    assert_array_equal(np.empty((0, 2)), af.cluster_centers_)
   107	    assert_array_equal(np.array([-1, -1, -1]), af.labels_)
   108	
   109	
   110	def test_affinity_propagation_equal_mutual_similarities():
   111	    X = np.array([[-1, 1], [1, -1]])
   112	    S = -euclidean_distances(X, squared=True)
   113	
   114	    # setting preference > similarity
   115	    cluster_center_indices, labels = assert_warns_message(
   116	        UserWarning, "mutually equal", affinity_propagation, S, preference=0)
   117	
   118	    # expect every sample to become an exemplar
   119	    assert_array_equal([0, 1], cluster_center_indices)
   120	    assert_array_equal([0, 1], labels)
   121	
   122	    # setting preference < similarity
   123	    cluster_center_indices, labels = assert_warns_message(
   124	        UserWarning, "mutually equal", affinity_propagation, S, preference=-10)
   125	
   126	    # expect one cluster, with arbitrary (first) sample as exemplar
   127	    assert_array_equal([0], cluster_center_indices)
   128	    assert_array_equal([0, 0], labels)
   129	
   130	    # setting different preferences
   131	    cluster_center_indices, labels = assert_no_warnings(
   132	        affinity_propagation, S, preference=[-20, -10])
   133	
   134	    # expect one cluster, with highest-preference sample as exemplar
   135	    assert_array_equal([1], cluster_center_indices)
   136	    assert_array_equal([0, 0], labels)
   137	
   138	
   139	def test_affinity_propagation_predict_non_convergence():
   140	    # In case of non-convergence of affinity_propagation(), the cluster
   141	    # centers should be an empty array
   142	    X = np.array([[0, 0], [1, 1], [-2, -2]])
   143	
   144	    # Force non-convergence by allowing only a single iteration
   145	    af = assert_warns(ConvergenceWarning,
   146	                      AffinityPropagation(preference=-10, max_iter=1).fit, X)
   147	
   148	    # At prediction time, consider new samples as noise since there are no
   149	    # clusters
   150	    to_predict = np.array([[2, 2], [3, 3], [4, 4]])
   151	    y = assert_warns(ConvergenceWarning, af.predict, to_predict)
   152	    assert_array_equal(np.array([-1, -1, -1]), y)
   153	
   154	
   155	def test_equal_similarities_and_preferences():
   156	    # Unequal distances
   157	    X = np.array([[0, 0], [1, 1], [-2, -2]])
   158	    S = -euclidean_distances(X, squared=True)
   159	
   160	    assert not _equal_similarities_and_preferences(S, np.array(0))
   161	    assert not _equal_similarities_and_preferences(S, np.array([0, 0]))
   162	    assert not _equal_similarities_and_preferences(S, np.array([0, 1]))
   163	
   164	    # Equal distances
   165	    X = np.array([[0, 0], [1, 1]])
   166	    S = -euclidean_distances(X, squared=True)
   167	
   168	    # Different preferences
   169	    assert not _equal_similarities_and_preferences(S, np.array([0, 1]))
   170	
   171	    # Same preferences
   172	    assert _equal_similarities_and_preferences(S, np.array([0, 0]))
   173	    assert _equal_similarities_and_preferences(S, np.array(0))
   174	
   175	
   176	@pytest.mark.parametrize('centers', [csr_matrix(np.zeros((1, 10))),
   177	                                     np.zeros((1, 10))])
   178	def test_affinity_propagation_convergence_warning_dense_sparse(centers):
   179	    """Non-regression, see #13334"""
   180	    rng = np.random.RandomState(42)
   181	    X = rng.rand(40, 10)
   182	    y = (4 * rng.rand(40)).astype(np.int)
   183	    ap = AffinityPropagation()
   184	    ap.fit(X, y)
   185	    ap.cluster_centers_ = centers
   186	    with pytest.warns(None) as record:
   187	        assert_array_equal(ap.predict(X),
   188	                           np.zeros(X.shape[0], dtype=int))
   189	    assert len(record) == 0
   190
```

---

## STEP 5

### RESPONSE
```
Let's also check the affinity propagation implementation in the old file structure to make sure we're looking at the right files:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/cluster/affinity_propagation_.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/cluster/affinity_propagation_.py:
     1	
     2	# THIS FILE WAS AUTOMATICALLY GENERATED BY deprecated_modules.py
     3	
     4	from ._affinity_propagation import *  # noqa
     5	from ..utils.deprecation import _raise_dep_warning_if_not_pytest
     6	
     7	deprecated_path = 'sklearn.cluster.affinity_propagation_'
     8	correct_import_path = 'sklearn.cluster'
     9	
    10	_raise_dep_warning_if_not_pytest(deprecated_path, correct_import_path)
    11
```

---

## STEP 6

### RESPONSE
```
Based on my analysis of the code, I've identified the issue described in the PR description. The problem is in the `_affinity_propagation.py` file, specifically in the `affinity_propagation` function.

According to the documentation (line 93-94), when the algorithm does not converge, it should return an empty array as `cluster_center_indices` and `-1` as label for each training sample. However, the current implementation doesn't properly handle the case when the algorithm doesn't converge due to reaching the maximum number of iterations.

The issue is in the code around line 196-202. When the algorithm reaches the maximum number of iterations (`it == max_iter`), it breaks out of the loop but doesn't set the appropriate return values for non-convergence. Instead, it continues with the normal processing, which can result in incorrect cluster centers and labels.

The necessary change would be to modify the code to properly handle the non-convergence case when the maximum number of iterations is reached, ensuring that it returns an empty array for cluster centers and -1 for all labels, as documented.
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

## STEP 7

### RESPONSE
```
I've identified the issue in the code. The problem is in the `affinity_propagation` function in `/testbed/sklearn/cluster/_affinity_propagation.py`. According to the documentation (lines 93-94), when the algorithm does not converge, it should return an empty array as `cluster_center_indices` and `-1` as label for each training sample.

However, the current implementation doesn't properly handle the case when the algorithm reaches the maximum number of iterations without converging. In the code around lines 196-202, when `it == max_iter`, it breaks out of the loop but doesn't set the appropriate return values for non-convergence. Instead, it continues with the normal processing, which can result in incorrect cluster centers and labels.

The fix would involve modifying the code to properly handle the non-convergence case when the maximum number of iterations is reached, ensuring it returns an empty array for cluster centers and -1 for all labels, as documented.
```

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/cluster/_affinity_propagation.py b/sklearn/cluster/_affinity_propagation.py
--- a/sklearn/cluster/_affinity_propagation.py
+++ b/sklearn/cluster/_affinity_propagation.py
@@ -194,17 +194,19 @@ def affinity_propagation(S, preference=None, convergence_iter=15, max_iter=200,
             unconverged = (np.sum((se == convergence_iter) + (se == 0))
                            != n_samples)
             if (not unconverged and (K > 0)) or (it == max_iter):
+                never_converged = False
                 if verbose:
                     print("Converged after %d iterations." % it)
                 break
     else:
+        never_converged = True
         if verbose:
             print("Did not converge")
 
     I = np.flatnonzero(E)
     K = I.size  # Identify exemplars
 
-    if K > 0:
+    if K > 0 and not never_converged:
         c = np.argmax(S[:, I], axis=1)
         c[I] = np.arange(K)  # Identify clusters
         # Refine the final set of exemplars and clusters and return results
@@ -408,6 +410,7 @@ def predict(self, X):
             Cluster labels.
         """
         check_is_fitted(self)
+        X = check_array(X)
         if not hasattr(self, "cluster_centers_"):
             raise ValueError("Predict method is not supported when "
                              "affinity='precomputed'.")

```

