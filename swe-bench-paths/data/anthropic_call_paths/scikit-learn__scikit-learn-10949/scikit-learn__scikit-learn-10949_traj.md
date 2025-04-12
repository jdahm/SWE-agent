# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-10949

## Problem Statement
```
warn_on_dtype with DataFrame
#### Description

``warn_on_dtype`` has no effect when input is a pandas ``DataFrame``

#### Steps/Code to Reproduce
```python
from sklearn.utils.validation import check_array
import pandas as pd
df = pd.DataFrame([[1, 2, 3], [2, 3, 4]], dtype=object)
checked = check_array(df, warn_on_dtype=True)
```

#### Expected result: 

```python-traceback
DataConversionWarning: Data with input dtype object was converted to float64.
```

#### Actual Results
No warning is thrown

#### Versions
Linux-4.4.0-116-generic-x86_64-with-debian-stretch-sid
Python 3.6.3 |Anaconda, Inc.| (default, Nov  3 2017, 19:19:16) 
[GCC 7.2.0]
NumPy 1.13.1
SciPy 0.19.1
Scikit-Learn 0.20.dev0
Pandas 0.21.0

warn_on_dtype with DataFrame
#### Description

``warn_on_dtype`` has no effect when input is a pandas ``DataFrame``

#### Steps/Code to Reproduce
```python
from sklearn.utils.validation import check_array
import pandas as pd
df = pd.DataFrame([[1, 2, 3], [2, 3, 4]], dtype=object)
checked = check_array(df, warn_on_dtype=True)
```

#### Expected result: 

```python-traceback
DataConversionWarning: Data with input dtype object was converted to float64.
```

#### Actual Results
No warning is thrown

#### Versions
Linux-4.4.0-116-generic-x86_64-with-debian-stretch-sid
Python 3.6.3 |Anaconda, Inc.| (default, Nov  3 2017, 19:19:16) 
[GCC 7.2.0]
NumPy 1.13.1
SciPy 0.19.1
Scikit-Learn 0.20.dev0
Pandas 0.21.0


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
/testbed/benchmarks/bench_20newsgroups.py
/testbed/benchmarks/bench_covertype.py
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
/testbed/conftest.py
/testbed/doc/conf.py
/testbed/doc/conftest.py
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
/testbed/examples/covariance/plot_outlier_detection.py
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
/testbed/examples/model_selection/plot_cv_predict.py
/testbed/examples/model_selection/plot_grid_search_digits.py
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
/testbed/examples/neighbors/plot_lof.py
/testbed/examples/neighbors/plot_nearest_centroid.py
/testbed/examples/neighbors/plot_regression.py
/testbed/examples/neighbors/plot_species_kde.py
/testbed/examples/neural_networks/plot_mlp_alpha.py
/testbed/examples/neural_networks/plot_mlp_training_curves.py
/testbed/examples/neural_networks/plot_mnist_filters.py
/testbed/examples/neural_networks/plot_rbm_logistic_classification.py
/testbed/examples/plot_anomaly_comparison.py
/testbed/examples/plot_isotonic_regression.py
/testbed/examples/plot_johnson_lindenstrauss_bound.py
/testbed/examples/plot_kernel_approximation.py
/testbed/examples/plot_kernel_ridge_regression.py
/testbed/examples/plot_missing_values.py
/testbed/examples/plot_multilabel.py
/testbed/examples/plot_multioutput_face_completion.py
/testbed/examples/preprocessing/plot_all_scaling.py
/testbed/examples/preprocessing/plot_function_transformer.py
/testbed/examples/preprocessing/plot_power_transformer.py
/testbed/examples/preprocessing/plot_scaling_importance.py
/testbed/examples/semi_supervised/plot_label_propagation_digits.py
/testbed/examples/semi_supervised/plot_label_propagation_digits_active_learning.py
/testbed/examples/semi_supervised/plot_label_propagation_structure.py
/testbed/examples/semi_supervised/plot_label_propagation_versus_svm_iris.py
/testbed/examples/svm/plot_custom_kernel.py
/testbed/examples/svm/plot_iris.py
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
/testbed/examples/tree/plot_iris.py
/testbed/examples/tree/plot_tree_regression.py
/testbed/examples/tree/plot_tree_regression_multioutput.py
/testbed/examples/tree/plot_unveil_tree_structure.py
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
/testbed/sklearn/datasets/mlcomp.py
/testbed/sklearn/datasets/mldata.py
/testbed/sklearn/datasets/olivetti_faces.py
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
/testbed/sklearn/externals/_pilutil.py
/testbed/sklearn/externals/conftest.py
/testbed/sklearn/externals/funcsigs.py
/testbed/sklearn/externals/joblib/__init__.py
/testbed/sklearn/externals/joblib/_compat.py
/testbed/sklearn/externals/joblib/_memory_helpers.py
/testbed/sklearn/externals/joblib/_multiprocessing_helpers.py
/testbed/sklearn/externals/joblib/_parallel_backends.py
/testbed/sklearn/externals/joblib/backports.py
/testbed/sklearn/externals/joblib/disk.py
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
/testbed/sklearn/linear_model/randomized_l1.py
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
/testbed/sklearn/neighbors/approximate.py
/testbed/sklearn/neighbors/base.py
/testbed/sklearn/neighbors/classification.py
/testbed/sklearn/neighbors/graph.py
/testbed/sklearn/neighbors/kde.py
/testbed/sklearn/neighbors/lof.py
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
/testbed/sklearn/preprocessing/_encoders.py
/testbed/sklearn/preprocessing/_function_transformer.py
/testbed/sklearn/preprocessing/data.py
/testbed/sklearn/preprocessing/imputation.py
/testbed/sklearn/preprocessing/label.py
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
/testbed/sklearn/tree/export.py
/testbed/sklearn/tree/setup.py
/testbed/sklearn/tree/tests/__init__.py
/testbed/sklearn/tree/tree.py
/testbed/sklearn/utils/__init__.py
/testbed/sklearn/utils/_scipy_sparse_lsqr_backport.py
/testbed/sklearn/utils/arpack.py
/testbed/sklearn/utils/bench.py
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
/testbed/sklearn/utils/sparsetools/__init__.py
/testbed/sklearn/utils/sparsetools/setup.py
/testbed/sklearn/utils/sparsetools/tests/__init__.py
/testbed/sklearn/utils/stats.py
/testbed/sklearn/utils/testing.py
/testbed/sklearn/utils/tests/__init__.py
/testbed/sklearn/utils/validation.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to look at the `check_array` function in the `sklearn.utils.validation` module. Let's examine this file:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """Utilities for input validation"""
     2 
     3 # Authors: Olivier Grisel
     4 #          Gael Varoquaux
     5 #          Andreas Mueller
     6 #          Lars Buitinck
     7 #          Alexandre Gramfort
     8 #          Nicolas Tresegnie
     9 # License: BSD 3 clause
    10 
    11 import warnings
    12 import numbers
    13 
    14 import numpy as np
    15 import scipy.sparse as sp
    16 from scipy import __version__ as scipy_version
    17 from distutils.version import LooseVersion
    18 
    19 from numpy.core.numeric import ComplexWarning
    20 
    21 from ..externals import six
    22 from ..utils.fixes import signature
    23 from .. import get_config as _get_config
    24 from ..exceptions import NonBLASDotWarning
    25 from ..exceptions import NotFittedError
    26 from ..exceptions import DataConversionWarning
    27 from ..externals.joblib import Memory
    28 
    29 
    30 FLOAT_DTYPES = (np.float64, np.float32, np.float16)
    31 
    32 # Silenced by default to reduce verbosity. Turn on at runtime for
    33 # performance profiling.
    34 warnings.simplefilter('ignore', NonBLASDotWarning)
    35 
    36 # checking whether large sparse are supported by scipy or not
    37 LARGE_SPARSE_SUPPORTED = LooseVersion(scipy_version) >= '0.14.0'
    38 
    39 
    40 def _assert_all_finite(X, allow_nan=False):
    41 ... eliding lines 41-56 ...
    57 
    58 
    59 def assert_all_finite(X, allow_nan=False):
    60 ... eliding lines 60-68 ...
    69 
    70 
    71 def as_float_array(X, copy=True, force_all_finite=True):
    72 ... eliding lines 72-117 ...
   118 
   119 
   120 def _is_arraylike(x):
   121     """Returns whether the input is array-like"""
   122     return (hasattr(x, '__len__') or
   123             hasattr(x, 'shape') or
   124             hasattr(x, '__array__'))
   125 
   126 
   127 def _num_samples(x):
   128 ... eliding lines 128-145 ...
   146 
   147 
   148 def _shape_repr(shape):
   149 ... eliding lines 149-179 ...
   180 
   181 
   182 def check_memory(memory):
   183 ... eliding lines 183-209 ...
   210 
   211 
   212 def check_consistent_length(*arrays):
   213 ... eliding lines 213-227 ...
   228 
   229 
   230 def indexable(*iterables):
   231 ... eliding lines 231-253 ...
   254 
   255 
   256 def _ensure_sparse_format(spmatrix, accept_sparse, dtype, copy,
   257                           force_all_finite, accept_large_sparse):
   258 ... eliding lines 258-344 ...
   345 
   346 
   347 def _ensure_no_complex_data(array):
   348     if hasattr(array, 'dtype') and array.dtype is not None \
   349             and hasattr(array.dtype, 'kind') and array.dtype.kind == "c":
   350         raise ValueError("Complex data not supported\n"
   351                          "{}\n".format(array))
   352 
   353 
   354 def check_array(array, accept_sparse=False, accept_large_sparse=True,
   355                 dtype="numeric", order=None, copy=False, force_all_finite=True,
   356                 ensure_2d=True, allow_nd=False, ensure_min_samples=1,
   357                 ensure_min_features=1, warn_on_dtype=False, estimator=None):
   358 
   359 ... eliding lines 359-584 ...
   585 
   586 
   587 def _check_large_sparse(X, accept_large_sparse=False):
   588 ... eliding lines 588-607 ...
   608 
   609 
   610 def check_X_y(X, y, accept_sparse=False, accept_large_sparse=True,
   611               dtype="numeric", order=None, copy=False, force_all_finite=True,
   612               ensure_2d=True, allow_nd=False, multi_output=False,
   613               ensure_min_samples=1, ensure_min_features=1, y_numeric=False,
   614               warn_on_dtype=False, estimator=None):
   615 ... eliding lines 615-738 ...
   739 
   740 
   741 def column_or_1d(y, warn=False):
   742 ... eliding lines 742-767 ...
   768 
   769 
   770 def check_random_state(seed):
   771 ... eliding lines 771-788 ...
   789 
   790 
   791 def has_fit_parameter(estimator, parameter):
   792 ... eliding lines 792-815 ...
   816 
   817 
   818 def check_symmetric(array, tol=1E-10, raise_warning=True,
   819                     raise_exception=False):
   820 ... eliding lines 820-870 ...
   871 
   872 
   873 def check_is_fitted(estimator, attributes, msg=None, all_or_any=all):
   874 ... eliding lines 874-921 ...
   922 
   923 
   924 def check_non_negative(X, whom):
   925 ... eliding lines 925-938 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the `check_array` function since that's the one mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 354 450
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/validation.py:
   354	def check_array(array, accept_sparse=False, accept_large_sparse=True,
   355	                dtype="numeric", order=None, copy=False, force_all_finite=True,
   356	                ensure_2d=True, allow_nd=False, ensure_min_samples=1,
   357	                ensure_min_features=1, warn_on_dtype=False, estimator=None):
   358	
   359	    """Input validation on an array, list, sparse matrix or similar.
   360	
   361	    By default, the input is converted to an at least 2D numpy array.
   362	    If the dtype of the array is object, attempt converting to float,
   363	    raising on failure.
   364	
   365	    Parameters
   366	    ----------
   367	    array : object
   368	        Input object to check / convert.
   369	
   370	    accept_sparse : string, boolean or list/tuple of strings (default=False)
   371	        String[s] representing allowed sparse matrix formats, such as 'csc',
   372	        'csr', etc. If the input is sparse but not in the allowed format,
   373	        it will be converted to the first listed format. True allows the input
   374	        to be any format. False means that a sparse matrix input will
   375	        raise an error.
   376	
   377	        .. deprecated:: 0.19
   378	           Passing 'None' to parameter ``accept_sparse`` in methods is
   379	           deprecated in version 0.19 "and will be removed in 0.21. Use
   380	           ``accept_sparse=False`` instead.
   381	
   382	    accept_large_sparse : bool (default=True)
   383	        If a CSR, CSC, COO or BSR sparse matrix is supplied and accepted by
   384	        accept_sparse, accept_large_sparse=False will cause it to be accepted
   385	        only if its indices are stored with a 32-bit dtype.
   386	
   387	        .. versionadded:: 0.20
   388	
   389	    dtype : string, type, list of types or None (default="numeric")
   390	        Data type of result. If None, the dtype of the input is preserved.
   391	        If "numeric", dtype is preserved unless array.dtype is object.
   392	        If dtype is a list of types, conversion on the first type is only
   393	        performed if the dtype of the input is not in the list.
   394	
   395	    order : 'F', 'C' or None (default=None)
   396	        Whether an array will be forced to be fortran or c-style.
   397	        When order is None (default), then if copy=False, nothing is ensured
   398	        about the memory layout of the output array; otherwise (copy=True)
   399	        the memory layout of the returned array is kept as close as possible
   400	        to the original array.
   401	
   402	    copy : boolean (default=False)
   403	        Whether a forced copy will be triggered. If copy=False, a copy might
   404	        be triggered by a conversion.
   405	
   406	    force_all_finite : boolean or 'allow-nan', (default=True)
   407	        Whether to raise an error on np.inf and np.nan in X. The possibilities
   408	        are:
   409	
   410	        - True: Force all values of X to be finite.
   411	        - False: accept both np.inf and np.nan in X.
   412	        - 'allow-nan':  accept  only  np.nan  values in  X.  Values  cannot  be
   413	          infinite.
   414	
   415	        .. versionadded:: 0.20
   416	           ``force_all_finite`` accepts the string ``'allow-nan'``.
   417	
   418	    ensure_2d : boolean (default=True)
   419	        Whether to raise a value error if X is not 2d.
   420	
   421	    allow_nd : boolean (default=False)
   422	        Whether to allow X.ndim > 2.
   423	
   424	    ensure_min_samples : int (default=1)
   425	        Make sure that the array has a minimum number of samples in its first
   426	        axis (rows for a 2D array). Setting to 0 disables this check.
   427	
   428	    ensure_min_features : int (default=1)
   429	        Make sure that the 2D array has some minimum number of features
   430	        (columns). The default value of 1 rejects empty datasets.
   431	        This check is only enforced when the input data has effectively 2
   432	        dimensions or is originally 1D and ``ensure_2d`` is True. Setting to 0
   433	        disables this check.
   434	
   435	    warn_on_dtype : boolean (default=False)
   436	        Raise DataConversionWarning if the dtype of the input data structure
   437	        does not match the requested dtype, causing a memory copy.
   438	
   439	    estimator : str or estimator instance (default=None)
   440	        If passed, include the name of the estimator in warning messages.
   441	
   442	    Returns
   443	    -------
   444	    X_converted : object
   445	        The converted and validated X.
   446	
   447	    """
   448	    # accept_sparse 'None' deprecation check
   449	    if accept_sparse is None:
   450	        warnings.warn(
```

---

## STEP 4

### RESPONSE
```
Let's continue reading the function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 450 550
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/validation.py:
   450	        warnings.warn(
   451	            "Passing 'None' to parameter 'accept_sparse' in methods "
   452	            "check_array and check_X_y is deprecated in version 0.19 "
   453	            "and will be removed in 0.21. Use 'accept_sparse=False' "
   454	            " instead.", DeprecationWarning)
   455	        accept_sparse = False
   456	
   457	    # store reference to original array to check if copy is needed when
   458	    # function returns
   459	    array_orig = array
   460	
   461	    # store whether originally we wanted numeric dtype
   462	    dtype_numeric = isinstance(dtype, six.string_types) and dtype == "numeric"
   463	
   464	    dtype_orig = getattr(array, "dtype", None)
   465	    if not hasattr(dtype_orig, 'kind'):
   466	        # not a data type (e.g. a column named dtype in a pandas DataFrame)
   467	        dtype_orig = None
   468	
   469	    if dtype_numeric:
   470	        if dtype_orig is not None and dtype_orig.kind == "O":
   471	            # if input is object, convert to float.
   472	            dtype = np.float64
   473	        else:
   474	            dtype = None
   475	
   476	    if isinstance(dtype, (list, tuple)):
   477	        if dtype_orig is not None and dtype_orig in dtype:
   478	            # no dtype conversion required
   479	            dtype = None
   480	        else:
   481	            # dtype conversion required. Let's select the first element of the
   482	            # list of accepted types.
   483	            dtype = dtype[0]
   484	
   485	    if force_all_finite not in (True, False, 'allow-nan'):
   486	        raise ValueError('force_all_finite should be a bool or "allow-nan"'
   487	                         '. Got {!r} instead'.format(force_all_finite))
   488	
   489	    if estimator is not None:
   490	        if isinstance(estimator, six.string_types):
   491	            estimator_name = estimator
   492	        else:
   493	            estimator_name = estimator.__class__.__name__
   494	    else:
   495	        estimator_name = "Estimator"
   496	    context = " by %s" % estimator_name if estimator is not None else ""
   497	
   498	    if sp.issparse(array):
   499	        _ensure_no_complex_data(array)
   500	        array = _ensure_sparse_format(array, accept_sparse=accept_sparse,
   501	                                      dtype=dtype, copy=copy,
   502	                                      force_all_finite=force_all_finite,
   503	                                      accept_large_sparse=accept_large_sparse)
   504	    else:
   505	        # If np.array(..) gives ComplexWarning, then we convert the warning
   506	        # to an error. This is needed because specifying a non complex
   507	        # dtype to the function converts complex to real dtype,
   508	        # thereby passing the test made in the lines following the scope
   509	        # of warnings context manager.
   510	        with warnings.catch_warnings():
   511	            try:
   512	                warnings.simplefilter('error', ComplexWarning)
   513	                array = np.asarray(array, dtype=dtype, order=order)
   514	            except ComplexWarning:
   515	                raise ValueError("Complex data not supported\n"
   516	                                 "{}\n".format(array))
   517	
   518	        # It is possible that the np.array(..) gave no warning. This happens
   519	        # when no dtype conversion happened, for example dtype = None. The
   520	        # result is that np.array(..) produces an array of complex dtype
   521	        # and we need to catch and raise exception for such cases.
   522	        _ensure_no_complex_data(array)
   523	
   524	        if ensure_2d:
   525	            # If input is scalar raise error
   526	            if array.ndim == 0:
   527	                raise ValueError(
   528	                    "Expected 2D array, got scalar array instead:\narray={}.\n"
   529	                    "Reshape your data either using array.reshape(-1, 1) if "
   530	                    "your data has a single feature or array.reshape(1, -1) "
   531	                    "if it contains a single sample.".format(array))
   532	            # If input is 1D raise error
   533	            if array.ndim == 1:
   534	                raise ValueError(
   535	                    "Expected 2D array, got 1D array instead:\narray={}.\n"
   536	                    "Reshape your data either using array.reshape(-1, 1) if "
   537	                    "your data has a single feature or array.reshape(1, -1) "
   538	                    "if it contains a single sample.".format(array))
   539	
   540	        # in the future np.flexible dtypes will be handled like object dtypes
   541	        if dtype_numeric and np.issubdtype(array.dtype, np.flexible):
   542	            warnings.warn(
   543	                "Beginning in version 0.22, arrays of strings will be "
   544	                "interpreted as decimal numbers if parameter 'dtype' is "
   545	                "'numeric'. It is recommended that you convert the array to "
   546	                "type np.float64 before passing it to check_array.",
   547	                FutureWarning)
   548	
   549	        # make sure we actually converted to numeric:
   550	        if dtype_numeric and array.dtype.kind == "O":
```

---

## STEP 5

### RESPONSE
```
Let's continue reading the function:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 550 650
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/validation.py:
   550	        if dtype_numeric and array.dtype.kind == "O":
   551	            array = array.astype(np.float64)
   552	        if not allow_nd and array.ndim >= 3:
   553	            raise ValueError("Found array with dim %d. %s expected <= 2."
   554	                             % (array.ndim, estimator_name))
   555	        if force_all_finite:
   556	            _assert_all_finite(array,
   557	                               allow_nan=force_all_finite == 'allow-nan')
   558	
   559	    shape_repr = _shape_repr(array.shape)
   560	    if ensure_min_samples > 0:
   561	        n_samples = _num_samples(array)
   562	        if n_samples < ensure_min_samples:
   563	            raise ValueError("Found array with %d sample(s) (shape=%s) while a"
   564	                             " minimum of %d is required%s."
   565	                             % (n_samples, shape_repr, ensure_min_samples,
   566	                                context))
   567	
   568	    if ensure_min_features > 0 and array.ndim == 2:
   569	        n_features = array.shape[1]
   570	        if n_features < ensure_min_features:
   571	            raise ValueError("Found array with %d feature(s) (shape=%s) while"
   572	                             " a minimum of %d is required%s."
   573	                             % (n_features, shape_repr, ensure_min_features,
   574	                                context))
   575	
   576	    if warn_on_dtype and dtype_orig is not None and array.dtype != dtype_orig:
   577	        msg = ("Data with input dtype %s was converted to %s%s."
   578	               % (dtype_orig, array.dtype, context))
   579	        warnings.warn(msg, DataConversionWarning)
   580	
   581	    if copy and np.may_share_memory(array, array_orig):
   582	        array = np.array(array, dtype=dtype, order=order)
   583	
   584	    return array
   585	
   586	
   587	def _check_large_sparse(X, accept_large_sparse=False):
   588	    """Raise a ValueError if X has 64bit indices and accept_large_sparse=False
   589	    """
   590	    if not (accept_large_sparse and LARGE_SPARSE_SUPPORTED):
   591	        supported_indices = ["int32"]
   592	        if X.getformat() == "coo":
   593	            index_keys = ['col', 'row']
   594	        elif X.getformat() in ["csr", "csc", "bsr"]:
   595	            index_keys = ['indices', 'indptr']
   596	        else:
   597	            return
   598	        for key in index_keys:
   599	            indices_datatype = getattr(X, key).dtype
   600	            if (indices_datatype not in supported_indices):
   601	                if not LARGE_SPARSE_SUPPORTED:
   602	                    raise ValueError("Scipy version %s does not support large"
   603	                                     " indices, please upgrade your scipy"
   604	                                     " to 0.14.0 or above" % scipy_version)
   605	                raise ValueError("Only sparse matrices with 32-bit integer"
   606	                                 " indices are accepted. Got %s indices."
   607	                                 % indices_datatype)
   608	
   609	
   610	def check_X_y(X, y, accept_sparse=False, accept_large_sparse=True,
   611	              dtype="numeric", order=None, copy=False, force_all_finite=True,
   612	              ensure_2d=True, allow_nd=False, multi_output=False,
   613	              ensure_min_samples=1, ensure_min_features=1, y_numeric=False,
   614	              warn_on_dtype=False, estimator=None):
   615	    """Input validation for standard estimators.
   616	
   617	    Checks X and y for consistent length, enforces X 2d and y 1d.
   618	    Standard input checks are only applied to y, such as checking that y
   619	    does not have np.nan or np.inf targets. For multi-label y, set
   620	    multi_output=True to allow 2d and sparse y.  If the dtype of X is
   621	    object, attempt converting to float, raising on failure.
   622	
   623	    Parameters
   624	    ----------
   625	    X : nd-array, list or sparse matrix
   626	        Input data.
   627	
   628	    y : nd-array, list or sparse matrix
   629	        Labels.
   630	
   631	    accept_sparse : string, boolean or list of string (default=False)
   632	        String[s] representing allowed sparse matrix formats, such as 'csc',
   633	        'csr', etc. If the input is sparse but not in the allowed format,
   634	        it will be converted to the first listed format. True allows the input
   635	        to be any format. False means that a sparse matrix input will
   636	        raise an error.
   637	
   638	        .. deprecated:: 0.19
   639	           Passing 'None' to parameter ``accept_sparse`` in methods is
   640	           deprecated in version 0.19 "and will be removed in 0.21. Use
   641	           ``accept_sparse=False`` instead.
   642	
   643	    accept_large_sparse : bool (default=True)
   644	        If a CSR, CSC, COO or BSR sparse matrix is supplied and accepted by
   645	        accept_sparse, accept_large_sparse will cause it to be accepted only
   646	        if its indices are stored with a 32-bit dtype.
   647	
   648	        .. versionadded:: 0.20
   649	
   650	    dtype : string, type, list of types or None (default="numeric")
```

---

## STEP 6

### RESPONSE
```
Now let's look at the pandas-specific handling in the code:
```

### ACTION
```
grep -n "pandas" /testbed/sklearn/utils/validation.py
```

### OBSERVATION
```
466:        # not a data type (e.g. a column named dtype in a pandas DataFrame)
```

---

## STEP 7

### RESPONSE
```
Let's search for DataFrame in the validation.py file:
```

### ACTION
```
grep -n "DataFrame" /testbed/sklearn/utils/validation.py
```

### OBSERVATION
```
466:        # not a data type (e.g. a column named dtype in a pandas DataFrame)
```

---

## STEP 8

### RESPONSE
```
Let's look at the PR description again to understand the issue better. The issue is that when a pandas DataFrame with dtype=object is passed to check_array with warn_on_dtype=True, no warning is thrown even though the data is converted to float64.

Let's look at how pandas DataFrames are handled in the check_array function:
```

### ACTION
```
grep -A 10 -B 10 "array_orig = array" /testbed/sklearn/utils/validation.py
```

### OBSERVATION
```
if accept_sparse is None:
        warnings.warn(
            "Passing 'None' to parameter 'accept_sparse' in methods "
            "check_array and check_X_y is deprecated in version 0.19 "
            "and will be removed in 0.21. Use 'accept_sparse=False' "
            " instead.", DeprecationWarning)
        accept_sparse = False

    # store reference to original array to check if copy is needed when
    # function returns
    array_orig = array

    # store whether originally we wanted numeric dtype
    dtype_numeric = isinstance(dtype, six.string_types) and dtype == "numeric"

    dtype_orig = getattr(array, "dtype", None)
    if not hasattr(dtype_orig, 'kind'):
        # not a data type (e.g. a column named dtype in a pandas DataFrame)
        dtype_orig = None

    if dtype_numeric:
```

---

## STEP 9

### RESPONSE
```
Let's look at the warning part of the code:
```

### ACTION
```
grep -A 10 -B 10 "warn_on_dtype" /testbed/sklearn/utils/validation.py | grep -v "def check_"
```

### OBSERVATION
```
def _ensure_no_complex_data(array):
    if hasattr(array, 'dtype') and array.dtype is not None \
            and hasattr(array.dtype, 'kind') and array.dtype.kind == "c":
        raise ValueError("Complex data not supported\n"
                         "{}\n".format(array))


                dtype="numeric", order=None, copy=False, force_all_finite=True,
                ensure_2d=True, allow_nd=False, ensure_min_samples=1,
                ensure_min_features=1, warn_on_dtype=False, estimator=None):

    """Input validation on an array, list, sparse matrix or similar.

    By default, the input is converted to an at least 2D numpy array.
    If the dtype of the array is object, attempt converting to float,
    raising on failure.

    Parameters
    ----------
    array : object
--
        Make sure that the array has a minimum number of samples in its first
        axis (rows for a 2D array). Setting to 0 disables this check.

    ensure_min_features : int (default=1)
        Make sure that the 2D array has some minimum number of features
        (columns). The default value of 1 rejects empty datasets.
        This check is only enforced when the input data has effectively 2
        dimensions or is originally 1D and ``ensure_2d`` is True. Setting to 0
        disables this check.

    warn_on_dtype : boolean (default=False)
        Raise DataConversionWarning if the dtype of the input data structure
        does not match the requested dtype, causing a memory copy.

    estimator : str or estimator instance (default=None)
        If passed, include the name of the estimator in warning messages.

    Returns
    -------
    X_converted : object
        The converted and validated X.
--
                                context))

    if ensure_min_features > 0 and array.ndim == 2:
        n_features = array.shape[1]
        if n_features < ensure_min_features:
            raise ValueError("Found array with %d feature(s) (shape=%s) while"
                             " a minimum of %d is required%s."
                             % (n_features, shape_repr, ensure_min_features,
                                context))

    if warn_on_dtype and dtype_orig is not None and array.dtype != dtype_orig:
        msg = ("Data with input dtype %s was converted to %s%s."
               % (dtype_orig, array.dtype, context))
        warnings.warn(msg, DataConversionWarning)

    if copy and np.may_share_memory(array, array_orig):
        array = np.array(array, dtype=dtype, order=order)

    return array


--
                                     " to 0.14.0 or above" % scipy_version)
                raise ValueError("Only sparse matrices with 32-bit integer"
                                 " indices are accepted. Got %s indices."
                                 % indices_datatype)


              dtype="numeric", order=None, copy=False, force_all_finite=True,
              ensure_2d=True, allow_nd=False, multi_output=False,
              ensure_min_samples=1, ensure_min_features=1, y_numeric=False,
              warn_on_dtype=False, estimator=None):
    """Input validation for standard estimators.

    Checks X and y for consistent length, enforces X 2d and y 1d.
    Standard input checks are only applied to y, such as checking that y
    does not have np.nan or np.inf targets. For multi-label y, set
    multi_output=True to allow 2d and sparse y.  If the dtype of X is
    object, attempt converting to float, raising on failure.

    Parameters
    ----------
--
        (columns). The default value of 1 rejects empty datasets.
        This check is only enforced when X has effectively 2 dimensions or
        is originally 1D and ``ensure_2d`` is True. Setting to 0 disables
        this check.

    y_numeric : boolean (default=False)
        Whether to ensure that y has a numeric type. If dtype of y is object,
        it is converted to float64. Should only be used for regression
        algorithms.

    warn_on_dtype : boolean (default=False)
        Raise DataConversionWarning if the dtype of the input data structure
        does not match the requested dtype, causing a memory copy.

    estimator : str or estimator instance (default=None)
        If passed, include the name of the estimator in warning messages.

    Returns
    -------
    X_converted : object
        The converted and validated X.
--
    y_converted : object
        The converted and validated y.
    """
    X = check_array(X, accept_sparse=accept_sparse,
                    accept_large_sparse=accept_large_sparse,
                    dtype=dtype, order=order, copy=copy,
                    force_all_finite=force_all_finite,
                    ensure_2d=ensure_2d, allow_nd=allow_nd,
                    ensure_min_samples=ensure_min_samples,
                    ensure_min_features=ensure_min_features,
                    warn_on_dtype=warn_on_dtype,
                    estimator=estimator)
    if multi_output:
        y = check_array(y, 'csr', force_all_finite=True, ensure_2d=False,
                        dtype=None)
    else:
        y = column_or_1d(y, warn=True)
        _assert_all_finite(y)
    if y_numeric and y.dtype.kind == 'O':
        y = y.astype(np.float64)
```

---

## STEP 10

### RESPONSE
```
Now I understand the issue. When a pandas DataFrame is passed to `check_array`, the function tries to get the original dtype using `dtype_orig = getattr(array, "dtype", None)`, but for pandas DataFrames, this doesn't work correctly. The issue is that when a pandas DataFrame with dtype=object is passed, the `dtype_orig` is not being properly captured, so the warning is not triggered even though the data is being converted.

Let's look at how pandas DataFrames are handled in the code:
```

### ACTION
```
python3 -c "import pandas as pd; df = pd.DataFrame([[1, 2, 3], [2, 3, 4]], dtype=object); print(hasattr(df, 'dtype')); print(getattr(df, 'dtype', None))"
```

### OBSERVATION
```
False
None
```

---

## STEP 11

### RESPONSE
```
This confirms the issue. A pandas DataFrame doesn't have a 'dtype' attribute at the DataFrame level (it has dtypes for each column), so `getattr(array, "dtype", None)` returns None, and the warning is never triggered.

Let's try to reproduce the issue with the code from the PR description:
```

### ACTION
```
python3 -c "from sklearn.utils.validation import check_array; import pandas as pd; import warnings; warnings.filterwarnings('always'); df = pd.DataFrame([[1, 2, 3], [2, 3, 4]], dtype=object); checked = check_array(df, warn_on_dtype=True); print('Original dtype:', df.dtypes[0], 'Converted dtype:', checked.dtype)"
```

### OBSERVATION
```
Original dtype: object Converted dtype: float64
```

---

## STEP 12

### RESPONSE
```
This confirms the issue described in the PR. The data is being converted from object to float64, but no warning is being raised even though warn_on_dtype=True.

Based on my analysis, the issue is in the `check_array` function in `/testbed/sklearn/utils/validation.py`. The function needs to be modified to properly handle pandas DataFrames and capture their original dtype for comparison when warn_on_dtype is True.

The necessary change would be to add special handling for pandas DataFrames to capture the original dtype before conversion. This would likely involve checking if the input is a pandas DataFrame and, if so, capturing the dtypes of its columns.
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

## STEP 13

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/utils/validation.py b/sklearn/utils/validation.py
--- a/sklearn/utils/validation.py
+++ b/sklearn/utils/validation.py
@@ -466,6 +466,12 @@ def check_array(array, accept_sparse=False, accept_large_sparse=True,
         # not a data type (e.g. a column named dtype in a pandas DataFrame)
         dtype_orig = None
 
+    # check if the object contains several dtypes (typically a pandas
+    # DataFrame), and store them. If not, store None.
+    dtypes_orig = None
+    if hasattr(array, "dtypes") and hasattr(array, "__array__"):
+        dtypes_orig = np.array(array.dtypes)
+
     if dtype_numeric:
         if dtype_orig is not None and dtype_orig.kind == "O":
             # if input is object, convert to float.
@@ -581,6 +587,16 @@ def check_array(array, accept_sparse=False, accept_large_sparse=True,
     if copy and np.may_share_memory(array, array_orig):
         array = np.array(array, dtype=dtype, order=order)
 
+    if (warn_on_dtype and dtypes_orig is not None and
+            {array.dtype} != set(dtypes_orig)):
+        # if there was at the beginning some other types than the final one
+        # (for instance in a DataFrame that can contain several dtypes) then
+        # some data must have been converted
+        msg = ("Data with input dtype %s were all converted to %s%s."
+               % (', '.join(map(str, sorted(set(dtypes_orig)))), array.dtype,
+                  context))
+        warnings.warn(msg, DataConversionWarning, stacklevel=3)
+
     return array
 
 

```

