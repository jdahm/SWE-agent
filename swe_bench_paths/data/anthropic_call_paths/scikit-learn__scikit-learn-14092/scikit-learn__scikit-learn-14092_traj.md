# TRAJECTORY ANALYSIS

## Instance ID: scikit-learn__scikit-learn-14092

## Problem Statement
```
NCA fails in GridSearch due to too strict parameter checks
NCA checks its parameters to have a specific type, which can easily fail in a GridSearch due to how param grid is made.

Here is an example:
```python
import numpy as np

from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import NeighborhoodComponentsAnalysis
from sklearn.neighbors import KNeighborsClassifier

X = np.random.random_sample((100, 10))
y = np.random.randint(2, size=100)

nca = NeighborhoodComponentsAnalysis()
knn = KNeighborsClassifier()

pipe = Pipeline([('nca', nca),
                 ('knn', knn)])
                
params = {'nca__tol': [0.1, 0.5, 1],
          'nca__n_components': np.arange(1, 10)}
          
gs = GridSearchCV(estimator=pipe, param_grid=params, error_score='raise')
gs.fit(X,y)
```

The issue is that for `tol`: 1 is not a float, and for  `n_components`: np.int64 is not int

Before proposing a fix for this specific situation, I'd like to have your general opinion about parameter checking.  
I like this idea of common parameter checking tool introduced with the NCA PR. What do you think about extending it across the code-base (or at least for new or recent estimators) ?

Currently parameter checking is not always done or often partially done, and is quite redundant. For instance, here is the input validation of lda:
```python
def _check_params(self):
        """Check model parameters."""
        if self.n_components <= 0:
            raise ValueError("Invalid 'n_components' parameter: %r"
                             % self.n_components)

        if self.total_samples <= 0:
            raise ValueError("Invalid 'total_samples' parameter: %r"
                             % self.total_samples)

        if self.learning_offset < 0:
            raise ValueError("Invalid 'learning_offset' parameter: %r"
                             % self.learning_offset)

        if self.learning_method not in ("batch", "online"):
            raise ValueError("Invalid 'learning_method' parameter: %r"
                             % self.learning_method)
```
most params aren't checked and for those who are there's a lot of duplicated code.

A propose to be upgrade the new tool to be able to check open/closed intervals (currently only closed) and list membership.

The api would be something like that:
```
check_param(param, name, valid_options)
```
where valid_options would be a dict of `type: constraint`. e.g for the `beta_loss` param of `NMF`, it can be either a float or a string in a list, which would give
```
valid_options = {numbers.Real: None,  # None for no constraint
                 str: ['frobenius', 'kullback-leibler', 'itakura-saito']}
```
Sometimes a parameter can only be positive or within a given interval, e.g. `l1_ratio` of `LogisticRegression` must be between 0 and 1, which would give
```
valid_options = {numbers.Real: Interval(0, 1, closed='both')}
```
positivity of e.g. `max_iter` would be `numbers.Integral: Interval(left=1)`.

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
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
/testbed/examples/ensemble/plot_voting_decision_regions.py
/testbed/examples/ensemble/plot_voting_probas.py
/testbed/examples/ensemble/plot_voting_regressor.py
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
/testbed/examples/inspection/plot_partial_dependence.py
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
/testbed/examples/svm/plot_svm_tie_breaking.py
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
/testbed/sklearn/_build_utils/openmp_helpers.py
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
/testbed/sklearn/conftest.py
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
/testbed/sklearn/ensemble/_hist_gradient_boosting/__init__.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/binning.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/gradient_boosting.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/grower.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/loss.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/predictor.py
/testbed/sklearn/ensemble/_hist_gradient_boosting/tests/__init__.py
/testbed/sklearn/ensemble/bagging.py
/testbed/sklearn/ensemble/base.py
/testbed/sklearn/ensemble/forest.py
/testbed/sklearn/ensemble/gradient_boosting.py
/testbed/sklearn/ensemble/iforest.py
/testbed/sklearn/ensemble/partial_dependence.py
/testbed/sklearn/ensemble/setup.py
/testbed/sklearn/ensemble/tests/__init__.py
/testbed/sklearn/ensemble/voting.py
/testbed/sklearn/ensemble/weight_boosting.py
/testbed/sklearn/exceptions.py
/testbed/sklearn/experimental/__init__.py
/testbed/sklearn/experimental/enable_hist_gradient_boosting.py
/testbed/sklearn/experimental/enable_iterative_imputer.py
/testbed/sklearn/experimental/tests/__init__.py
/testbed/sklearn/externals/__init__.py
/testbed/sklearn/externals/_arff.py
/testbed/sklearn/externals/_pilutil.py
/testbed/sklearn/externals/conftest.py
/testbed/sklearn/externals/joblib/__init__.py
/testbed/sklearn/externals/joblib/numpy_pickle.py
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
/testbed/sklearn/gaussian_process/gpc.py
/testbed/sklearn/gaussian_process/gpr.py
/testbed/sklearn/gaussian_process/kernels.py
/testbed/sklearn/gaussian_process/tests/__init__.py
/testbed/sklearn/impute/__init__.py
/testbed/sklearn/impute/_base.py
/testbed/sklearn/impute/_iterative.py
/testbed/sklearn/impute/tests/__init__.py
/testbed/sklearn/inspection/__init__.py
/testbed/sklearn/inspection/partial_dependence.py
/testbed/sklearn/inspection/tests/__init__.py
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
Let's first look at the NeighborhoodComponentsAnalysis class mentioned in the PR description to understand the issue:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/neighbors/nca.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # coding: utf-8
     2 """
     3 Neighborhood Component Analysis
     4 """
     5 
     6 # Authors: William de Vazelhes <wdevazelhes@gmail.com>
     7 #          John Chiotellis <ioannis.chiotellis@in.tum.de>
     8 # License: BSD 3 clause
     9 
    10 from __future__ import print_function
    11 
    12 from warnings import warn
    13 import numpy as np
    14 import sys
    15 import time
    16 from scipy.optimize import minimize
    17 from ..utils.extmath import softmax
    18 from ..metrics import pairwise_distances
    19 from ..base import BaseEstimator, TransformerMixin
    20 from ..preprocessing import LabelEncoder
    21 from ..decomposition import PCA
    22 from ..utils.multiclass import check_classification_targets
    23 from ..utils.random import check_random_state
    24 from ..utils.validation import (check_is_fitted, check_array, check_X_y,
    25                                 check_scalar)
    26 from ..exceptions import ConvergenceWarning
    27 
    28 
    29 class NeighborhoodComponentsAnalysis(BaseEstimator, TransformerMixin):
    30     """Neighborhood Components Analysis
    31 
    32     Neighborhood Component Analysis (NCA) is a machine learning algorithm for
    33     metric learning. It learns a linear transformation in a supervised fashion
    34     to improve the classification accuracy of a stochastic nearest neighbors
    35     rule in the transformed space.
    36 
    37     Read more in the :ref:`User Guide <nca>`.
    38 
    39     Parameters
    40     ----------
    41     n_components : int, optional (default=None)
    42         Preferred dimensionality of the projected space.
    43         If None it will be set to ``n_features``.
    44 
    45     init : string or numpy array, optional (default='auto')
    46         Initialization of the linear transformation. Possible options are
    47         'auto', 'pca', 'lda', 'identity', 'random', and a numpy array of shape
    48         (n_features_a, n_features_b).
    49 
    50         'auto'
    51             Depending on ``n_components``, the most reasonable initialization
    52             will be chosen. If ``n_components <= n_classes`` we use 'lda', as
    53             it uses labels information. If not, but
    54             ``n_components < min(n_features, n_samples)``, we use 'pca', as
    55             it projects data in meaningful directions (those of higher
    56             variance). Otherwise, we just use 'identity'.
    57 
    58         'pca'
    59             ``n_components`` principal components of the inputs passed
    60             to :meth:`fit` will be used to initialize the transformation.
    61             (See `decomposition.PCA`)
    62 
    63         'lda'
    64             ``min(n_components, n_classes)`` most discriminative
    65             components of the inputs passed to :meth:`fit` will be used to
    66             initialize the transformation. (If ``n_components > n_classes``,
    67             the rest of the components will be zero.) (See
    68             `discriminant_analysis.LinearDiscriminantAnalysis`)
    69 
    70         'identity'
    71             If ``n_components`` is strictly smaller than the
    72             dimensionality of the inputs passed to :meth:`fit`, the identity
    73             matrix will be truncated to the first ``n_components`` rows.
    74 
    75         'random'
    76             The initial transformation will be a random array of shape
    77             `(n_components, n_features)`. Each value is sampled from the
    78             standard normal distribution.
    79 
    80         numpy array
    81             n_features_b must match the dimensionality of the inputs passed to
    82             :meth:`fit` and n_features_a must be less than or equal to that.
    83             If ``n_components`` is not None, n_features_a must match it.
    84 
    85     warm_start : bool, optional, (default=False)
    86         If True and :meth:`fit` has been called before, the solution of the
    87         previous call to :meth:`fit` is used as the initial linear
    88         transformation (``n_components`` and ``init`` will be ignored).
    89 
    90     max_iter : int, optional (default=50)
    91         Maximum number of iterations in the optimization.
    92 
    93     tol : float, optional (default=1e-5)
    94         Convergence tolerance for the optimization.
    95 
    96     callback : callable, optional (default=None)
    97         If not None, this function is called after every iteration of the
    98         optimizer, taking as arguments the current solution (flattened
    99         transformation matrix) and the number of iterations. This might be
   100         useful in case one wants to examine or store the transformation
   101         found after each iteration.
   102 
   103     verbose : int, optional (default=0)
   104         If 0, no progress messages will be printed.
   105         If 1, progress messages will be printed to stdout.
   106         If > 1, progress messages will be printed and the ``disp``
   107         parameter of :func:`scipy.optimize.minimize` will be set to
   108         ``verbose - 2``.
   109 
   110     random_state : int or numpy.RandomState or None, optional (default=None)
   111         A pseudo random number generator object or a seed for it if int. If
   112         ``init='random'``, ``random_state`` is used to initialize the random
   113         transformation. If ``init='pca'``, ``random_state`` is passed as an
   114         argument to PCA when initializing the transformation.
   115 
   116     Attributes
   117     ----------
   118     components_ : array, shape (n_components, n_features)
   119         The linear transformation learned during fitting.
   120 
   121     n_iter_ : int
   122         Counts the number of iterations performed by the optimizer.
   123 
   124     Examples
   125     --------
   126     >>> from sklearn.neighbors.nca import NeighborhoodComponentsAnalysis
   127     >>> from sklearn.neighbors import KNeighborsClassifier
   128     >>> from sklearn.datasets import load_iris
   129     >>> from sklearn.model_selection import train_test_split
   130     >>> X, y = load_iris(return_X_y=True)
   131     >>> X_train, X_test, y_train, y_test = train_test_split(X, y,
   132     ... stratify=y, test_size=0.7, random_state=42)
   133     >>> nca = NeighborhoodComponentsAnalysis(random_state=42)
   134     >>> nca.fit(X_train, y_train)
   135     NeighborhoodComponentsAnalysis(...)
   136     >>> knn = KNeighborsClassifier(n_neighbors=3)
   137     >>> knn.fit(X_train, y_train)
   138     KNeighborsClassifier(...)
   139     >>> print(knn.score(X_test, y_test))
   140     0.933333...
   141     >>> knn.fit(nca.transform(X_train), y_train)
   142     KNeighborsClassifier(...)
   143     >>> print(knn.score(nca.transform(X_test), y_test))
   144     0.961904...
   145 
   146     References
   147     ----------
   148     .. [1] J. Goldberger, G. Hinton, S. Roweis, R. Salakhutdinov.
   149            "Neighbourhood Components Analysis". Advances in Neural Information
   150            Processing Systems. 17, 513-520, 2005.
   151            http://www.cs.nyu.edu/~roweis/papers/ncanips.pdf
   152 
   153     .. [2] Wikipedia entry on Neighborhood Components Analysis
   154            https://en.wikipedia.org/wiki/Neighbourhood_components_analysis
   155 
   156     """
   157 
   158     def __init__(self, n_components=None, init='auto', warm_start=False,
   159                  max_iter=50, tol=1e-5, callback=None, verbose=0,
   160                  random_state=None):
   161 ... eliding lines 161-168 ...
   169 
   170     def fit(self, X, y):
   171 ... eliding lines 171-236 ...
   237 
   238     def transform(self, X):
   239 ... eliding lines 239-260 ...
   261 
   262     def _validate_params(self, X, y):
   263 ... eliding lines 263-368 ...
   369 
   370     def _initialize(self, X, y, init):
   371 ... eliding lines 371-434 ...
   435 
   436     def _callback(self, transformation):
   437 ... eliding lines 437-447 ...
   448 
   449     def _loss_grad_lbfgs(self, transformation, X, same_class_mask, sign=1.0):
   450 ... eliding lines 450-515 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the parameter validation part of the NCA class:
```

### ACTION
```
str_replace_editor view /testbed/sklearn/neighbors/nca.py --view_range 262 368
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/neighbors/nca.py:
   262	    def _validate_params(self, X, y):
   263	        """Validate parameters as soon as :meth:`fit` is called.
   264	
   265	        Parameters
   266	        ----------
   267	        X : array-like, shape (n_samples, n_features)
   268	            The training samples.
   269	
   270	        y : array-like, shape (n_samples,)
   271	            The corresponding training labels.
   272	
   273	        Returns
   274	        -------
   275	        X : array, shape (n_samples, n_features)
   276	            The validated training samples.
   277	
   278	        y : array, shape (n_samples,)
   279	            The validated training labels, encoded to be integers in
   280	            the range(0, n_classes).
   281	
   282	        init : string or numpy array of shape (n_features_a, n_features_b)
   283	            The validated initialization of the linear transformation.
   284	
   285	        Raises
   286	        -------
   287	        TypeError
   288	            If a parameter is not an instance of the desired type.
   289	
   290	        ValueError
   291	            If a parameter's value violates its legal value range or if the
   292	            combination of two or more given parameters is incompatible.
   293	        """
   294	
   295	        # Validate the inputs X and y, and converts y to numerical classes.
   296	        X, y = check_X_y(X, y, ensure_min_samples=2)
   297	        check_classification_targets(y)
   298	        y = LabelEncoder().fit_transform(y)
   299	
   300	        # Check the preferred dimensionality of the projected space
   301	        if self.n_components is not None:
   302	            check_scalar(self.n_components, 'n_components', int, 1)
   303	
   304	            if self.n_components > X.shape[1]:
   305	                raise ValueError('The preferred dimensionality of the '
   306	                                 'projected space `n_components` ({}) cannot '
   307	                                 'be greater than the given data '
   308	                                 'dimensionality ({})!'
   309	                                 .format(self.n_components, X.shape[1]))
   310	
   311	        # If warm_start is enabled, check that the inputs are consistent
   312	        check_scalar(self.warm_start, 'warm_start', bool)
   313	        if self.warm_start and hasattr(self, 'components_'):
   314	            if self.components_.shape[1] != X.shape[1]:
   315	                raise ValueError('The new inputs dimensionality ({}) does not '
   316	                                 'match the input dimensionality of the '
   317	                                 'previously learned transformation ({}).'
   318	                                 .format(X.shape[1],
   319	                                         self.components_.shape[1]))
   320	
   321	        check_scalar(self.max_iter, 'max_iter', int, 1)
   322	        check_scalar(self.tol, 'tol', float, 0.)
   323	        check_scalar(self.verbose, 'verbose', int, 0)
   324	
   325	        if self.callback is not None:
   326	            if not callable(self.callback):
   327	                raise ValueError('`callback` is not callable.')
   328	
   329	        # Check how the linear transformation should be initialized
   330	        init = self.init
   331	
   332	        if isinstance(init, np.ndarray):
   333	            init = check_array(init)
   334	
   335	            # Assert that init.shape[1] = X.shape[1]
   336	            if init.shape[1] != X.shape[1]:
   337	                raise ValueError(
   338	                    'The input dimensionality ({}) of the given '
   339	                    'linear transformation `init` must match the '
   340	                    'dimensionality of the given inputs `X` ({}).'
   341	                    .format(init.shape[1], X.shape[1]))
   342	
   343	            # Assert that init.shape[0] <= init.shape[1]
   344	            if init.shape[0] > init.shape[1]:
   345	                raise ValueError(
   346	                    'The output dimensionality ({}) of the given '
   347	                    'linear transformation `init` cannot be '
   348	                    'greater than its input dimensionality ({}).'
   349	                    .format(init.shape[0], init.shape[1]))
   350	
   351	            if self.n_components is not None:
   352	                # Assert that self.n_components = init.shape[0]
   353	                if self.n_components != init.shape[0]:
   354	                    raise ValueError('The preferred dimensionality of the '
   355	                                     'projected space `n_components` ({}) does'
   356	                                     ' not match the output dimensionality of '
   357	                                     'the given linear transformation '
   358	                                     '`init` ({})!'
   359	                                     .format(self.n_components,
   360	                                             init.shape[0]))
   361	        elif init in ['auto', 'pca', 'lda', 'identity', 'random']:
   362	            pass
   363	        else:
   364	            raise ValueError(
   365	                "`init` must be 'auto', 'pca', 'lda', 'identity', 'random' "
   366	                "or a numpy array of shape (n_components, n_features).")
   367	
   368	        return X, y, init
```

---

## STEP 4

### RESPONSE
```
Now let's look at the `check_scalar` function that's being used for parameter validation:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "def check_scalar"
```

### OBSERVATION
```
/testbed/sklearn/utils/validation.py
```

---

## STEP 5

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/validation.py:
     1	"""Utilities for input validation"""
     2	
     3	# Authors: Olivier Grisel
     4	#          Gael Varoquaux
     5	#          Andreas Mueller
     6	#          Lars Buitinck
     7	#          Alexandre Gramfort
     8	#          Nicolas Tresegnie
     9	# License: BSD 3 clause
    10	
    11	import warnings
    12	import numbers
    13	
    14	import numpy as np
    15	import scipy.sparse as sp
    16	from distutils.version import LooseVersion
    17	from inspect import signature
    18	
    19	from numpy.core.numeric import ComplexWarning
    20	
    21	from .fixes import _object_dtype_isnan
    22	from .. import get_config as _get_config
    23	from ..exceptions import NonBLASDotWarning
    24	from ..exceptions import NotFittedError
    25	from ..exceptions import DataConversionWarning
    26	from ._joblib import Memory
    27	from ._joblib import __version__ as joblib_version
    28	
    29	FLOAT_DTYPES = (np.float64, np.float32, np.float16)
    30	
    31	# Silenced by default to reduce verbosity. Turn on at runtime for
    32	# performance profiling.
    33	warnings.simplefilter('ignore', NonBLASDotWarning)
    34	
    35	
    36	def _assert_all_finite(X, allow_nan=False):
    37	    """Like assert_all_finite, but only for ndarray."""
    38	    # validation is also imported in extmath
    39	    from .extmath import _safe_accumulator_op
    40	
    41	    if _get_config()['assume_finite']:
    42	        return
    43	    X = np.asanyarray(X)
    44	    # First try an O(n) time, O(1) space solution for the common case that
    45	    # everything is finite; fall back to O(n) space np.isfinite to prevent
    46	    # false positives from overflow in sum method. The sum is also calculated
    47	    # safely to reduce dtype induced overflows.
    48	    is_float = X.dtype.kind in 'fc'
    49	    if is_float and (np.isfinite(_safe_accumulator_op(np.sum, X))):
    50	        pass
    51	    elif is_float:
    52	        msg_err = "Input contains {} or a value too large for {!r}."
    53	        if (allow_nan and np.isinf(X).any() or
    54	                not allow_nan and not np.isfinite(X).all()):
    55	            type_err = 'infinity' if allow_nan else 'NaN, infinity'
    56	            raise ValueError(msg_err.format(type_err, X.dtype))
    57	    # for object dtype data, we only check for NaNs (GH-13254)
    58	    elif X.dtype == np.dtype('object') and not allow_nan:
    59	        if _object_dtype_isnan(X).any():
    60	            raise ValueError("Input contains NaN")
    61	
    62	
    63	def assert_all_finite(X, allow_nan=False):
    64	    """Throw a ValueError if X contains NaN or infinity.
    65	
    66	    Parameters
    67	    ----------
    68	    X : array or sparse matrix
    69	
    70	    allow_nan : bool
    71	    """
    72	    _assert_all_finite(X.data if sp.issparse(X) else X, allow_nan)
    73	
    74	
    75	def as_float_array(X, copy=True, force_all_finite=True):
    76	    """Converts an array-like to an array of floats.
    77	
    78	    The new dtype will be np.float32 or np.float64, depending on the original
    79	    type. The function can create a copy or modify the argument depending
    80	    on the argument copy.
    81	
    82	    Parameters
    83	    ----------
    84	    X : {array-like, sparse matrix}
    85	
    86	    copy : bool, optional
    87	        If True, a copy of X will be created. If False, a copy may still be
    88	        returned if X's dtype is not a floating point type.
    89	
    90	    force_all_finite : boolean or 'allow-nan', (default=True)
    91	        Whether to raise an error on np.inf and np.nan in X. The possibilities
    92	        are:
    93	
    94	        - True: Force all values of X to be finite.
    95	        - False: accept both np.inf and np.nan in X.
    96	        - 'allow-nan': accept only np.nan values in X. Values cannot be
    97	          infinite.
    98	
    99	        .. versionadded:: 0.20
   100	           ``force_all_finite`` accepts the string ``'allow-nan'``.
```

---

## STEP 6

### RESPONSE
```
Let's continue looking for the `check_scalar` function in the validation.py file:
```

### ACTION
```
grep -n "def check_scalar" /testbed/sklearn/utils/validation.py
```

### OBSERVATION
```
944:def check_scalar(x, name, target_type, min_val=None, max_val=None):
```

---

## STEP 7

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 944 980
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/validation.py:
   944	def check_scalar(x, name, target_type, min_val=None, max_val=None):
   945	    """Validate scalar parameters type and value.
   946	
   947	    Parameters
   948	    ----------
   949	    x : object
   950	        The scalar parameter to validate.
   951	
   952	    name : str
   953	        The name of the parameter to be printed in error messages.
   954	
   955	    target_type : type or tuple
   956	        Acceptable data types for the parameter.
   957	
   958	    min_val : float or int, optional (default=None)
   959	        The minimum valid value the parameter can take. If None (default) it
   960	        is implied that the parameter does not have a lower bound.
   961	
   962	    max_val : float or int, optional (default=None)
   963	        The maximum valid value the parameter can take. If None (default) it
   964	        is implied that the parameter does not have an upper bound.
   965	
   966	    Raises
   967	    -------
   968	    TypeError
   969	        If the parameter's type does not match the desired type.
   970	
   971	    ValueError
   972	        If the parameter's value violates the given bounds.
   973	    """
   974	
   975	    if not isinstance(x, target_type):
   976	        raise TypeError('`{}` must be an instance of {}, not {}.'
   977	                        .format(name, target_type, type(x)))
   978	
   979	    if min_val is not None and x < min_val:
   980	        raise ValueError('`{}`= {}, must be >= {}.'.format(name, x, min_val))
```

---

## STEP 8

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 980 985
```

### OBSERVATION
```
Invalid `view_range`: [980, 985]. Its second element `985` should be smaller than the number of lines in the file: `984`
```

---

## STEP 9

### ACTION
```
str_replace_editor view /testbed/sklearn/utils/validation.py --view_range 980 984
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sklearn/utils/validation.py:
   980	        raise ValueError('`{}`= {}, must be >= {}.'.format(name, x, min_val))
   981	
   982	    if max_val is not None and x > max_val:
   983	        raise ValueError('`{}`= {}, must be <= {}.'.format(name, x, max_val))
   984
```

---

## STEP 10

### RESPONSE
```
Now I understand the issue. The `check_scalar` function in `validation.py` is strictly checking the type of parameters using `isinstance(x, target_type)`. This is causing problems in GridSearch when parameters like `tol` and `n_components` are passed with types like `numpy.int64` instead of Python's built-in `int`.

Based on the PR description, we need to modify the `check_scalar` function to be more flexible with numeric types, especially when using GridSearch. The PR suggests creating a more general parameter checking tool that can handle various types of constraints.

Let's look at the example in the PR description to understand the issue better:

```python
params = {'nca__tol': [0.1, 0.5, 1],
          'nca__n_components': np.arange(1, 10)}
```

Here, `1` is an integer but `tol` expects a float, and `np.arange(1, 10)` produces `np.int64` values but `n_components` expects a Python `int`.

The necessary change would be to modify the `check_scalar` function in `/testbed/sklearn/utils/validation.py` to be more flexible with numeric types, allowing for type conversion when appropriate.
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

## STEP 11

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sklearn/neighbors/nca.py b/sklearn/neighbors/nca.py
--- a/sklearn/neighbors/nca.py
+++ b/sklearn/neighbors/nca.py
@@ -13,6 +13,7 @@
 import numpy as np
 import sys
 import time
+import numbers
 from scipy.optimize import minimize
 from ..utils.extmath import softmax
 from ..metrics import pairwise_distances
@@ -299,7 +300,8 @@ def _validate_params(self, X, y):
 
         # Check the preferred dimensionality of the projected space
         if self.n_components is not None:
-            check_scalar(self.n_components, 'n_components', int, 1)
+            check_scalar(
+                self.n_components, 'n_components', numbers.Integral, 1)
 
             if self.n_components > X.shape[1]:
                 raise ValueError('The preferred dimensionality of the '
@@ -318,9 +320,9 @@ def _validate_params(self, X, y):
                                  .format(X.shape[1],
                                          self.components_.shape[1]))
 
-        check_scalar(self.max_iter, 'max_iter', int, 1)
-        check_scalar(self.tol, 'tol', float, 0.)
-        check_scalar(self.verbose, 'verbose', int, 0)
+        check_scalar(self.max_iter, 'max_iter', numbers.Integral, 1)
+        check_scalar(self.tol, 'tol', numbers.Real, 0.)
+        check_scalar(self.verbose, 'verbose', numbers.Integral, 0)
 
         if self.callback is not None:
             if not callable(self.callback):

```

