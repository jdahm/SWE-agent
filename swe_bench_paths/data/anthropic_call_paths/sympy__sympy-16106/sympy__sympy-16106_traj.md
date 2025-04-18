# TRAJECTORY ANALYSIS

## Instance ID: sympy__sympy-16106

## Problem Statement
```
mathml printer for IndexedBase required
Writing an `Indexed` object to MathML fails with a `TypeError` exception: `TypeError: 'Indexed' object is not iterable`:

```
In [340]: sympy.__version__
Out[340]: '1.0.1.dev'

In [341]: from sympy.abc import (a, b)

In [342]: sympy.printing.mathml(sympy.IndexedBase(a)[b])
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-342-b32e493b70d3> in <module>()
----> 1 sympy.printing.mathml(sympy.IndexedBase(a)[b])

/dev/shm/gerrit/venv/stable-3.5/lib/python3.5/site-packages/sympy/printing/mathml.py in mathml(expr, **settings)
    442 def mathml(expr, **settings):
    443     """Returns the MathML representation of expr"""
--> 444     return MathMLPrinter(settings).doprint(expr)
    445 
    446 

/dev/shm/gerrit/venv/stable-3.5/lib/python3.5/site-packages/sympy/printing/mathml.py in doprint(self, expr)
     36         Prints the expression as MathML.
     37         """
---> 38         mathML = Printer._print(self, expr)
     39         unistr = mathML.toxml()
     40         xmlbstr = unistr.encode('ascii', 'xmlcharrefreplace')

/dev/shm/gerrit/venv/stable-3.5/lib/python3.5/site-packages/sympy/printing/printer.py in _print(self, expr, *args, **kwargs)
    255                 printmethod = '_print_' + cls.__name__
    256                 if hasattr(self, printmethod):
--> 257                     return getattr(self, printmethod)(expr, *args, **kwargs)
    258             # Unknown object, fall back to the emptyPrinter.
    259             return self.emptyPrinter(expr)

/dev/shm/gerrit/venv/stable-3.5/lib/python3.5/site-packages/sympy/printing/mathml.py in _print_Basic(self, e)
    356     def _print_Basic(self, e):
    357         x = self.dom.createElement(self.mathml_tag(e))
--> 358         for arg in e:
    359             x.appendChild(self._print(arg))
    360         return x

TypeError: 'Indexed' object is not iterable
```

It also fails for more complex expressions where at least one element is Indexed.

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to understand the codebase better.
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
/testbed/.ci/parse_durations_log.py
/testbed/bin/ask_update.py
/testbed/bin/authors_update.py
/testbed/bin/coverage_doctest.py
/testbed/bin/coverage_report.py
/testbed/bin/generate_module_list.py
/testbed/bin/generate_test_list.py
/testbed/bin/get_sympy.py
/testbed/bin/mailmap_update.py
/testbed/bin/sympy_time.py
/testbed/bin/sympy_time_cache.py
/testbed/bin/test_executable.py
/testbed/bin/test_external_imports.py
/testbed/bin/test_import.py
/testbed/bin/test_setup.py
/testbed/conftest.py
/testbed/doc/api/conf.py
/testbed/doc/ext/docscrape.py
/testbed/doc/ext/docscrape_sphinx.py
/testbed/doc/ext/numpydoc.py
/testbed/doc/ext/sympylive.py
/testbed/doc/generate_logos.py
/testbed/doc/src/conf.py
/testbed/examples/advanced/autowrap_integrators.py
/testbed/examples/advanced/autowrap_ufuncify.py
/testbed/examples/advanced/curvilinear_coordinates.py
/testbed/examples/advanced/dense_coding_example.py
/testbed/examples/advanced/fem.py
/testbed/examples/advanced/gibbs_phenomenon.py
/testbed/examples/advanced/grover_example.py
/testbed/examples/advanced/hydrogen.py
/testbed/examples/advanced/pidigits.py
/testbed/examples/advanced/pyglet_plotting.py
/testbed/examples/advanced/qft.py
/testbed/examples/advanced/relativity.py
/testbed/examples/all.py
/testbed/examples/beginner/basic.py
/testbed/examples/beginner/differentiation.py
/testbed/examples/beginner/expansion.py
/testbed/examples/beginner/functions.py
/testbed/examples/beginner/limits_examples.py
/testbed/examples/beginner/plot_examples.py
/testbed/examples/beginner/plotting_nice_plot.py
/testbed/examples/beginner/precision.py
/testbed/examples/beginner/print_pretty.py
/testbed/examples/beginner/series.py
/testbed/examples/beginner/substitution.py
/testbed/examples/intermediate/coupled_cluster.py
/testbed/examples/intermediate/differential_equations.py
/testbed/examples/intermediate/infinite_1d_box.py
/testbed/examples/intermediate/mplot2d.py
/testbed/examples/intermediate/mplot3d.py
/testbed/examples/intermediate/partial_differential_eqs.py
/testbed/examples/intermediate/print_gtk.py
/testbed/examples/intermediate/sample.py
/testbed/examples/intermediate/trees.py
/testbed/examples/intermediate/vandermonde.py
/testbed/isympy.py
/testbed/release/fabfile.py
/testbed/setup.py
/testbed/setupegg.py
/testbed/sympy/__init__.py
/testbed/sympy/abc.py
/testbed/sympy/algebras/__init__.py
/testbed/sympy/algebras/quaternion.py
/testbed/sympy/algebras/tests/__init__.py
/testbed/sympy/algebras/tests/test_quaternion.py
/testbed/sympy/assumptions/__init__.py
/testbed/sympy/assumptions/ask.py
/testbed/sympy/assumptions/ask_generated.py
/testbed/sympy/assumptions/assume.py
/testbed/sympy/assumptions/handlers/__init__.py
/testbed/sympy/assumptions/handlers/calculus.py
/testbed/sympy/assumptions/handlers/common.py
/testbed/sympy/assumptions/handlers/matrices.py
/testbed/sympy/assumptions/handlers/ntheory.py
/testbed/sympy/assumptions/handlers/order.py
/testbed/sympy/assumptions/handlers/sets.py
/testbed/sympy/assumptions/refine.py
/testbed/sympy/assumptions/satask.py
/testbed/sympy/assumptions/sathandlers.py
/testbed/sympy/assumptions/tests/__init__.py
/testbed/sympy/assumptions/tests/test_assumptions_2.py
/testbed/sympy/assumptions/tests/test_context.py
/testbed/sympy/assumptions/tests/test_matrices.py
/testbed/sympy/assumptions/tests/test_query.py
/testbed/sympy/assumptions/tests/test_refine.py
/testbed/sympy/assumptions/tests/test_satask.py
/testbed/sympy/assumptions/tests/test_sathandlers.py
/testbed/sympy/benchmarks/__init__.py
/testbed/sympy/benchmarks/bench_discrete_log.py
/testbed/sympy/benchmarks/bench_meijerint.py
/testbed/sympy/benchmarks/bench_symbench.py
/testbed/sympy/calculus/__init__.py
/testbed/sympy/calculus/euler.py
/testbed/sympy/calculus/finite_diff.py
/testbed/sympy/calculus/singularities.py
/testbed/sympy/calculus/tests/__init__.py
/testbed/sympy/calculus/tests/test_euler.py
/testbed/sympy/calculus/tests/test_finite_diff.py
/testbed/sympy/calculus/tests/test_singularities.py
/testbed/sympy/calculus/tests/test_util.py
/testbed/sympy/calculus/util.py
/testbed/sympy/categories/__init__.py
/testbed/sympy/categories/baseclasses.py
/testbed/sympy/categories/diagram_drawing.py
/testbed/sympy/categories/tests/__init__.py
/testbed/sympy/categories/tests/test_baseclasses.py
/testbed/sympy/categories/tests/test_drawing.py
/testbed/sympy/codegen/__init__.py
/testbed/sympy/codegen/algorithms.py
/testbed/sympy/codegen/approximations.py
/testbed/sympy/codegen/array_utils.py
/testbed/sympy/codegen/ast.py
/testbed/sympy/codegen/cfunctions.py
/testbed/sympy/codegen/cnodes.py
/testbed/sympy/codegen/cutils.py
/testbed/sympy/codegen/cxxnodes.py
/testbed/sympy/codegen/fnodes.py
/testbed/sympy/codegen/futils.py
/testbed/sympy/codegen/pyutils.py
/testbed/sympy/codegen/rewriting.py
/testbed/sympy/codegen/tests/__init__.py
/testbed/sympy/codegen/tests/test_algorithms.py
/testbed/sympy/codegen/tests/test_applications.py
/testbed/sympy/codegen/tests/test_approximations.py
/testbed/sympy/codegen/tests/test_array_utils.py
/testbed/sympy/codegen/tests/test_ast.py
/testbed/sympy/codegen/tests/test_cfunctions.py
/testbed/sympy/codegen/tests/test_cnodes.py
/testbed/sympy/codegen/tests/test_cxxnodes.py
/testbed/sympy/codegen/tests/test_fnodes.py
/testbed/sympy/codegen/tests/test_rewriting.py
/testbed/sympy/combinatorics/__init__.py
/testbed/sympy/combinatorics/coset_table.py
/testbed/sympy/combinatorics/fp_groups.py
/testbed/sympy/combinatorics/free_groups.py
/testbed/sympy/combinatorics/generators.py
/testbed/sympy/combinatorics/graycode.py
/testbed/sympy/combinatorics/group_constructs.py
/testbed/sympy/combinatorics/homomorphisms.py
/testbed/sympy/combinatorics/named_groups.py
/testbed/sympy/combinatorics/partitions.py
/testbed/sympy/combinatorics/perm_groups.py
/testbed/sympy/combinatorics/permutations.py
/testbed/sympy/combinatorics/polyhedron.py
/testbed/sympy/combinatorics/prufer.py
/testbed/sympy/combinatorics/rewritingsystem.py
/testbed/sympy/combinatorics/rewritingsystem_fsm.py
/testbed/sympy/combinatorics/subsets.py
/testbed/sympy/combinatorics/tensor_can.py
/testbed/sympy/combinatorics/tests/__init__.py
/testbed/sympy/combinatorics/tests/test_coset_table.py
/testbed/sympy/combinatorics/tests/test_fp_groups.py
/testbed/sympy/combinatorics/tests/test_free_groups.py
/testbed/sympy/combinatorics/tests/test_generators.py
/testbed/sympy/combinatorics/tests/test_graycode.py
/testbed/sympy/combinatorics/tests/test_group_constructs.py
/testbed/sympy/combinatorics/tests/test_homomorphisms.py
/testbed/sympy/combinatorics/tests/test_named_groups.py
/testbed/sympy/combinatorics/tests/test_partitions.py
/testbed/sympy/combinatorics/tests/test_perm_groups.py
/testbed/sympy/combinatorics/tests/test_permutations.py
/testbed/sympy/combinatorics/tests/test_polyhedron.py
/testbed/sympy/combinatorics/tests/test_prufer.py
/testbed/sympy/combinatorics/tests/test_rewriting.py
/testbed/sympy/combinatorics/tests/test_subsets.py
/testbed/sympy/combinatorics/tests/test_tensor_can.py
/testbed/sympy/combinatorics/tests/test_testutil.py
/testbed/sympy/combinatorics/tests/test_util.py
/testbed/sympy/combinatorics/testutil.py
/testbed/sympy/combinatorics/util.py
/testbed/sympy/concrete/__init__.py
/testbed/sympy/concrete/delta.py
/testbed/sympy/concrete/expr_with_intlimits.py
/testbed/sympy/concrete/expr_with_limits.py
/testbed/sympy/concrete/gosper.py
/testbed/sympy/concrete/guess.py
/testbed/sympy/concrete/products.py
/testbed/sympy/concrete/summations.py
/testbed/sympy/concrete/tests/__init__.py
/testbed/sympy/concrete/tests/test_delta.py
/testbed/sympy/concrete/tests/test_gosper.py
/testbed/sympy/concrete/tests/test_guess.py
/testbed/sympy/concrete/tests/test_products.py
/testbed/sympy/concrete/tests/test_sums_products.py
/testbed/sympy/conftest.py
/testbed/sympy/core/__init__.py
/testbed/sympy/core/add.py
/testbed/sympy/core/alphabets.py
/testbed/sympy/core/assumptions.py
/testbed/sympy/core/backend.py
/testbed/sympy/core/basic.py
/testbed/sympy/core/benchmarks/__init__.py
/testbed/sympy/core/benchmarks/bench_arit.py
/testbed/sympy/core/benchmarks/bench_assumptions.py
/testbed/sympy/core/benchmarks/bench_basic.py
/testbed/sympy/core/benchmarks/bench_expand.py
/testbed/sympy/core/benchmarks/bench_numbers.py
/testbed/sympy/core/benchmarks/bench_sympify.py
/testbed/sympy/core/cache.py
/testbed/sympy/core/compatibility.py
/testbed/sympy/core/containers.py
/testbed/sympy/core/core.py
/testbed/sympy/core/coreerrors.py
/testbed/sympy/core/decorators.py
/testbed/sympy/core/evalf.py
/testbed/sympy/core/evaluate.py
/testbed/sympy/core/expr.py
/testbed/sympy/core/exprtools.py
/testbed/sympy/core/facts.py
/testbed/sympy/core/function.py
/testbed/sympy/core/logic.py
/testbed/sympy/core/mod.py
/testbed/sympy/core/mul.py
/testbed/sympy/core/multidimensional.py
/testbed/sympy/core/numbers.py
/testbed/sympy/core/operations.py
/testbed/sympy/core/power.py
/testbed/sympy/core/relational.py
/testbed/sympy/core/rules.py
/testbed/sympy/core/singleton.py
/testbed/sympy/core/symbol.py
/testbed/sympy/core/sympify.py
/testbed/sympy/core/tests/__init__.py
/testbed/sympy/core/tests/test_args.py
/testbed/sympy/core/tests/test_arit.py
/testbed/sympy/core/tests/test_assumptions.py
/testbed/sympy/core/tests/test_basic.py
/testbed/sympy/core/tests/test_cache.py
/testbed/sympy/core/tests/test_compatibility.py
/testbed/sympy/core/tests/test_complex.py
/testbed/sympy/core/tests/test_constructor_postprocessor.py
/testbed/sympy/core/tests/test_containers.py
/testbed/sympy/core/tests/test_count_ops.py
/testbed/sympy/core/tests/test_diff.py
/testbed/sympy/core/tests/test_equal.py
/testbed/sympy/core/tests/test_eval.py
/testbed/sympy/core/tests/test_evalf.py
/testbed/sympy/core/tests/test_evaluate.py
/testbed/sympy/core/tests/test_expand.py
/testbed/sympy/core/tests/test_expr.py
/testbed/sympy/core/tests/test_exprtools.py
/testbed/sympy/core/tests/test_facts.py
/testbed/sympy/core/tests/test_function.py
/testbed/sympy/core/tests/test_logic.py
/testbed/sympy/core/tests/test_match.py
/testbed/sympy/core/tests/test_noncommutative.py
/testbed/sympy/core/tests/test_numbers.py
/testbed/sympy/core/tests/test_operations.py
/testbed/sympy/core/tests/test_power.py
/testbed/sympy/core/tests/test_priority.py
/testbed/sympy/core/tests/test_relational.py
/testbed/sympy/core/tests/test_rules.py
/testbed/sympy/core/tests/test_singleton.py
/testbed/sympy/core/tests/test_subs.py
/testbed/sympy/core/tests/test_symbol.py
/testbed/sympy/core/tests/test_sympify.py
/testbed/sympy/core/tests/test_trace.py
/testbed/sympy/core/tests/test_truediv.py
/testbed/sympy/core/tests/test_var.py
/testbed/sympy/core/trace.py
/testbed/sympy/crypto/__init__.py
/testbed/sympy/crypto/crypto.py
/testbed/sympy/crypto/tests/__init__.py
/testbed/sympy/crypto/tests/test_crypto.py
/testbed/sympy/deprecated/__init__.py
/testbed/sympy/deprecated/class_registry.py
/testbed/sympy/deprecated/tests/__init__.py
/testbed/sympy/deprecated/tests/test_class_registry.py
/testbed/sympy/diffgeom/__init__.py
/testbed/sympy/diffgeom/diffgeom.py
/testbed/sympy/diffgeom/rn.py
/testbed/sympy/diffgeom/tests/__init__.py
/testbed/sympy/diffgeom/tests/test_class_structure.py
/testbed/sympy/diffgeom/tests/test_diffgeom.py
/testbed/sympy/diffgeom/tests/test_function_diffgeom_book.py
/testbed/sympy/diffgeom/tests/test_hyperbolic_space.py
/testbed/sympy/discrete/__init__.py
/testbed/sympy/discrete/convolutions.py
/testbed/sympy/discrete/recurrences.py
/testbed/sympy/discrete/tests/__init__.py
/testbed/sympy/discrete/tests/test_convolutions.py
/testbed/sympy/discrete/tests/test_recurrences.py
/testbed/sympy/discrete/tests/test_transforms.py
/testbed/sympy/discrete/transforms.py
/testbed/sympy/external/__init__.py
/testbed/sympy/external/importtools.py
/testbed/sympy/external/tests/__init__.py
/testbed/sympy/external/tests/test_autowrap.py
/testbed/sympy/external/tests/test_codegen.py
/testbed/sympy/external/tests/test_importtools.py
/testbed/sympy/external/tests/test_numpy.py
/testbed/sympy/external/tests/test_sage.py
/testbed/sympy/external/tests/test_scipy.py
/testbed/sympy/functions/__init__.py
/testbed/sympy/functions/combinatorial/__init__.py
/testbed/sympy/functions/combinatorial/factorials.py
/testbed/sympy/functions/combinatorial/numbers.py
/testbed/sympy/functions/combinatorial/tests/__init__.py
/testbed/sympy/functions/combinatorial/tests/test_comb_factorials.py
/testbed/sympy/functions/combinatorial/tests/test_comb_numbers.py
/testbed/sympy/functions/elementary/__init__.py
/testbed/sympy/functions/elementary/benchmarks/__init__.py
/testbed/sympy/functions/elementary/benchmarks/bench_exp.py
/testbed/sympy/functions/elementary/complexes.py
/testbed/sympy/functions/elementary/exponential.py
/testbed/sympy/functions/elementary/hyperbolic.py
/testbed/sympy/functions/elementary/integers.py
/testbed/sympy/functions/elementary/miscellaneous.py
/testbed/sympy/functions/elementary/piecewise.py
/testbed/sympy/functions/elementary/tests/__init__.py
/testbed/sympy/functions/elementary/tests/test_complexes.py
/testbed/sympy/functions/elementary/tests/test_exponential.py
/testbed/sympy/functions/elementary/tests/test_hyperbolic.py
/testbed/sympy/functions/elementary/tests/test_integers.py
/testbed/sympy/functions/elementary/tests/test_interface.py
/testbed/sympy/functions/elementary/tests/test_miscellaneous.py
/testbed/sympy/functions/elementary/tests/test_piecewise.py
/testbed/sympy/functions/elementary/tests/test_trigonometric.py
/testbed/sympy/functions/elementary/trigonometric.py
/testbed/sympy/functions/special/__init__.py
/testbed/sympy/functions/special/benchmarks/__init__.py
/testbed/sympy/functions/special/benchmarks/bench_special.py
/testbed/sympy/functions/special/bessel.py
/testbed/sympy/functions/special/beta_functions.py
/testbed/sympy/functions/special/bsplines.py
/testbed/sympy/functions/special/delta_functions.py
/testbed/sympy/functions/special/elliptic_integrals.py
/testbed/sympy/functions/special/error_functions.py
/testbed/sympy/functions/special/gamma_functions.py
/testbed/sympy/functions/special/hyper.py
/testbed/sympy/functions/special/mathieu_functions.py
/testbed/sympy/functions/special/polynomials.py
/testbed/sympy/functions/special/singularity_functions.py
/testbed/sympy/functions/special/spherical_harmonics.py
/testbed/sympy/functions/special/tensor_functions.py
/testbed/sympy/functions/special/tests/__init__.py
/testbed/sympy/functions/special/tests/test_bessel.py
/testbed/sympy/functions/special/tests/test_beta_functions.py
/testbed/sympy/functions/special/tests/test_bsplines.py
/testbed/sympy/functions/special/tests/test_delta_functions.py
/testbed/sympy/functions/special/tests/test_elliptic_integrals.py
/testbed/sympy/functions/special/tests/test_error_functions.py
/testbed/sympy/functions/special/tests/test_gamma_functions.py
/testbed/sympy/functions/special/tests/test_hyper.py
/testbed/sympy/functions/special/tests/test_mathieu.py
/testbed/sympy/functions/special/tests/test_singularity_functions.py
/testbed/sympy/functions/special/tests/test_spec_polynomials.py
/testbed/sympy/functions/special/tests/test_spherical_harmonics.py
/testbed/sympy/functions/special/tests/test_tensor_functions.py
/testbed/sympy/functions/special/tests/test_zeta_functions.py
/testbed/sympy/functions/special/zeta_functions.py
/testbed/sympy/galgebra.py
/testbed/sympy/geometry/__init__.py
/testbed/sympy/geometry/curve.py
/testbed/sympy/geometry/ellipse.py
/testbed/sympy/geometry/entity.py
/testbed/sympy/geometry/exceptions.py
/testbed/sympy/geometry/line.py
/testbed/sympy/geometry/parabola.py
/testbed/sympy/geometry/plane.py
/testbed/sympy/geometry/point.py
/testbed/sympy/geometry/polygon.py
/testbed/sympy/geometry/tests/__init__.py
/testbed/sympy/geometry/tests/test_curve.py
/testbed/sympy/geometry/tests/test_ellipse.py
/testbed/sympy/geometry/tests/test_entity.py
/testbed/sympy/geometry/tests/test_geometrysets.py
/testbed/sympy/geometry/tests/test_line.py
/testbed/sympy/geometry/tests/test_parabola.py
/testbed/sympy/geometry/tests/test_plane.py
/testbed/sympy/geometry/tests/test_point.py
/testbed/sympy/geometry/tests/test_polygon.py
/testbed/sympy/geometry/tests/test_util.py
/testbed/sympy/geometry/util.py
/testbed/sympy/holonomic/__init__.py
/testbed/sympy/holonomic/holonomic.py
/testbed/sympy/holonomic/holonomicerrors.py
/testbed/sympy/holonomic/linearsolver.py
/testbed/sympy/holonomic/numerical.py
/testbed/sympy/holonomic/recurrence.py
/testbed/sympy/holonomic/tests/__init__.py
/testbed/sympy/holonomic/tests/test_holonomic.py
/testbed/sympy/holonomic/tests/test_recurrence.py
/testbed/sympy/integrals/__init__.py
/testbed/sympy/integrals/benchmarks/__init__.py
/testbed/sympy/integrals/benchmarks/bench_integrate.py
/testbed/sympy/integrals/benchmarks/bench_trigintegrate.py
/testbed/sympy/integrals/deltafunctions.py
/testbed/sympy/integrals/heurisch.py
/testbed/sympy/integrals/integrals.py
/testbed/sympy/integrals/intpoly.py
/testbed/sympy/integrals/manualintegrate.py
/testbed/sympy/integrals/meijerint.py
/testbed/sympy/integrals/meijerint_doc.py
/testbed/sympy/integrals/prde.py
/testbed/sympy/integrals/quadrature.py
/testbed/sympy/integrals/rationaltools.py
/testbed/sympy/integrals/rde.py
/testbed/sympy/integrals/risch.py
/testbed/sympy/integrals/rubi/__init__.py
/testbed/sympy/integrals/rubi/constraints.py
/testbed/sympy/integrals/rubi/parsetools/__init__.py
/testbed/sympy/integrals/rubi/parsetools/generate_rules.py
/testbed/sympy/integrals/rubi/parsetools/generate_tests.py
/testbed/sympy/integrals/rubi/parsetools/parse.py
/testbed/sympy/integrals/rubi/parsetools/tests/__init__.py
/testbed/sympy/integrals/rubi/parsetools/tests/test_parse.py
/testbed/sympy/integrals/rubi/rubi.py
/testbed/sympy/integrals/rubi/rubi_tests/__init__.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/__init__.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_1_2.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_1_3.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_1_4.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_exponential.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_hyperbolic_sine.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_inverse_hyperbolic_sine.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_inverse_sine.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_logarithms.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_miscellaneous_algebra.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_secant.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_sine.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_special_functions.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_tangent.py
/testbed/sympy/integrals/rubi/rubi_tests/tests/test_trinomials.py
/testbed/sympy/integrals/rubi/rules/__init__.py
/testbed/sympy/integrals/rubi/rules/binomial_products.py
/testbed/sympy/integrals/rubi/rules/exponential.py
/testbed/sympy/integrals/rubi/rules/hyperbolic.py
/testbed/sympy/integrals/rubi/rules/integrand_simplification.py
/testbed/sympy/integrals/rubi/rules/inverse_hyperbolic.py
/testbed/sympy/integrals/rubi/rules/inverse_trig.py
/testbed/sympy/integrals/rubi/rules/linear_products.py
/testbed/sympy/integrals/rubi/rules/logarithms.py
/testbed/sympy/integrals/rubi/rules/miscellaneous_algebraic.py
/testbed/sympy/integrals/rubi/rules/miscellaneous_integration.py
/testbed/sympy/integrals/rubi/rules/miscellaneous_trig.py
/testbed/sympy/integrals/rubi/rules/piecewise_linear.py
/testbed/sympy/integrals/rubi/rules/quadratic_products.py
/testbed/sympy/integrals/rubi/rules/secant.py
/testbed/sympy/integrals/rubi/rules/sine.py
/testbed/sympy/integrals/rubi/rules/special_functions.py
/testbed/sympy/integrals/rubi/rules/tangent.py
/testbed/sympy/integrals/rubi/rules/trinomial_products.py
/testbed/sympy/integrals/rubi/symbol.py
/testbed/sympy/integrals/rubi/tests/__init__.py
/testbed/sympy/integrals/rubi/tests/test_rubi_integrate.py
/testbed/sympy/integrals/rubi/tests/test_utility_function.py
/testbed/sympy/integrals/rubi/utility_function.py
/testbed/sympy/integrals/singularityfunctions.py
/testbed/sympy/integrals/tests/__init__.py
/testbed/sympy/integrals/tests/test_deltafunctions.py
/testbed/sympy/integrals/tests/test_failing_integrals.py
/testbed/sympy/integrals/tests/test_heurisch.py
/testbed/sympy/integrals/tests/test_integrals.py
/testbed/sympy/integrals/tests/test_intpoly.py
/testbed/sympy/integrals/tests/test_lineintegrals.py
/testbed/sympy/integrals/tests/test_manual.py
/testbed/sympy/integrals/tests/test_meijerint.py
/testbed/sympy/integrals/tests/test_prde.py
/testbed/sympy/integrals/tests/test_quadrature.py
/testbed/sympy/integrals/tests/test_rationaltools.py
/testbed/sympy/integrals/tests/test_rde.py
/testbed/sympy/integrals/tests/test_risch.py
/testbed/sympy/integrals/tests/test_singularityfunctions.py
/testbed/sympy/integrals/tests/test_transforms.py
/testbed/sympy/integrals/tests/test_trigonometry.py
/testbed/sympy/integrals/transforms.py
/testbed/sympy/integrals/trigonometry.py
/testbed/sympy/interactive/__init__.py
/testbed/sympy/interactive/ipythonprinting.py
/testbed/sympy/interactive/printing.py
/testbed/sympy/interactive/session.py
/testbed/sympy/interactive/tests/__init__.py
/testbed/sympy/interactive/tests/test_interactive.py
/testbed/sympy/interactive/tests/test_ipython.py
/testbed/sympy/interactive/tests/test_ipythonprinting.py
/testbed/sympy/liealgebras/__init__.py
/testbed/sympy/liealgebras/cartan_matrix.py
/testbed/sympy/liealgebras/cartan_type.py
/testbed/sympy/liealgebras/dynkin_diagram.py
/testbed/sympy/liealgebras/root_system.py
/testbed/sympy/liealgebras/tests/__init__.py
/testbed/sympy/liealgebras/tests/test_cartan_matrix.py
/testbed/sympy/liealgebras/tests/test_cartan_type.py
/testbed/sympy/liealgebras/tests/test_dynkin_diagram.py
/testbed/sympy/liealgebras/tests/test_root_system.py
/testbed/sympy/liealgebras/tests/test_type_A.py
/testbed/sympy/liealgebras/tests/test_type_B.py
/testbed/sympy/liealgebras/tests/test_type_C.py
/testbed/sympy/liealgebras/tests/test_type_D.py
/testbed/sympy/liealgebras/tests/test_type_E.py
/testbed/sympy/liealgebras/tests/test_type_F.py
/testbed/sympy/liealgebras/tests/test_type_G.py
/testbed/sympy/liealgebras/tests/test_weyl_group.py
/testbed/sympy/liealgebras/type_a.py
/testbed/sympy/liealgebras/type_b.py
/testbed/sympy/liealgebras/type_c.py
/testbed/sympy/liealgebras/type_d.py
/testbed/sympy/liealgebras/type_e.py
/testbed/sympy/liealgebras/type_f.py
/testbed/sympy/liealgebras/type_g.py
/testbed/sympy/liealgebras/weyl_group.py
/testbed/sympy/logic/__init__.py
/testbed/sympy/logic/algorithms/__init__.py
/testbed/sympy/logic/algorithms/dpll.py
/testbed/sympy/logic/algorithms/dpll2.py
/testbed/sympy/logic/boolalg.py
/testbed/sympy/logic/inference.py
/testbed/sympy/logic/tests/__init__.py
/testbed/sympy/logic/tests/test_boolalg.py
/testbed/sympy/logic/tests/test_dimacs.py
/testbed/sympy/logic/tests/test_inference.py
/testbed/sympy/logic/utilities/__init__.py
/testbed/sympy/logic/utilities/dimacs.py
/testbed/sympy/matrices/__init__.py
/testbed/sympy/matrices/benchmarks/__init__.py
/testbed/sympy/matrices/benchmarks/bench_matrix.py
/testbed/sympy/matrices/common.py
/testbed/sympy/matrices/dense.py
/testbed/sympy/matrices/densearith.py
/testbed/sympy/matrices/densesolve.py
/testbed/sympy/matrices/densetools.py
/testbed/sympy/matrices/expressions/__init__.py
/testbed/sympy/matrices/expressions/adjoint.py
/testbed/sympy/matrices/expressions/applyfunc.py
/testbed/sympy/matrices/expressions/blockmatrix.py
/testbed/sympy/matrices/expressions/determinant.py
/testbed/sympy/matrices/expressions/diagonal.py
/testbed/sympy/matrices/expressions/dotproduct.py
/testbed/sympy/matrices/expressions/factorizations.py
/testbed/sympy/matrices/expressions/fourier.py
/testbed/sympy/matrices/expressions/funcmatrix.py
/testbed/sympy/matrices/expressions/hadamard.py
/testbed/sympy/matrices/expressions/inverse.py
/testbed/sympy/matrices/expressions/kronecker.py
/testbed/sympy/matrices/expressions/matadd.py
/testbed/sympy/matrices/expressions/matexpr.py
/testbed/sympy/matrices/expressions/matmul.py
/testbed/sympy/matrices/expressions/matpow.py
/testbed/sympy/matrices/expressions/slice.py
/testbed/sympy/matrices/expressions/tests/__init__.py
/testbed/sympy/matrices/expressions/tests/test_adjoint.py
/testbed/sympy/matrices/expressions/tests/test_applyfunc.py
/testbed/sympy/matrices/expressions/tests/test_blockmatrix.py
/testbed/sympy/matrices/expressions/tests/test_derivatives.py
/testbed/sympy/matrices/expressions/tests/test_determinant.py
/testbed/sympy/matrices/expressions/tests/test_diagonal.py
/testbed/sympy/matrices/expressions/tests/test_dotproduct.py
/testbed/sympy/matrices/expressions/tests/test_factorizations.py
/testbed/sympy/matrices/expressions/tests/test_fourier.py
/testbed/sympy/matrices/expressions/tests/test_funcmatrix.py
/testbed/sympy/matrices/expressions/tests/test_hadamard.py
/testbed/sympy/matrices/expressions/tests/test_indexing.py
/testbed/sympy/matrices/expressions/tests/test_inverse.py
/testbed/sympy/matrices/expressions/tests/test_kronecker.py
/testbed/sympy/matrices/expressions/tests/test_matadd.py
/testbed/sympy/matrices/expressions/tests/test_matexpr.py
/testbed/sympy/matrices/expressions/tests/test_matmul.py
/testbed/sympy/matrices/expressions/tests/test_matpow.py
/testbed/sympy/matrices/expressions/tests/test_slice.py
/testbed/sympy/matrices/expressions/tests/test_trace.py
/testbed/sympy/matrices/expressions/tests/test_transpose.py
/testbed/sympy/matrices/expressions/trace.py
/testbed/sympy/matrices/expressions/transpose.py
/testbed/sympy/matrices/immutable.py
/testbed/sympy/matrices/matrices.py
/testbed/sympy/matrices/normalforms.py
/testbed/sympy/matrices/sparse.py
/testbed/sympy/matrices/sparsetools.py
/testbed/sympy/matrices/tests/__init__.py
/testbed/sympy/matrices/tests/test_commonmatrix.py
/testbed/sympy/matrices/tests/test_densearith.py
/testbed/sympy/matrices/tests/test_densesolve.py
/testbed/sympy/matrices/tests/test_densetools.py
/testbed/sympy/matrices/tests/test_immutable.py
/testbed/sympy/matrices/tests/test_interactions.py
/testbed/sympy/matrices/tests/test_matrices.py
/testbed/sympy/matrices/tests/test_normalforms.py
/testbed/sympy/matrices/tests/test_sparse.py
/testbed/sympy/matrices/tests/test_sparsetools.py
/testbed/sympy/multipledispatch/__init__.py
/testbed/sympy/multipledispatch/conflict.py
/testbed/sympy/multipledispatch/core.py
/testbed/sympy/multipledispatch/dispatcher.py
/testbed/sympy/multipledispatch/tests/__init__.py
/testbed/sympy/multipledispatch/tests/test_conflict.py
/testbed/sympy/multipledispatch/tests/test_core.py
/testbed/sympy/multipledispatch/tests/test_dispatcher.py
/testbed/sympy/multipledispatch/utils.py
/testbed/sympy/ntheory/__init__.py
/testbed/sympy/ntheory/bbp_pi.py
/testbed/sympy/ntheory/continued_fraction.py
/testbed/sympy/ntheory/egyptian_fraction.py
/testbed/sympy/ntheory/factor_.py
/testbed/sympy/ntheory/generate.py
/testbed/sympy/ntheory/modular.py
/testbed/sympy/ntheory/multinomial.py
/testbed/sympy/ntheory/partitions_.py
/testbed/sympy/ntheory/primetest.py
/testbed/sympy/ntheory/residue_ntheory.py
/testbed/sympy/ntheory/tests/__init__.py
/testbed/sympy/ntheory/tests/test_bbp_pi.py
/testbed/sympy/ntheory/tests/test_continued_fraction.py
/testbed/sympy/ntheory/tests/test_egyptian_fraction.py
/testbed/sympy/ntheory/tests/test_factor_.py
/testbed/sympy/ntheory/tests/test_generate.py
/testbed/sympy/ntheory/tests/test_modular.py
/testbed/sympy/ntheory/tests/test_multinomial.py
/testbed/sympy/ntheory/tests/test_partitions.py
/testbed/sympy/ntheory/tests/test_primetest.py
/testbed/sympy/ntheory/tests/test_residue.py
/testbed/sympy/parsing/__init__.py
/testbed/sympy/parsing/ast_parser.py
/testbed/sympy/parsing/autolev/__init__.py
/testbed/sympy/parsing/autolev/_antlr/__init__.py
/testbed/sympy/parsing/autolev/_antlr/autolevlexer.py
/testbed/sympy/parsing/autolev/_antlr/autolevlistener.py
/testbed/sympy/parsing/autolev/_antlr/autolevparser.py
/testbed/sympy/parsing/autolev/_listener_autolev_antlr.py
/testbed/sympy/parsing/autolev/_parse_autolev_antlr.py
/testbed/sympy/parsing/autolev/test-examples/__init__.py
/testbed/sympy/parsing/autolev/test-examples/pydy-example-repo/__init__.py
/testbed/sympy/parsing/autolev/test-examples/pydy-example-repo/chaos_pendulum.py
/testbed/sympy/parsing/autolev/test-examples/pydy-example-repo/double_pendulum.py
/testbed/sympy/parsing/autolev/test-examples/pydy-example-repo/mass_spring_damper.py
/testbed/sympy/parsing/autolev/test-examples/pydy-example-repo/non_min_pendulum.py
/testbed/sympy/parsing/autolev/test-examples/ruletest1.py
/testbed/sympy/parsing/autolev/test-examples/ruletest10.py
/testbed/sympy/parsing/autolev/test-examples/ruletest11.py
/testbed/sympy/parsing/autolev/test-examples/ruletest12.py
/testbed/sympy/parsing/autolev/test-examples/ruletest2.py
/testbed/sympy/parsing/autolev/test-examples/ruletest3.py
/testbed/sympy/parsing/autolev/test-examples/ruletest4.py
/testbed/sympy/parsing/autolev/test-examples/ruletest5.py
/testbed/sympy/parsing/autolev/test-examples/ruletest6.py
/testbed/sympy/parsing/autolev/test-examples/ruletest7.py
/testbed/sympy/parsing/autolev/test-examples/ruletest8.py
/testbed/sympy/parsing/autolev/test-examples/ruletest9.py
/testbed/sympy/parsing/latex/__init__.py
/testbed/sympy/parsing/latex/_antlr/__init__.py
/testbed/sympy/parsing/latex/_antlr/latexlexer.py
/testbed/sympy/parsing/latex/_antlr/latexparser.py
/testbed/sympy/parsing/latex/_build_latex_antlr.py
/testbed/sympy/parsing/latex/_parse_latex_antlr.py
/testbed/sympy/parsing/latex/errors.py
/testbed/sympy/parsing/mathematica.py
/testbed/sympy/parsing/maxima.py
/testbed/sympy/parsing/sympy_parser.py
/testbed/sympy/parsing/tests/__init__.py
/testbed/sympy/parsing/tests/test_autolev.py
/testbed/sympy/parsing/tests/test_implicit_multiplication_application.py
/testbed/sympy/parsing/tests/test_latex.py
/testbed/sympy/parsing/tests/test_latex_deps.py
/testbed/sympy/parsing/tests/test_mathematica.py
/testbed/sympy/parsing/tests/test_maxima.py
/testbed/sympy/parsing/tests/test_sympy_parser.py
/testbed/sympy/physics/__init__.py
/testbed/sympy/physics/continuum_mechanics/__init__.py
/testbed/sympy/physics/continuum_mechanics/beam.py
/testbed/sympy/physics/continuum_mechanics/tests/__init__.py
/testbed/sympy/physics/continuum_mechanics/tests/test_beam.py
/testbed/sympy/physics/gaussopt.py
/testbed/sympy/physics/hep/__init__.py
/testbed/sympy/physics/hep/gamma_matrices.py
/testbed/sympy/physics/hep/tests/__init__.py
/testbed/sympy/physics/hep/tests/test_gamma_matrices.py
/testbed/sympy/physics/hydrogen.py
/testbed/sympy/physics/matrices.py
/testbed/sympy/physics/mechanics/__init__.py
/testbed/sympy/physics/mechanics/body.py
/testbed/sympy/physics/mechanics/functions.py
/testbed/sympy/physics/mechanics/kane.py
/testbed/sympy/physics/mechanics/lagrange.py
/testbed/sympy/physics/mechanics/linearize.py
/testbed/sympy/physics/mechanics/models.py
/testbed/sympy/physics/mechanics/particle.py
/testbed/sympy/physics/mechanics/rigidbody.py
/testbed/sympy/physics/mechanics/system.py
/testbed/sympy/physics/mechanics/tests/__init__.py
/testbed/sympy/physics/mechanics/tests/test_body.py
/testbed/sympy/physics/mechanics/tests/test_functions.py
/testbed/sympy/physics/mechanics/tests/test_kane.py
/testbed/sympy/physics/mechanics/tests/test_kane2.py
/testbed/sympy/physics/mechanics/tests/test_kane3.py
/testbed/sympy/physics/mechanics/tests/test_lagrange.py
/testbed/sympy/physics/mechanics/tests/test_lagrange2.py
/testbed/sympy/physics/mechanics/tests/test_linearize.py
/testbed/sympy/physics/mechanics/tests/test_models.py
/testbed/sympy/physics/mechanics/tests/test_particle.py
/testbed/sympy/physics/mechanics/tests/test_rigidbody.py
/testbed/sympy/physics/mechanics/tests/test_system.py
/testbed/sympy/physics/optics/__init__.py
/testbed/sympy/physics/optics/gaussopt.py
/testbed/sympy/physics/optics/medium.py
/testbed/sympy/physics/optics/tests/__init__.py
/testbed/sympy/physics/optics/tests/test_gaussopt.py
/testbed/sympy/physics/optics/tests/test_medium.py
/testbed/sympy/physics/optics/tests/test_utils.py
/testbed/sympy/physics/optics/tests/test_waves.py
/testbed/sympy/physics/optics/utils.py
/testbed/sympy/physics/optics/waves.py
/testbed/sympy/physics/paulialgebra.py
/testbed/sympy/physics/pring.py
/testbed/sympy/physics/qho_1d.py
/testbed/sympy/physics/quantum/__init__.py
/testbed/sympy/physics/quantum/anticommutator.py
/testbed/sympy/physics/quantum/boson.py
/testbed/sympy/physics/quantum/cartesian.py
/testbed/sympy/physics/quantum/cg.py
/testbed/sympy/physics/quantum/circuitplot.py
/testbed/sympy/physics/quantum/circuitutils.py
/testbed/sympy/physics/quantum/commutator.py
/testbed/sympy/physics/quantum/constants.py
/testbed/sympy/physics/quantum/dagger.py
/testbed/sympy/physics/quantum/density.py
/testbed/sympy/physics/quantum/fermion.py
/testbed/sympy/physics/quantum/gate.py
/testbed/sympy/physics/quantum/grover.py
/testbed/sympy/physics/quantum/hilbert.py
/testbed/sympy/physics/quantum/identitysearch.py
/testbed/sympy/physics/quantum/innerproduct.py
/testbed/sympy/physics/quantum/matrixcache.py
/testbed/sympy/physics/quantum/matrixutils.py
/testbed/sympy/physics/quantum/operator.py
/testbed/sympy/physics/quantum/operatorordering.py
/testbed/sympy/physics/quantum/operatorset.py
/testbed/sympy/physics/quantum/pauli.py
/testbed/sympy/physics/quantum/piab.py
/testbed/sympy/physics/quantum/qapply.py
/testbed/sympy/physics/quantum/qasm.py
/testbed/sympy/physics/quantum/qexpr.py
/testbed/sympy/physics/quantum/qft.py
/testbed/sympy/physics/quantum/qubit.py
/testbed/sympy/physics/quantum/represent.py
/testbed/sympy/physics/quantum/sho1d.py
/testbed/sympy/physics/quantum/shor.py
/testbed/sympy/physics/quantum/spin.py
/testbed/sympy/physics/quantum/state.py
/testbed/sympy/physics/quantum/tensorproduct.py
/testbed/sympy/physics/quantum/tests/__init__.py
/testbed/sympy/physics/quantum/tests/test_anticommutator.py
/testbed/sympy/physics/quantum/tests/test_boson.py
/testbed/sympy/physics/quantum/tests/test_cartesian.py
/testbed/sympy/physics/quantum/tests/test_cg.py
/testbed/sympy/physics/quantum/tests/test_circuitplot.py
/testbed/sympy/physics/quantum/tests/test_circuitutils.py
/testbed/sympy/physics/quantum/tests/test_commutator.py
/testbed/sympy/physics/quantum/tests/test_constants.py
/testbed/sympy/physics/quantum/tests/test_dagger.py
/testbed/sympy/physics/quantum/tests/test_density.py
/testbed/sympy/physics/quantum/tests/test_fermion.py
/testbed/sympy/physics/quantum/tests/test_gate.py
/testbed/sympy/physics/quantum/tests/test_grover.py
/testbed/sympy/physics/quantum/tests/test_hilbert.py
/testbed/sympy/physics/quantum/tests/test_identitysearch.py
/testbed/sympy/physics/quantum/tests/test_innerproduct.py
/testbed/sympy/physics/quantum/tests/test_matrixutils.py
/testbed/sympy/physics/quantum/tests/test_operator.py
/testbed/sympy/physics/quantum/tests/test_operatorordering.py
/testbed/sympy/physics/quantum/tests/test_operatorset.py
/testbed/sympy/physics/quantum/tests/test_pauli.py
/testbed/sympy/physics/quantum/tests/test_piab.py
/testbed/sympy/physics/quantum/tests/test_printing.py
/testbed/sympy/physics/quantum/tests/test_qapply.py
/testbed/sympy/physics/quantum/tests/test_qasm.py
/testbed/sympy/physics/quantum/tests/test_qexpr.py
/testbed/sympy/physics/quantum/tests/test_qft.py
/testbed/sympy/physics/quantum/tests/test_qubit.py
/testbed/sympy/physics/quantum/tests/test_represent.py
/testbed/sympy/physics/quantum/tests/test_sho1d.py
/testbed/sympy/physics/quantum/tests/test_shor.py
/testbed/sympy/physics/quantum/tests/test_spin.py
/testbed/sympy/physics/quantum/tests/test_state.py
/testbed/sympy/physics/quantum/tests/test_tensorproduct.py
/testbed/sympy/physics/secondquant.py
/testbed/sympy/physics/sho.py
/testbed/sympy/physics/tests/__init__.py
/testbed/sympy/physics/tests/test_clebsch_gordan.py
/testbed/sympy/physics/tests/test_hydrogen.py
/testbed/sympy/physics/tests/test_paulialgebra.py
/testbed/sympy/physics/tests/test_physics_matrices.py
/testbed/sympy/physics/tests/test_pring.py
/testbed/sympy/physics/tests/test_qho_1d.py
/testbed/sympy/physics/tests/test_secondquant.py
/testbed/sympy/physics/tests/test_sho.py
/testbed/sympy/physics/units/__init__.py
/testbed/sympy/physics/units/definitions.py
/testbed/sympy/physics/units/dimensions.py
/testbed/sympy/physics/units/prefixes.py
/testbed/sympy/physics/units/quantities.py
/testbed/sympy/physics/units/systems/__init__.py
/testbed/sympy/physics/units/systems/mks.py
/testbed/sympy/physics/units/systems/mksa.py
/testbed/sympy/physics/units/systems/natural.py
/testbed/sympy/physics/units/systems/si.py
/testbed/sympy/physics/units/tests/__init__.py
/testbed/sympy/physics/units/tests/test_dimensions.py
/testbed/sympy/physics/units/tests/test_dimensionsystem.py
/testbed/sympy/physics/units/tests/test_prefixes.py
/testbed/sympy/physics/units/tests/test_quantities.py
/testbed/sympy/physics/units/tests/test_unitsystem.py
/testbed/sympy/physics/units/tests/test_util.py
/testbed/sympy/physics/units/unitsystem.py
/testbed/sympy/physics/units/util.py
/testbed/sympy/physics/vector/__init__.py
/testbed/sympy/physics/vector/dyadic.py
/testbed/sympy/physics/vector/fieldfunctions.py
/testbed/sympy/physics/vector/frame.py
/testbed/sympy/physics/vector/functions.py
/testbed/sympy/physics/vector/point.py
/testbed/sympy/physics/vector/printing.py
/testbed/sympy/physics/vector/tests/__init__.py
/testbed/sympy/physics/vector/tests/test_dyadic.py
/testbed/sympy/physics/vector/tests/test_fieldfunctions.py
/testbed/sympy/physics/vector/tests/test_frame.py
/testbed/sympy/physics/vector/tests/test_functions.py
/testbed/sympy/physics/vector/tests/test_output.py
/testbed/sympy/physics/vector/tests/test_point.py
/testbed/sympy/physics/vector/tests/test_printing.py
/testbed/sympy/physics/vector/tests/test_vector.py
/testbed/sympy/physics/vector/vector.py
/testbed/sympy/physics/wigner.py
/testbed/sympy/plotting/__init__.py
/testbed/sympy/plotting/experimental_lambdify.py
/testbed/sympy/plotting/intervalmath/__init__.py
/testbed/sympy/plotting/intervalmath/interval_arithmetic.py
/testbed/sympy/plotting/intervalmath/lib_interval.py
/testbed/sympy/plotting/intervalmath/tests/__init__.py
/testbed/sympy/plotting/intervalmath/tests/test_interval_functions.py
/testbed/sympy/plotting/intervalmath/tests/test_intervalmath.py
/testbed/sympy/plotting/plot.py
/testbed/sympy/plotting/plot_implicit.py
/testbed/sympy/plotting/pygletplot/__init__.py
/testbed/sympy/plotting/pygletplot/color_scheme.py
/testbed/sympy/plotting/pygletplot/managed_window.py
/testbed/sympy/plotting/pygletplot/plot.py
/testbed/sympy/plotting/pygletplot/plot_axes.py
/testbed/sympy/plotting/pygletplot/plot_camera.py
/testbed/sympy/plotting/pygletplot/plot_controller.py
/testbed/sympy/plotting/pygletplot/plot_curve.py
/testbed/sympy/plotting/pygletplot/plot_interval.py
/testbed/sympy/plotting/pygletplot/plot_mode.py
/testbed/sympy/plotting/pygletplot/plot_mode_base.py
/testbed/sympy/plotting/pygletplot/plot_modes.py
/testbed/sympy/plotting/pygletplot/plot_object.py
/testbed/sympy/plotting/pygletplot/plot_rotation.py
/testbed/sympy/plotting/pygletplot/plot_surface.py
/testbed/sympy/plotting/pygletplot/plot_window.py
/testbed/sympy/plotting/pygletplot/tests/__init__.py
/testbed/sympy/plotting/pygletplot/tests/test_plotting.py
/testbed/sympy/plotting/pygletplot/util.py
/testbed/sympy/plotting/tests/__init__.py
/testbed/sympy/plotting/tests/test_plot.py
/testbed/sympy/plotting/tests/test_plot_implicit.py
/testbed/sympy/plotting/textplot.py
/testbed/sympy/polys/__init__.py
/testbed/sympy/polys/agca/__init__.py
/testbed/sympy/polys/agca/extensions.py
/testbed/sympy/polys/agca/homomorphisms.py
/testbed/sympy/polys/agca/ideals.py
/testbed/sympy/polys/agca/modules.py
/testbed/sympy/polys/agca/tests/__init__.py
/testbed/sympy/polys/agca/tests/test_extensions.py
/testbed/sympy/polys/agca/tests/test_homomorphisms.py
/testbed/sympy/polys/agca/tests/test_ideals.py
/testbed/sympy/polys/agca/tests/test_modules.py
/testbed/sympy/polys/benchmarks/__init__.py
/testbed/sympy/polys/benchmarks/bench_galoispolys.py
/testbed/sympy/polys/benchmarks/bench_groebnertools.py
/testbed/sympy/polys/benchmarks/bench_solvers.py
/testbed/sympy/polys/compatibility.py
/testbed/sympy/polys/constructor.py
/testbed/sympy/polys/densearith.py
/testbed/sympy/polys/densebasic.py
/testbed/sympy/polys/densetools.py
/testbed/sympy/polys/dispersion.py
/testbed/sympy/polys/distributedmodules.py
/testbed/sympy/polys/domains/__init__.py
/testbed/sympy/polys/domains/algebraicfield.py
/testbed/sympy/polys/domains/characteristiczero.py
/testbed/sympy/polys/domains/complexfield.py
/testbed/sympy/polys/domains/compositedomain.py
/testbed/sympy/polys/domains/domain.py
/testbed/sympy/polys/domains/domainelement.py
/testbed/sympy/polys/domains/expressiondomain.py
/testbed/sympy/polys/domains/field.py
/testbed/sympy/polys/domains/finitefield.py
/testbed/sympy/polys/domains/fractionfield.py
/testbed/sympy/polys/domains/gmpyfinitefield.py
/testbed/sympy/polys/domains/gmpyintegerring.py
/testbed/sympy/polys/domains/gmpyrationalfield.py
/testbed/sympy/polys/domains/groundtypes.py
/testbed/sympy/polys/domains/integerring.py
/testbed/sympy/polys/domains/modularinteger.py
/testbed/sympy/polys/domains/mpelements.py
/testbed/sympy/polys/domains/old_fractionfield.py
/testbed/sympy/polys/domains/old_polynomialring.py
/testbed/sympy/polys/domains/polynomialring.py
/testbed/sympy/polys/domains/pythonfinitefield.py
/testbed/sympy/polys/domains/pythonintegerring.py
/testbed/sympy/polys/domains/pythonrational.py
/testbed/sympy/polys/domains/pythonrationalfield.py
/testbed/sympy/polys/domains/quotientring.py
/testbed/sympy/polys/domains/rationalfield.py
/testbed/sympy/polys/domains/realfield.py
/testbed/sympy/polys/domains/ring.py
/testbed/sympy/polys/domains/simpledomain.py
/testbed/sympy/polys/domains/tests/__init__.py
/testbed/sympy/polys/domains/tests/test_domains.py
/testbed/sympy/polys/domains/tests/test_polynomialring.py
/testbed/sympy/polys/domains/tests/test_quotientring.py
/testbed/sympy/polys/euclidtools.py
/testbed/sympy/polys/factortools.py
/testbed/sympy/polys/fglmtools.py
/testbed/sympy/polys/fields.py
/testbed/sympy/polys/galoistools.py
/testbed/sympy/polys/groebnertools.py
/testbed/sympy/polys/heuristicgcd.py
/testbed/sympy/polys/modulargcd.py
/testbed/sympy/polys/monomials.py
/testbed/sympy/polys/multivariate_resultants.py
/testbed/sympy/polys/numberfields.py
/testbed/sympy/polys/orderings.py
/testbed/sympy/polys/orthopolys.py
/testbed/sympy/polys/partfrac.py
/testbed/sympy/polys/polyclasses.py
/testbed/sympy/polys/polyconfig.py
/testbed/sympy/polys/polyerrors.py
/testbed/sympy/polys/polyfuncs.py
/testbed/sympy/polys/polymatrix.py
/testbed/sympy/polys/polyoptions.py
/testbed/sympy/polys/polyquinticconst.py
/testbed/sympy/polys/polyroots.py
/testbed/sympy/polys/polytools.py
/testbed/sympy/polys/polyutils.py
/testbed/sympy/polys/rationaltools.py
/testbed/sympy/polys/ring_series.py
/testbed/sympy/polys/rings.py
/testbed/sympy/polys/rootisolation.py
/testbed/sympy/polys/rootoftools.py
/testbed/sympy/polys/solvers.py
/testbed/sympy/polys/specialpolys.py
/testbed/sympy/polys/sqfreetools.py
/testbed/sympy/polys/subresultants_qq_zz.py
/testbed/sympy/polys/tests/__init__.py
/testbed/sympy/polys/tests/test_constructor.py
/testbed/sympy/polys/tests/test_densearith.py
/testbed/sympy/polys/tests/test_densebasic.py
/testbed/sympy/polys/tests/test_densetools.py
/testbed/sympy/polys/tests/test_dispersion.py
/testbed/sympy/polys/tests/test_distributedmodules.py
/testbed/sympy/polys/tests/test_euclidtools.py
/testbed/sympy/polys/tests/test_factortools.py
/testbed/sympy/polys/tests/test_fields.py
/testbed/sympy/polys/tests/test_galoistools.py
/testbed/sympy/polys/tests/test_groebnertools.py
/testbed/sympy/polys/tests/test_heuristicgcd.py
/testbed/sympy/polys/tests/test_injections.py
/testbed/sympy/polys/tests/test_modulargcd.py
/testbed/sympy/polys/tests/test_monomials.py
/testbed/sympy/polys/tests/test_multivariate_resultants.py
/testbed/sympy/polys/tests/test_numberfields.py
/testbed/sympy/polys/tests/test_orderings.py
/testbed/sympy/polys/tests/test_orthopolys.py
/testbed/sympy/polys/tests/test_partfrac.py
/testbed/sympy/polys/tests/test_polyclasses.py
/testbed/sympy/polys/tests/test_polyfuncs.py
/testbed/sympy/polys/tests/test_polymatrix.py
/testbed/sympy/polys/tests/test_polyoptions.py
/testbed/sympy/polys/tests/test_polyroots.py
/testbed/sympy/polys/tests/test_polytools.py
/testbed/sympy/polys/tests/test_polyutils.py
/testbed/sympy/polys/tests/test_pythonrational.py
/testbed/sympy/polys/tests/test_rationaltools.py
/testbed/sympy/polys/tests/test_ring_series.py
/testbed/sympy/polys/tests/test_rings.py
/testbed/sympy/polys/tests/test_rootisolation.py
/testbed/sympy/polys/tests/test_rootoftools.py
/testbed/sympy/polys/tests/test_solvers.py
/testbed/sympy/polys/tests/test_specialpolys.py
/testbed/sympy/polys/tests/test_sqfreetools.py
/testbed/sympy/polys/tests/test_subresultants_qq_zz.py
/testbed/sympy/printing/__init__.py
/testbed/sympy/printing/ccode.py
/testbed/sympy/printing/codeprinter.py
/testbed/sympy/printing/conventions.py
/testbed/sympy/printing/cxxcode.py
/testbed/sympy/printing/defaults.py
/testbed/sympy/printing/dot.py
/testbed/sympy/printing/fcode.py
/testbed/sympy/printing/glsl.py
/testbed/sympy/printing/gtk.py
/testbed/sympy/printing/jscode.py
/testbed/sympy/printing/julia.py
/testbed/sympy/printing/lambdarepr.py
/testbed/sympy/printing/latex.py
/testbed/sympy/printing/llvmjitcode.py
/testbed/sympy/printing/mathematica.py
/testbed/sympy/printing/mathml.py
/testbed/sympy/printing/octave.py
/testbed/sympy/printing/precedence.py
/testbed/sympy/printing/pretty/__init__.py
/testbed/sympy/printing/pretty/pretty.py
/testbed/sympy/printing/pretty/pretty_symbology.py
/testbed/sympy/printing/pretty/stringpict.py
/testbed/sympy/printing/pretty/tests/__init__.py
/testbed/sympy/printing/pretty/tests/test_pretty.py
/testbed/sympy/printing/preview.py
/testbed/sympy/printing/printer.py
/testbed/sympy/printing/pycode.py
/testbed/sympy/printing/python.py
/testbed/sympy/printing/rcode.py
/testbed/sympy/printing/repr.py
/testbed/sympy/printing/rust.py
/testbed/sympy/printing/str.py
/testbed/sympy/printing/tableform.py
/testbed/sympy/printing/tensorflow.py
/testbed/sympy/printing/tests/__init__.py
/testbed/sympy/printing/tests/test_ccode.py
/testbed/sympy/printing/tests/test_codeprinter.py
/testbed/sympy/printing/tests/test_conventions.py
/testbed/sympy/printing/tests/test_cxxcode.py
/testbed/sympy/printing/tests/test_dot.py
/testbed/sympy/printing/tests/test_fcode.py
/testbed/sympy/printing/tests/test_glsl.py
/testbed/sympy/printing/tests/test_gtk.py
/testbed/sympy/printing/tests/test_jscode.py
/testbed/sympy/printing/tests/test_julia.py
/testbed/sympy/printing/tests/test_lambdarepr.py
/testbed/sympy/printing/tests/test_latex.py
/testbed/sympy/printing/tests/test_llvmjit.py
/testbed/sympy/printing/tests/test_mathematica.py
/testbed/sympy/printing/tests/test_mathml.py
/testbed/sympy/printing/tests/test_numpy.py
/testbed/sympy/printing/tests/test_octave.py
/testbed/sympy/printing/tests/test_precedence.py
/testbed/sympy/printing/tests/test_preview.py
/testbed/sympy/printing/tests/test_pycode.py
/testbed/sympy/printing/tests/test_python.py
/testbed/sympy/printing/tests/test_rcode.py
/testbed/sympy/printing/tests/test_repr.py
/testbed/sympy/printing/tests/test_rust.py
/testbed/sympy/printing/tests/test_str.py
/testbed/sympy/printing/tests/test_tableform.py
/testbed/sympy/printing/tests/test_tensorflow.py
/testbed/sympy/printing/tests/test_theanocode.py
/testbed/sympy/printing/theanocode.py
/testbed/sympy/printing/tree.py
/testbed/sympy/release.py
/testbed/sympy/sandbox/__init__.py
/testbed/sympy/sandbox/indexed_integrals.py
/testbed/sympy/sandbox/tests/__init__.py
/testbed/sympy/sandbox/tests/test_indexed_integrals.py
/testbed/sympy/series/__init__.py
/testbed/sympy/series/acceleration.py
/testbed/sympy/series/approximants.py
/testbed/sympy/series/benchmarks/__init__.py
/testbed/sympy/series/benchmarks/bench_limit.py
/testbed/sympy/series/benchmarks/bench_order.py
/testbed/sympy/series/formal.py
/testbed/sympy/series/fourier.py
/testbed/sympy/series/gruntz.py
/testbed/sympy/series/kauers.py
/testbed/sympy/series/limits.py
/testbed/sympy/series/limitseq.py
/testbed/sympy/series/order.py
/testbed/sympy/series/residues.py
/testbed/sympy/series/sequences.py
/testbed/sympy/series/series.py
/testbed/sympy/series/series_class.py
/testbed/sympy/series/tests/__init__.py
/testbed/sympy/series/tests/test_approximants.py
/testbed/sympy/series/tests/test_demidovich.py
/testbed/sympy/series/tests/test_formal.py
/testbed/sympy/series/tests/test_fourier.py
/testbed/sympy/series/tests/test_gruntz.py
/testbed/sympy/series/tests/test_kauers.py
/testbed/sympy/series/tests/test_limits.py
/testbed/sympy/series/tests/test_limitseq.py
/testbed/sympy/series/tests/test_lseries.py
/testbed/sympy/series/tests/test_nseries.py
/testbed/sympy/series/tests/test_order.py
/testbed/sympy/series/tests/test_residues.py
/testbed/sympy/series/tests/test_sequences.py
/testbed/sympy/series/tests/test_series.py
/testbed/sympy/sets/__init__.py
/testbed/sympy/sets/conditionset.py
/testbed/sympy/sets/contains.py
/testbed/sympy/sets/fancysets.py
/testbed/sympy/sets/handlers/__init__.py
/testbed/sympy/sets/handlers/add.py
/testbed/sympy/sets/handlers/functions.py
/testbed/sympy/sets/handlers/intersection.py
/testbed/sympy/sets/handlers/mul.py
/testbed/sympy/sets/handlers/power.py
/testbed/sympy/sets/handlers/union.py
/testbed/sympy/sets/ordinals.py
/testbed/sympy/sets/setexpr.py
/testbed/sympy/sets/sets.py
/testbed/sympy/sets/tests/__init__.py
/testbed/sympy/sets/tests/test_conditionset.py
/testbed/sympy/sets/tests/test_contains.py
/testbed/sympy/sets/tests/test_fancysets.py
/testbed/sympy/sets/tests/test_ordinals.py
/testbed/sympy/sets/tests/test_setexpr.py
/testbed/sympy/sets/tests/test_sets.py
/testbed/sympy/simplify/__init__.py
/testbed/sympy/simplify/combsimp.py
/testbed/sympy/simplify/cse_main.py
/testbed/sympy/simplify/cse_opts.py
/testbed/sympy/simplify/epathtools.py
/testbed/sympy/simplify/fu.py
/testbed/sympy/simplify/gammasimp.py
/testbed/sympy/simplify/hyperexpand.py
/testbed/sympy/simplify/hyperexpand_doc.py
/testbed/sympy/simplify/powsimp.py
/testbed/sympy/simplify/radsimp.py
/testbed/sympy/simplify/ratsimp.py
/testbed/sympy/simplify/simplify.py
/testbed/sympy/simplify/sqrtdenest.py
/testbed/sympy/simplify/tests/__init__.py
/testbed/sympy/simplify/tests/test_combsimp.py
/testbed/sympy/simplify/tests/test_cse.py
/testbed/sympy/simplify/tests/test_epathtools.py
/testbed/sympy/simplify/tests/test_fu.py
/testbed/sympy/simplify/tests/test_function.py
/testbed/sympy/simplify/tests/test_gammasimp.py
/testbed/sympy/simplify/tests/test_hyperexpand.py
/testbed/sympy/simplify/tests/test_powsimp.py
/testbed/sympy/simplify/tests/test_radsimp.py
/testbed/sympy/simplify/tests/test_ratsimp.py
/testbed/sympy/simplify/tests/test_rewrite.py
/testbed/sympy/simplify/tests/test_simplify.py
/testbed/sympy/simplify/tests/test_sqrtdenest.py
/testbed/sympy/simplify/tests/test_traversaltools.py
/testbed/sympy/simplify/tests/test_trigsimp.py
/testbed/sympy/simplify/traversaltools.py
/testbed/sympy/simplify/trigsimp.py
/testbed/sympy/solvers/__init__.py
/testbed/sympy/solvers/benchmarks/__init__.py
/testbed/sympy/solvers/benchmarks/bench_solvers.py
/testbed/sympy/solvers/bivariate.py
/testbed/sympy/solvers/decompogen.py
/testbed/sympy/solvers/deutils.py
/testbed/sympy/solvers/diophantine.py
/testbed/sympy/solvers/inequalities.py
/testbed/sympy/solvers/ode.py
/testbed/sympy/solvers/pde.py
/testbed/sympy/solvers/polysys.py
/testbed/sympy/solvers/recurr.py
/testbed/sympy/solvers/solvers.py
/testbed/sympy/solvers/solveset.py
/testbed/sympy/solvers/tests/__init__.py
/testbed/sympy/solvers/tests/test_constantsimp.py
/testbed/sympy/solvers/tests/test_decompogen.py
/testbed/sympy/solvers/tests/test_diophantine.py
/testbed/sympy/solvers/tests/test_inequalities.py
/testbed/sympy/solvers/tests/test_numeric.py
/testbed/sympy/solvers/tests/test_ode.py
/testbed/sympy/solvers/tests/test_pde.py
/testbed/sympy/solvers/tests/test_polysys.py
/testbed/sympy/solvers/tests/test_recurr.py
/testbed/sympy/solvers/tests/test_solvers.py
/testbed/sympy/solvers/tests/test_solveset.py
/testbed/sympy/stats/__init__.py
/testbed/sympy/stats/crv.py
/testbed/sympy/stats/crv_types.py
/testbed/sympy/stats/drv.py
/testbed/sympy/stats/drv_types.py
/testbed/sympy/stats/error_prop.py
/testbed/sympy/stats/frv.py
/testbed/sympy/stats/frv_types.py
/testbed/sympy/stats/joint_rv.py
/testbed/sympy/stats/joint_rv_types.py
/testbed/sympy/stats/rv.py
/testbed/sympy/stats/rv_interface.py
/testbed/sympy/stats/symbolic_probability.py
/testbed/sympy/stats/tests/__init__.py
/testbed/sympy/stats/tests/test_continuous_rv.py
/testbed/sympy/stats/tests/test_discrete_rv.py
/testbed/sympy/stats/tests/test_error_prop.py
/testbed/sympy/stats/tests/test_finite_rv.py
/testbed/sympy/stats/tests/test_joint_rv.py
/testbed/sympy/stats/tests/test_mix.py
/testbed/sympy/stats/tests/test_rv.py
/testbed/sympy/stats/tests/test_symbolic_probability.py
/testbed/sympy/strategies/__init__.py
/testbed/sympy/strategies/branch/__init__.py
/testbed/sympy/strategies/branch/core.py
/testbed/sympy/strategies/branch/tests/__init__.py
/testbed/sympy/strategies/branch/tests/test_core.py
/testbed/sympy/strategies/branch/tests/test_tools.py
/testbed/sympy/strategies/branch/tests/test_traverse.py
/testbed/sympy/strategies/branch/tools.py
/testbed/sympy/strategies/branch/traverse.py
/testbed/sympy/strategies/core.py
/testbed/sympy/strategies/rl.py
/testbed/sympy/strategies/tests/__init__.py
/testbed/sympy/strategies/tests/test_core.py
/testbed/sympy/strategies/tests/test_rl.py
/testbed/sympy/strategies/tests/test_strat.py
/testbed/sympy/strategies/tests/test_tools.py
/testbed/sympy/strategies/tests/test_traverse.py
/testbed/sympy/strategies/tests/test_tree.py
/testbed/sympy/strategies/tools.py
/testbed/sympy/strategies/traverse.py
/testbed/sympy/strategies/tree.py
/testbed/sympy/strategies/util.py
/testbed/sympy/tensor/__init__.py
/testbed/sympy/tensor/array/__init__.py
/testbed/sympy/tensor/array/arrayop.py
/testbed/sympy/tensor/array/dense_ndim_array.py
/testbed/sympy/tensor/array/mutable_ndim_array.py
/testbed/sympy/tensor/array/ndim_array.py
/testbed/sympy/tensor/array/sparse_ndim_array.py
/testbed/sympy/tensor/array/tests/__init__.py
/testbed/sympy/tensor/array/tests/test_arrayop.py
/testbed/sympy/tensor/array/tests/test_immutable_ndim_array.py
/testbed/sympy/tensor/array/tests/test_mutable_ndim_array.py
/testbed/sympy/tensor/array/tests/test_ndim_array_conversions.py
/testbed/sympy/tensor/functions.py
/testbed/sympy/tensor/index_methods.py
/testbed/sympy/tensor/indexed.py
/testbed/sympy/tensor/tensor.py
/testbed/sympy/tensor/tests/__init__.py
/testbed/sympy/tensor/tests/test_functions.py
/testbed/sympy/tensor/tests/test_index_methods.py
/testbed/sympy/tensor/tests/test_indexed.py
/testbed/sympy/tensor/tests/test_tensor.py
/testbed/sympy/tensor/tests/test_tensor_element.py
/testbed/sympy/tensor/tests/test_tensor_operators.py
/testbed/sympy/tensor/toperators.py
/testbed/sympy/this.py
/testbed/sympy/unify/__init__.py
/testbed/sympy/unify/core.py
/testbed/sympy/unify/rewrite.py
/testbed/sympy/unify/tests/__init__.py
/testbed/sympy/unify/tests/test_rewrite.py
/testbed/sympy/unify/tests/test_sympy.py
/testbed/sympy/unify/tests/test_unify.py
/testbed/sympy/unify/usympy.py
/testbed/sympy/utilities/__init__.py
/testbed/sympy/utilities/_compilation/__init__.py
/testbed/sympy/utilities/_compilation/availability.py
/testbed/sympy/utilities/_compilation/compilation.py
/testbed/sympy/utilities/_compilation/runners.py
/testbed/sympy/utilities/_compilation/tests/__init__.py
/testbed/sympy/utilities/_compilation/tests/test_compilation.py
/testbed/sympy/utilities/_compilation/util.py
/testbed/sympy/utilities/autowrap.py
/testbed/sympy/utilities/benchmarking.py
/testbed/sympy/utilities/codegen.py
/testbed/sympy/utilities/decorator.py
/testbed/sympy/utilities/enumerative.py
/testbed/sympy/utilities/exceptions.py
/testbed/sympy/utilities/iterables.py
/testbed/sympy/utilities/lambdify.py
/testbed/sympy/utilities/magic.py
/testbed/sympy/utilities/mathml/__init__.py
/testbed/sympy/utilities/memoization.py
/testbed/sympy/utilities/misc.py
/testbed/sympy/utilities/pkgdata.py
/testbed/sympy/utilities/pytest.py
/testbed/sympy/utilities/randtest.py
/testbed/sympy/utilities/runtests.py
/testbed/sympy/utilities/source.py
/testbed/sympy/utilities/tests/__init__.py
/testbed/sympy/utilities/tests/diagnose_imports.py
/testbed/sympy/utilities/tests/test_autowrap.py
/testbed/sympy/utilities/tests/test_code_quality.py
/testbed/sympy/utilities/tests/test_codegen.py
/testbed/sympy/utilities/tests/test_codegen_julia.py
/testbed/sympy/utilities/tests/test_codegen_octave.py
/testbed/sympy/utilities/tests/test_codegen_rust.py
/testbed/sympy/utilities/tests/test_decorator.py
/testbed/sympy/utilities/tests/test_enumerative.py
/testbed/sympy/utilities/tests/test_iterables.py
/testbed/sympy/utilities/tests/test_lambdify.py
/testbed/sympy/utilities/tests/test_misc.py
/testbed/sympy/utilities/tests/test_module_imports.py
/testbed/sympy/utilities/tests/test_pickling.py
/testbed/sympy/utilities/tests/test_pytest.py
/testbed/sympy/utilities/tests/test_source.py
/testbed/sympy/utilities/tests/test_timeutils.py
/testbed/sympy/utilities/tests/test_wester.py
/testbed/sympy/utilities/timeutils.py
/testbed/sympy/utilities/tmpfiles.py
/testbed/sympy/vector/__init__.py
/testbed/sympy/vector/basisdependent.py
/testbed/sympy/vector/coordsysrect.py
/testbed/sympy/vector/deloperator.py
/testbed/sympy/vector/dyadic.py
/testbed/sympy/vector/functions.py
/testbed/sympy/vector/operators.py
/testbed/sympy/vector/orienters.py
/testbed/sympy/vector/point.py
/testbed/sympy/vector/scalar.py
/testbed/sympy/vector/tests/__init__.py
/testbed/sympy/vector/tests/test_coordsysrect.py
/testbed/sympy/vector/tests/test_dyadic.py
/testbed/sympy/vector/tests/test_field_functions.py
/testbed/sympy/vector/tests/test_functions.py
/testbed/sympy/vector/tests/test_operators.py
/testbed/sympy/vector/tests/test_printing.py
/testbed/sympy/vector/tests/test_vector.py
/testbed/sympy/vector/vector.py
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the specific issue mentioned in the PR description. The problem is with the MathML printer and the `Indexed` object. Let's first look at the relevant files:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/mathml.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 A MathML printer.
     3 """
     4 
     5 from __future__ import print_function, division
     6 
     7 from sympy import sympify, S, Mul
     8 from sympy.core.function import _coeff_isneg
     9 from sympy.core.compatibility import range, string_types, default_sort_key
    10 from sympy.printing.conventions import split_super_sub, requires_partial
    11 from sympy.printing.precedence import precedence_traditional, PRECEDENCE
    12 from sympy.printing.pretty.pretty_symbology import greek_unicode
    13 from sympy.printing.printer import Printer
    14 
    15 class MathMLPrinterBase(Printer):
    16     """Contains common code required for MathMLContentPrinter and
    17     MathMLPresentationPrinter.
    18     """
    19 
    20     _default_settings = {
    21         "order": None,
    22         "encoding": "utf-8",
    23         "fold_frac_powers": False,
    24         "fold_func_brackets": False,
    25         "fold_short_frac": None,
    26         "inv_trig_style": "abbreviated",
    27         "ln_notation": False,
    28         "long_frac_ratio": None,
    29         "mat_delim": "[",
    30         "mat_symbol_style": "plain",
    31         "mul_symbol": None,
    32         "root_notation": True,
    33         "symbol_names": {},
    34     }
    35 
    36     def __init__(self, settings=None):
    37 ... eliding lines 37-55 ...
    56 
    57     def doprint(self, expr):
    58 ... eliding lines 58-65 ...
    66 
    67     def apply_patch(self):
    68         # Applying the patch of xml.dom.minidom bug
    69         # Date: 2011-11-18
    70         # Description: http://ronrothman.com/public/leftbraned/xml-dom-minidom-\
    71         #                   toprettyxml-and-silly-whitespace/#best-solution
    72         # Issue: http://bugs.python.org/issue4147
    73         # Patch: http://hg.python.org/cpython/rev/7262f8f276ff/
    74 
    75 ... eliding lines 75-111 ...
    81 ... eliding lines 81-104 ...
   112 
   113     def restore_patch(self):
   114         from xml.dom.minidom import Element, Text
   115         Element.writexml = self._Element_writexml_old
   116         Text.writexml = self._Text_writexml_old
   117 
   118 
   119 class MathMLContentPrinter(MathMLPrinterBase):
   120     """Prints an expression to the Content MathML markup language.
   121 
   122     References: https://www.w3.org/TR/MathML2/chapter4.html
   123     """
   124     printmethod = "_mathml_content"
   125 
   126     def mathml_tag(self, e):
   127 ... eliding lines 127-167 ...
   168 
   169     def _print_Mul(self, expr):
   170 
   171 ... eliding lines 171-202 ...
   203 
   204     def _print_Add(self, expr, order=None):
   205 ... eliding lines 205-230 ...
   231 
   232     def _print_MatrixBase(self, m):
   233 ... eliding lines 233-239 ...
   240 
   241     def _print_Rational(self, e):
   242 ... eliding lines 242-257 ...
   258 
   259     def _print_Limit(self, e):
   260 ... eliding lines 260-271 ...
   272 
   273     def _print_ImaginaryUnit(self, e):
   274         return self.dom.createElement('imaginaryi')
   275 
   276     def _print_EulerGamma(self, e):
   277         return self.dom.createElement('eulergamma')
   278 
   279     def _print_GoldenRatio(self, e):
   280         """We use unicode #x3c6 for Greek letter phi as defined here
   281         http://www.w3.org/2003/entities/2007doc/isogrk1.html"""
   282         x = self.dom.createElement('cn')
   283         x.appendChild(self.dom.createTextNode(u"\N{GREEK SMALL LETTER PHI}"))
   284         return x
   285 
   286     def _print_Exp1(self, e):
   287         return self.dom.createElement('exponentiale')
   288 
   289     def _print_Pi(self, e):
   290         return self.dom.createElement('pi')
   291 
   292     def _print_Infinity(self, e):
   293         return self.dom.createElement('infinity')
   294 
   295     def _print_Negative_Infinity(self, e):
   296         x = self.dom.createElement('apply')
   297         x.appendChild(self.dom.createElement('minus'))
   298         x.appendChild(self.dom.createElement('infinity'))
   299         return x
   300 
   301     def _print_Integral(self, e):
   302 ... eliding lines 302-328 ...
   303 ... eliding lines 303-324 ...
   329 
   330     def _print_Sum(self, e):
   331         # Printer can be shared because Sum and Integral have the
   332         # same internal representation.
   333         return self._print_Integral(e)
   334 
   335     def _print_Symbol(self, sym):
   336 ... eliding lines 336-389 ...
   339 ... eliding lines 339-353 ...
   390 
   391     _print_MatrixSymbol = _print_Symbol
   392     _print_RandomSymbol = _print_Symbol
   393 
   394     def _print_Pow(self, e):
   395         # Here we use root instead of power if the exponent is the reciprocal of an integer
   396 ... eliding lines 396-413 ...
   414 
   415     def _print_Number(self, e):
   416         x = self.dom.createElement(self.mathml_tag(e))
   417         x.appendChild(self.dom.createTextNode(str(e)))
   418         return x
   419 
   420     def _print_Derivative(self, e):
   421 ... eliding lines 421-437 ...
   438 
   439     def _print_Function(self, e):
   440         x = self.dom.createElement("apply")
   441         x.appendChild(self.dom.createElement(self.mathml_tag(e)))
   442         for arg in e.args:
   443             x.appendChild(self._print(arg))
   444         return x
   445 
   446     def _print_Basic(self, e):
   447         x = self.dom.createElement(self.mathml_tag(e))
   448         for arg in e.args:
   449             x.appendChild(self._print(arg))
   450         return x
   451 
   452     def _print_AssocOp(self, e):
   453 ... eliding lines 453-458 ...
   459 
   460     def _print_Relational(self, e):
   461         x = self.dom.createElement('apply')
   462         x.appendChild(self.dom.createElement(self.mathml_tag(e)))
   463         x.appendChild(self._print(e.lhs))
   464         x.appendChild(self._print(e.rhs))
   465         return x
   466 
   467     def _print_list(self, seq):
   468 ... eliding lines 468-473 ...
   474 
   475     def _print_int(self, p):
   476         dom_element = self.dom.createElement(self.mathml_tag(p))
   477         dom_element.appendChild(self.dom.createTextNode(str(p)))
   478         return dom_element
   479 
   480 
   481 class MathMLPresentationPrinter(MathMLPrinterBase):
   482     """Prints an expression to the Presentation MathML markup language.
   483 
   484     References: https://www.w3.org/TR/MathML2/chapter3.html
   485     """
   486     printmethod = "_mathml_presentation"
   487 
   488     def mathml_tag(self, e):
   489 ... eliding lines 489-540 ...
   520 ... eliding lines 520-531 ...
   541 
   542     def parenthesize(self, item, level, strict=False):
   543 ... eliding lines 543-549 ...
   550 
   551     def _print_Mul(self, expr):
   552 
   553 ... eliding lines 553-597 ...
   554 ... eliding lines 554-587 ...
   598 
   599     def _print_Add(self, expr, order=None):
   600 ... eliding lines 600-617 ...
   618 
   619     def _print_MatrixBase(self, m):
   620 ... eliding lines 620-635 ...
   636 
   637     def _get_printed_Rational(self, e, folded=None):
   638 ... eliding lines 638-655 ...
   656 
   657 
   658     def _print_Rational(self, e):
   659         if e.q == 1:
   660             # don't divide
   661             return self._print(e.p)
   662 
   663         return self._get_printed_Rational(e, self._settings["fold_short_frac"])
   664 
   665     def _print_Limit(self, e):
   666 ... eliding lines 666-685 ...
   686 
   687     def _print_ImaginaryUnit(self, e):
   688         x = self.dom.createElement('mi')
   689         x.appendChild(self.dom.createTextNode('&ImaginaryI;'))
   690         return x
   691 
   692     def _print_GoldenRatio(self, e):
   693         """We use unicode #x3c6 for Greek letter phi as defined here
   694         http://www.w3.org/2003/entities/2007doc/isogrk1.html"""
   695         x = self.dom.createElement('mi')
   696         x.appendChild(self.dom.createTextNode(u"\N{GREEK SMALL LETTER PHI}"))
   697         return x
   698 
   699     def _print_Exp1(self, e):
   700         x = self.dom.createElement('mi')
   701         x.appendChild(self.dom.createTextNode('&ExponentialE;'))
   702         return x
   703 
   704     def _print_Pi(self, e):
   705         x = self.dom.createElement('mi')
   706         x.appendChild(self.dom.createTextNode('&pi;'))
   707         return x
   708 
   709     def _print_Infinity(self, e):
   710         x = self.dom.createElement('mi')
   711         x.appendChild(self.dom.createTextNode('&#x221E;'))
   712         return x
   713 
   714     def _print_Negative_Infinity(self, e):
   715 ... eliding lines 715-721 ...
   722 
   723     def _print_Integral(self, e):
   724 ... eliding lines 724-759 ...
   760 
   761     def _print_Sum(self, e):
   762 ... eliding lines 762-790 ...
   791 
   792     def _print_Symbol(self, sym, style='plain'):
   793 ... eliding lines 793-844 ...
   794 ... eliding lines 794-808 ...
   845 
   846     def _print_MatrixSymbol(self, sym):
   847         return self._print_Symbol(sym, style=self._settings['mat_symbol_style'])
   848 
   849     _print_RandomSymbol = _print_Symbol
   850 
   851     def _print_conjugate(self, expr):
   852         enc = self.dom.createElement('menclose')
   853         enc.setAttribute('notation', 'top')
   854         enc.appendChild(self._print(expr.args[0]))
   855         return enc
   856 
   857     def _print_operator_after(self, op, expr):
   858 ... eliding lines 858-863 ...
   864 
   865     def _print_factorial(self, expr):
   866         return self._print_operator_after('!', expr.args[0])
   867 
   868     def _print_factorial2(self, expr):
   869         return self._print_operator_after('!!', expr.args[0])
   870 
   871     def _print_binomial(self, expr, exp=None):
   872 ... eliding lines 872-878 ...
   879 
   880     def _print_Pow(self, e):
   881         # Here we use root instead of power if the exponent is the reciprocal of an integer
   882 ... eliding lines 882-926 ...
   927 
   928     def _print_Number(self, e):
   929         x = self.dom.createElement(self.mathml_tag(e))
   930         x.appendChild(self.dom.createTextNode(str(e)))
   931         return x
   932 
   933     def _print_Derivative(self, e):
   934 
   935 ... eliding lines 935-979 ...
   980 
   981     def _print_Function(self, e):
   982 ... eliding lines 982-993 ...
   994 
   995     def _print_polylog(self, expr, exp=None):
   996 ... eliding lines 996-1007 ...
  1008 
  1009     def _print_Basic(self, e):
  1010 ... eliding lines 1010-1018 ...
  1019 
  1020     def _print_Tuple(self, e):
  1021 ... eliding lines 1021-1026 ...
  1027 
  1028     def _print_Interval(self, i):
  1029 ... eliding lines 1029-1050 ...
  1051 
  1052     def _print_Abs(self, expr, exp=None):
  1053 ... eliding lines 1053-1059 ...
  1060 
  1061     _print_Determinant = _print_Abs
  1062 
  1063     def _print_re_im(self, c, expr):
  1064 ... eliding lines 1064-1072 ...
  1073 
  1074     def _print_re(self, expr, exp=None):
  1075         return self._print_re_im('R', expr.args[0])
  1076 
  1077     def _print_im(self, expr, exp=None):
  1078         return self._print_re_im('I', expr.args[0])
  1079 
  1080     def _print_AssocOp(self, e):
  1081 ... eliding lines 1081-1087 ...
  1088 
  1089     def _print_SetOp(self, expr, symbol):
  1090 ... eliding lines 1090-1098 ...
  1099 
  1100     def _print_Union(self, expr):
  1101         return self._print_SetOp(expr, '&#x222A;')
  1102 
  1103     def _print_Intersection(self, expr):
  1104         return self._print_SetOp(expr, '&#x2229;')
  1105 
  1106     def _print_Complement(self, expr):
  1107         return self._print_SetOp(expr, '&#x2216;')
  1108 
  1109     def _print_SymmetricDifference(self, expr):
  1110         return self._print_SetOp(expr, '&#x2206;')
  1111 
  1112     def _print_FiniteSet(self, s):
  1113         return self._print_set(s.args)
  1114 
  1115     def _print_set(self, s):
  1116 ... eliding lines 1116-1122 ...
  1123 
  1124     _print_frozenset = _print_set
  1125 
  1126     def _print_LogOp(self, args, symbol):
  1127 ... eliding lines 1127-1144 ...
  1145 
  1146     def _print_And(self, expr):
  1147         args = sorted(expr.args, key=default_sort_key)
  1148         return self._print_LogOp(args, '&#x2227;')
  1149 
  1150     def _print_Or(self, expr):
  1151         args = sorted(expr.args, key=default_sort_key)
  1152         return self._print_LogOp(args, '&#x2228;')
  1153 
  1154     def _print_Xor(self, expr):
  1155         args = sorted(expr.args, key=default_sort_key)
  1156         return self._print_LogOp(args, '&#x22BB;')
  1157 
  1158     def _print_Implies(self, expr):
  1159         return self._print_LogOp(expr.args, '&#x21D2;')
  1160 
  1161     def _print_Equivalent(self, expr):
  1162         args = sorted(expr.args, key=default_sort_key)
  1163         return self._print_LogOp(args, '&#x21D4;')
  1164 
  1165     def _print_Not(self, e):
  1166 ... eliding lines 1166-1176 ...
  1177 
  1178     def _print_Relational(self, e):
  1179 ... eliding lines 1179-1185 ...
  1186 
  1187     def _print_int(self, p):
  1188         dom_element = self.dom.createElement(self.mathml_tag(p))
  1189         dom_element.appendChild(self.dom.createTextNode(str(p)))
  1190         return dom_element
  1191 
  1192 
  1193     def _print_Integers(self, e):
  1194         x = self.dom.createElement('mi')
  1195         x.setAttribute('mathvariant', 'normal')
  1196         x.appendChild(self.dom.createTextNode('&#x2124;'))
  1197         return x
  1198 
  1199 
  1200     def _print_Complexes(self, e):
  1201         x = self.dom.createElement('mi')
  1202         x.setAttribute('mathvariant', 'normal')
  1203         x.appendChild(self.dom.createTextNode('&#x2102;'))
  1204         return x
  1205 
  1206 
  1207     def _print_Reals(self, e):
  1208         x = self.dom.createElement('mi')
  1209         x.setAttribute('mathvariant', 'normal')
  1210         x.appendChild(self.dom.createTextNode('&#x211D;'))
  1211         return x
  1212 
  1213 
  1214     def _print_Naturals(self, e):
  1215         x = self.dom.createElement('mi')
  1216         x.setAttribute('mathvariant', 'normal')
  1217         x.appendChild(self.dom.createTextNode('&#x2115;'))
  1218         return x
  1219 
  1220 
  1221     def _print_Naturals0(self, e):
  1222 ... eliding lines 1222-1228 ...
  1229 
  1230 
  1231     def _print_EmptySet(self, e):
  1232         x = self.dom.createElement('mo')
  1233         x.appendChild(self.dom.createTextNode('&#x2205;'))
  1234         return x
  1235 
  1236 
  1237     def _print_floor(self, e):
  1238 ... eliding lines 1238-1244 ...
  1245 
  1246 
  1247     def _print_ceiling(self, e):
  1248 ... eliding lines 1248-1254 ...
  1255 
  1256 
  1257     def _print_Lambda(self, e):
  1258 ... eliding lines 1258-1271 ...
  1272 
  1273 
  1274 def mathml(expr, printer='content', **settings):
  1275 ... eliding lines 1275-1281 ...
  1282 
  1283 
  1284 def print_mathml(expr, printer='content', **settings):
  1285 ... eliding lines 1285-1318 ...
  1319 
  1320 #For backward compatibility
  1321 MathMLPrinter = MathMLContentPrinter
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the `_print_Basic` method in the MathML printer, which is where the error is occurring:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/mathml.py --view_range 446 451
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/mathml.py:
   446	    def _print_Basic(self, e):
   447	        x = self.dom.createElement(self.mathml_tag(e))
   448	        for arg in e.args:
   449	            x.appendChild(self._print(arg))
   450	        return x
   451
```

---

## STEP 5

### RESPONSE
```
Now let's look at the `Indexed` class to understand its structure:
```

### ACTION
```
str_replace_editor view /testbed/sympy/tensor/indexed.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 r"""Module that defines indexed objects
     2 
     3 The classes ``IndexedBase``, ``Indexed``, and ``Idx`` represent a
     4 matrix element ``M[i, j]`` as in the following diagram::
     5 
     6        1) The Indexed class represents the entire indexed object.
     7                   |
     8                ___|___
     9               '       '
    10                M[i, j]
    11               /   \__\______
    12               |             |
    13               |             |
    14               |     2) The Idx class represents indices; each Idx can
    15               |        optionally contain information about its range.
    16               |
    17         3) IndexedBase represents the 'stem' of an indexed object, here `M`.
    18            The stem used by itself is usually taken to represent the entire
    19            array.
    20 
    21 There can be any number of indices on an Indexed object.  No
    22 transformation properties are implemented in these Base objects, but
    23 implicit contraction of repeated indices is supported.
    24 
    25 Note that the support for complicated (i.e. non-atomic) integer
    26 expressions as indices is limited.  (This should be improved in
    27 future releases.)
    28 
    29 Examples
    30 ========
    31 
    32 To express the above matrix element example you would write:
    33 
    34 >>> from sympy import symbols, IndexedBase, Idx
    35 >>> M = IndexedBase('M')
    36 >>> i, j = symbols('i j', cls=Idx)
    37 >>> M[i, j]
    38 M[i, j]
    39 
    40 Repeated indices in a product implies a summation, so to express a
    41 matrix-vector product in terms of Indexed objects:
    42 
    43 >>> x = IndexedBase('x')
    44 >>> M[i, j]*x[j]
    45 M[i, j]*x[j]
    46 
    47 If the indexed objects will be converted to component based arrays, e.g.
    48 with the code printers or the autowrap framework, you also need to provide
    49 (symbolic or numerical) dimensions.  This can be done by passing an
    50 optional shape parameter to IndexedBase upon construction:
    51 
    52 >>> dim1, dim2 = symbols('dim1 dim2', integer=True)
    53 >>> A = IndexedBase('A', shape=(dim1, 2*dim1, dim2))
    54 >>> A.shape
    55 (dim1, 2*dim1, dim2)
    56 >>> A[i, j, 3].shape
    57 (dim1, 2*dim1, dim2)
    58 
    59 If an IndexedBase object has no shape information, it is assumed that the
    60 array is as large as the ranges of its indices:
    61 
    62 >>> n, m = symbols('n m', integer=True)
    63 >>> i = Idx('i', m)
    64 >>> j = Idx('j', n)
    65 >>> M[i, j].shape
    66 (m, n)
    67 >>> M[i, j].ranges
    68 [(0, m - 1), (0, n - 1)]
    69 
    70 The above can be compared with the following:
    71 
    72 >>> A[i, 2, j].shape
    73 (dim1, 2*dim1, dim2)
    74 >>> A[i, 2, j].ranges
    75 [(0, m - 1), None, (0, n - 1)]
    76 
    77 To analyze the structure of indexed expressions, you can use the methods
    78 get_indices() and get_contraction_structure():
    79 
    80 >>> from sympy.tensor import get_indices, get_contraction_structure
    81 >>> get_indices(A[i, j, j])
    82 ({i}, {})
    83 >>> get_contraction_structure(A[i, j, j])
    84 {(j,): {A[i, j, j]}}
    85 
    86 See the appropriate docstrings for a detailed explanation of the output.
    87 """
    88 
    89 #   TODO:  (some ideas for improvement)
    90 #
    91 #   o test and guarantee numpy compatibility
    92 #      - implement full support for broadcasting
    93 #      - strided arrays
    94 #
    95 #   o more functions to analyze indexed expressions
    96 #      - identify standard constructs, e.g matrix-vector product in a subexpression
    97 #
    98 #   o functions to generate component based arrays (numpy and sympy.Matrix)
    99 #      - generate a single array directly from Indexed
   100 #      - convert simple sub-expressions
   101 #
   102 #   o sophisticated indexing (possibly in subclasses to preserve simplicity)
   103 #      - Idx with range smaller than dimension of Indexed
   104 #      - Idx with stepsize != 1
   105 #      - Idx with step determined by function call
   106 
   107 from __future__ import print_function, division
   108 
   109 from sympy.core import Expr, Tuple, Symbol, sympify, S
   110 from sympy.core.compatibility import (is_sequence, string_types, NotIterable,
   111                                       Iterable)
   112 from sympy.core.sympify import _sympify
   113 from sympy.functions.special.tensor_functions import KroneckerDelta
   114 
   115 
   116 class IndexException(Exception):
   117     pass
   118 
   119 
   120 class Indexed(Expr):
   121     """Represents a mathematical object with indices.
   122 
   123     >>> from sympy import Indexed, IndexedBase, Idx, symbols
   124     >>> i, j = symbols('i j', cls=Idx)
   125     >>> Indexed('A', i, j)
   126     A[i, j]
   127 
   128     It is recommended that ``Indexed`` objects be created via ``IndexedBase``:
   129 
   130     >>> A = IndexedBase('A')
   131     >>> Indexed('A', i, j) == A[i, j]
   132     True
   133 
   134     """
   135     is_commutative = True
   136     is_Indexed = True
   137     is_symbol = True
   138     is_Atom = True
   139 
   140     def __new__(cls, base, *args, **kw_args):
   141 ... eliding lines 141-159 ...
   160 
   161     @property
   162     def name(self):
   163         return str(self)
   164 
   165     @property
   166     def _diff_wrt(self):
   167         """Allow derivatives with respect to an ``Indexed`` object."""
   168         return True
   169 
   170     def _eval_derivative(self, wrt):
   171 ... eliding lines 171-188 ...
   189 
   190     @property
   191     def base(self):
   192 ... eliding lines 192-206 ...
   207 
   208     @property
   209     def indices(self):
   210 ... eliding lines 210-222 ...
   223 
   224     @property
   225     def rank(self):
   226 ... eliding lines 226-243 ...
   244 
   245     @property
   246     def shape(self):
   247 ... eliding lines 247-282 ...
   283 
   284     @property
   285     def ranges(self):
   286 ... eliding lines 286-313 ...
   314 
   315     def _sympystr(self, p):
   316         indices = list(map(p.doprint, self.indices))
   317         return "%s[%s]" % (p.doprint(self.base), ", ".join(indices))
   318 
   319     @property
   320     def free_symbols(self):
   321 ... eliding lines 321-327 ...
   328 
   329     @property
   330     def expr_free_symbols(self):
   331         return {self}
   332 
   333 
   334 class IndexedBase(Expr, NotIterable):
   335     """Represent the base or stem of an indexed object
   336 
   337     The IndexedBase class represent an array that contains elements. The main purpose
   338     of this class is to allow the convenient creation of objects of the Indexed
   339     class.  The __getitem__ method of IndexedBase returns an instance of
   340     Indexed.  Alone, without indices, the IndexedBase class can be used as a
   341     notation for e.g. matrix equations, resembling what you could do with the
   342     Symbol class.  But, the IndexedBase class adds functionality that is not
   343     available for Symbol instances:
   344 
   345       -  An IndexedBase object can optionally store shape information.  This can
   346          be used in to check array conformance and conditions for numpy
   347          broadcasting.  (TODO)
   348       -  An IndexedBase object implements syntactic sugar that allows easy symbolic
   349          representation of array operations, using implicit summation of
   350          repeated indices.
   351       -  The IndexedBase object symbolizes a mathematical structure equivalent
   352          to arrays, and is recognized as such for code generation and automatic
   353          compilation and wrapping.
   354 
   355     >>> from sympy.tensor import IndexedBase, Idx
   356     >>> from sympy import symbols
   357     >>> A = IndexedBase('A'); A
   358     A
   359     >>> type(A)
   360     <class 'sympy.tensor.indexed.IndexedBase'>
   361 
   362     When an IndexedBase object receives indices, it returns an array with named
   363     axes, represented by an Indexed object:
   364 
   365     >>> i, j = symbols('i j', integer=True)
   366     >>> A[i, j, 2]
   367     A[i, j, 2]
   368     >>> type(A[i, j, 2])
   369     <class 'sympy.tensor.indexed.Indexed'>
   370 
   371     The IndexedBase constructor takes an optional shape argument.  If given,
   372     it overrides any shape information in the indices. (But not the index
   373     ranges!)
   374 
   375     >>> m, n, o, p = symbols('m n o p', integer=True)
   376     >>> i = Idx('i', m)
   377     >>> j = Idx('j', n)
   378     >>> A[i, j].shape
   379     (m, n)
   380     >>> B = IndexedBase('B', shape=(o, p))
   381     >>> B[i, j].shape
   382     (o, p)
   383 
   384     """
   385     is_commutative = True
   386     is_symbol = True
   387     is_Atom = True
   388 
   389     def __new__(cls, label, shape=None, **kw_args):
   390 ... eliding lines 390-419 ...
   420 
   421     @property
   422     def name(self):
   423         return self._name
   424 
   425     def __getitem__(self, indices, **kw_args):
   426 ... eliding lines 426-434 ...
   435 
   436     @property
   437     def shape(self):
   438 ... eliding lines 438-461 ...
   462 
   463     @property
   464     def strides(self):
   465 ... eliding lines 465-478 ...
   479 
   480     @property
   481     def offset(self):
   482 ... eliding lines 482-500 ...
   501 
   502     @property
   503     def label(self):
   504 ... eliding lines 504-515 ...
   516 
   517     def _sympystr(self, p):
   518         return p.doprint(self.label)
   519 
   520 
   521 class Idx(Expr):
   522     """Represents an integer index as an ``Integer`` or integer expression.
   523 
   524     There are a number of ways to create an ``Idx`` object.  The constructor
   525     takes two arguments:
   526 
   527     ``label``
   528         An integer or a symbol that labels the index.
   529     ``range``
   530         Optionally you can specify a range as either
   531 
   532         * ``Symbol`` or integer: This is interpreted as a dimension. Lower and
   533           upper bounds are set to ``0`` and ``range - 1``, respectively.
   534         * ``tuple``: The two elements are interpreted as the lower and upper
   535           bounds of the range, respectively.
   536 
   537     Note: bounds of the range are assumed to be either integer or infinite (oo
   538     and -oo are allowed to specify an unbounded range). If ``n`` is given as a
   539     bound, then ``n.is_integer`` must not return false.
   540 
   541     For convenience, if the label is given as a string it is automatically
   542     converted to an integer symbol.  (Note: this conversion is not done for
   543     range or dimension arguments.)
   544 
   545     Examples
   546     ========
   547 
   548     >>> from sympy import IndexedBase, Idx, symbols, oo
   549     >>> n, i, L, U = symbols('n i L U', integer=True)
   550 
   551     If a string is given for the label an integer ``Symbol`` is created and the
   552     bounds are both ``None``:
   553 
   554     >>> idx = Idx('qwerty'); idx
   555     qwerty
   556     >>> idx.lower, idx.upper
   557     (None, None)
   558 
   559     Both upper and lower bounds can be specified:
   560 
   561     >>> idx = Idx(i, (L, U)); idx
   562     i
   563     >>> idx.lower, idx.upper
   564     (L, U)
   565 
   566     When only a single bound is given it is interpreted as the dimension
   567     and the lower bound defaults to 0:
   568 
   569     >>> idx = Idx(i, n); idx.lower, idx.upper
   570     (0, n - 1)
   571     >>> idx = Idx(i, 4); idx.lower, idx.upper
   572     (0, 3)
   573     >>> idx = Idx(i, oo); idx.lower, idx.upper
   574     (0, oo)
   575 
   576     """
   577 
   578     is_integer = True
   579     is_finite = True
   580     is_real = True
   581     is_symbol = True
   582     is_Atom = True
   583     _diff_wrt = True
   584 
   585     def __new__(cls, label, range=None, **kw_args):
   586 ... eliding lines 586-622 ...
   623 
   624     @property
   625     def label(self):
   626 ... eliding lines 626-642 ...
   643 
   644     @property
   645     def lower(self):
   646 ... eliding lines 646-663 ...
   664 
   665     @property
   666     def upper(self):
   667 ... eliding lines 667-684 ...
   685 
   686     def _sympystr(self, p):
   687         return p.doprint(self.label)
   688 
   689     @property
   690     def name(self):
   691         return self.label.name if self.label.is_Symbol else str(self.label)
   692 
   693     @property
   694     def free_symbols(self):
   695         return {self}
   696 
   697     def __le__(self, other):
   698 ... eliding lines 698-709 ...
   710 
   711     def __ge__(self, other):
   712 ... eliding lines 712-723 ...
   724 
   725     def __lt__(self, other):
   726 ... eliding lines 726-737 ...
   738 
   739     def __gt__(self, other):
   740 ... eliding lines 740-751 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 6

### RESPONSE
```
Let's look at the `Indexed` class more closely:
```

### ACTION
```
str_replace_editor view /testbed/sympy/tensor/indexed.py --view_range 120 170
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/tensor/indexed.py:
   120	class Indexed(Expr):
   121	    """Represents a mathematical object with indices.
   122	
   123	    >>> from sympy import Indexed, IndexedBase, Idx, symbols
   124	    >>> i, j = symbols('i j', cls=Idx)
   125	    >>> Indexed('A', i, j)
   126	    A[i, j]
   127	
   128	    It is recommended that ``Indexed`` objects be created via ``IndexedBase``:
   129	
   130	    >>> A = IndexedBase('A')
   131	    >>> Indexed('A', i, j) == A[i, j]
   132	    True
   133	
   134	    """
   135	    is_commutative = True
   136	    is_Indexed = True
   137	    is_symbol = True
   138	    is_Atom = True
   139	
   140	    def __new__(cls, base, *args, **kw_args):
   141	        from sympy.utilities.misc import filldedent
   142	        from sympy.tensor.array.ndim_array import NDimArray
   143	        from sympy.matrices.matrices import MatrixBase
   144	
   145	        if not args:
   146	            raise IndexException("Indexed needs at least one index.")
   147	        if isinstance(base, (string_types, Symbol)):
   148	            base = IndexedBase(base)
   149	        elif not hasattr(base, '__getitem__') and not isinstance(base, IndexedBase):
   150	            raise TypeError(filldedent("""
   151	                Indexed expects string, Symbol, or IndexedBase as base."""))
   152	        args = list(map(sympify, args))
   153	        if isinstance(base, (NDimArray, Iterable, Tuple, MatrixBase)) and all([i.is_number for i in args]):
   154	            if len(args) == 1:
   155	                return base[args[0]]
   156	            else:
   157	                return base[args]
   158	
   159	        return Expr.__new__(cls, base, *args, **kw_args)
   160	
   161	    @property
   162	    def name(self):
   163	        return str(self)
   164	
   165	    @property
   166	    def _diff_wrt(self):
   167	        """Allow derivatives with respect to an ``Indexed`` object."""
   168	        return True
   169	
   170	    def _eval_derivative(self, wrt):
```

---

## STEP 7

### RESPONSE
```
Now let's look at the error in the PR description more closely. The error occurs when trying to iterate over an `Indexed` object in the `_print_Basic` method of the MathML printer. Let's check if there's a specific printer method for `IndexedBase` in the MathML printer:
```

### ACTION
```
grep -r "_print_IndexedBase\|_print_Indexed" /testbed/sympy/printing/
```

### OBSERVATION
```
/testbed/sympy/printing/tests/test_glsl.py:    assert p._print_Indexed(x) == 'x[j]'
/testbed/sympy/printing/tests/test_glsl.py:    assert p._print_Indexed(A) == 'A[%s]' % (m*i+j)
/testbed/sympy/printing/tests/test_glsl.py:    assert p._print_Indexed(B) == 'B[%s]' % (i*o*m+j*o+k)
/testbed/sympy/printing/tests/test_ccode.py:    assert p._print_Indexed(x) == 'x[j]'
/testbed/sympy/printing/tests/test_ccode.py:    assert p._print_Indexed(A) == 'A[%s]' % (m*i+j)
/testbed/sympy/printing/tests/test_ccode.py:    assert p._print_Indexed(B) == 'B[%s]' % (i*o*m+j*o+k)
/testbed/sympy/printing/tests/test_ccode.py:    assert p._print_Indexed(A) == 'A[%s]' % (3*i + j)
/testbed/sympy/printing/tests/test_jscode.py:    assert p._print_Indexed(x) == 'x[j]'
/testbed/sympy/printing/tests/test_jscode.py:    assert p._print_Indexed(A) == 'A[%s]' % (m*i+j)
/testbed/sympy/printing/tests/test_jscode.py:    assert p._print_Indexed(B) == 'B[%s]' % (i*o*m+j*o+k)
/testbed/sympy/printing/tests/test_rcode.py:    assert p._print_Indexed(x) == 'x[j]'
/testbed/sympy/printing/tests/test_rcode.py:    assert p._print_Indexed(A) == 'A[i, j]'
/testbed/sympy/printing/tests/test_rcode.py:    assert p._print_Indexed(B) == 'B[i, j, k]'
/testbed/sympy/printing/rust.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/fcode.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/jscode.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/ccode.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/llvmjitcode.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/octave.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/julia.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/latex.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/latex.py:    def _print_IndexedBase(self, expr):
/testbed/sympy/printing/glsl.py:    def _print_Indexed(self, expr):
/testbed/sympy/printing/rcode.py:    def _print_Indexed(self, expr):
```

---

## STEP 8

### RESPONSE
```
I see that many printers have a specific `_print_Indexed` method, but the MathML printer doesn't. Let's look at the `Indexed` class more closely to understand why it's failing when trying to iterate over it:
```

### ACTION
```
str_replace_editor view /testbed/sympy/tensor/indexed.py --view_range 190 222
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/tensor/indexed.py:
   190	    @property
   191	    def base(self):
   192	        """Returns the ``IndexedBase`` of the ``Indexed`` object.
   193	
   194	        Examples
   195	        ========
   196	
   197	        >>> from sympy import Indexed, IndexedBase, Idx, symbols
   198	        >>> i, j = symbols('i j', cls=Idx)
   199	        >>> Indexed('A', i, j).base
   200	        A
   201	        >>> B = IndexedBase('B')
   202	        >>> B == B[i, j].base
   203	        True
   204	
   205	        """
   206	        return self.args[0]
   207	
   208	    @property
   209	    def indices(self):
   210	        """
   211	        Returns the indices of the ``Indexed`` object.
   212	
   213	        Examples
   214	        ========
   215	
   216	        >>> from sympy import Indexed, Idx, symbols
   217	        >>> i, j = symbols('i j', cls=Idx)
   218	        >>> Indexed('A', i, j).indices
   219	        (i, j)
   220	
   221	        """
   222	        return self.args[1:]
```

---

## STEP 9

### RESPONSE
```
Now I understand the issue. The `Indexed` class is not iterable, but the `_print_Basic` method in the MathML printer tries to iterate over it with `for arg in e:`. The `Indexed` class has a `base` property and an `indices` property, but it doesn't implement the `__iter__` method.

Let's check the LaTeX printer to see how it handles `Indexed` objects:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py --view_range 2000 2020
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/latex.py:
  2000	        else:
  2001	            tex = r"\operatorname{%s}{\left( %s \right)}" % (cls, args)
  2002	
  2003	        return tex
  2004	
  2005	    def _print_ComplexRootOf(self, root):
  2006	        cls = root.__class__.__name__
  2007	        if cls == "ComplexRootOf":
  2008	            cls = "CRootOf"
  2009	        expr = self._print(root.expr)
  2010	        index = root.index
  2011	        if cls in accepted_latex_functions:
  2012	            return r"\%s {\left(%s, %d\right)}" % (cls, expr, index)
  2013	        else:
  2014	            return r"\operatorname{%s} {\left(%s, %d\right)}" % (cls, expr, index)
  2015	
  2016	    def _print_RootSum(self, expr):
  2017	        cls = expr.__class__.__name__
  2018	        args = [self._print(expr.expr)]
  2019	
  2020	        if expr.fun is not S.IdentityFunction:
```

---

## STEP 10

### RESPONSE
```
Let me find the `_print_Indexed` method in the LaTeX printer:
```

### ACTION
```
grep -n "_print_Indexed" /testbed/sympy/printing/latex.py
```

### OBSERVATION
```
633:    def _print_Indexed(self, expr):
639:    def _print_IndexedBase(self, expr):
```

---

## STEP 11

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py --view_range 633 639
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/latex.py:
   633	    def _print_Indexed(self, expr):
   634	        tex_base = self._print(expr.base)
   635	        tex = '{'+tex_base+'}'+'_{%s}' % ','.join(
   636	            map(self._print, expr.indices))
   637	        return tex
   638	
   639	    def _print_IndexedBase(self, expr):
```

---

## STEP 12

### RESPONSE
```
Now I understand the issue. The MathML printer is missing a specific `_print_Indexed` method, and it's falling back to `_print_Basic`, which tries to iterate over the `Indexed` object. But `Indexed` doesn't implement `__iter__`, so it's raising a `TypeError`.

The solution is to add a `_print_Indexed` method to the MathML printer that properly handles `Indexed` objects, similar to how the LaTeX printer does it.

Based on my analysis, the necessary change would be to add a `_print_Indexed` method to both the `MathMLContentPrinter` and `MathMLPresentationPrinter` classes in `/testbed/sympy/printing/mathml.py`.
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
diff --git a/sympy/printing/mathml.py b/sympy/printing/mathml.py
--- a/sympy/printing/mathml.py
+++ b/sympy/printing/mathml.py
@@ -1271,6 +1271,26 @@ def _print_Lambda(self, e):
         return x
 
 
+    def _print_tuple(self, e):
+        x = self.dom.createElement('mfenced')
+        for i in e:
+            x.appendChild(self._print(i))
+        return x
+
+
+    def _print_IndexedBase(self, e):
+        return self._print(e.label)
+
+    def _print_Indexed(self, e):
+        x = self.dom.createElement('msub')
+        x.appendChild(self._print(e.base))
+        if len(e.indices) == 1:
+            x.appendChild(self._print(e.indices[0]))
+            return x
+        x.appendChild(self._print(e.indices))
+        return x
+
+
 def mathml(expr, printer='content', **settings):
     """Returns the MathML representation of expr. If printer is presentation then
      prints Presentation MathML else prints content MathML.

```

