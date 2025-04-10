# TRAJECTORY ANALYSIS

## Instance ID: sympy__sympy-21171

## Problem Statement
```
_print_SingularityFunction() got an unexpected keyword argument 'exp'
On a Jupyter Notebook cell, type the following:

```python
from sympy import *
from sympy.physics.continuum_mechanics import Beam
# Young's modulus
E = symbols("E")
# length of the beam
L = symbols("L")
# concentrated load at the end tip of the beam
F = symbols("F")
# square cross section
B, H = symbols("B, H")
I = B * H**3 / 12
# numerical values (material: steel)
d = {B: 1e-02, H: 1e-02, E: 210e09, L: 0.2, F: 100}

b2 = Beam(L, E, I)
b2.apply_load(-F, L / 2, -1)
b2.apply_support(0, "fixed")
R0, M0 = symbols("R_0, M_0")
b2.solve_for_reaction_loads(R0, M0)
```

Then:

```
b2.shear_force()
```

The following error appears:
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/usr/local/lib/python3.8/dist-packages/IPython/core/formatters.py in __call__(self, obj)
    343             method = get_real_method(obj, self.print_method)
    344             if method is not None:
--> 345                 return method()
    346             return None
    347         else:

/usr/local/lib/python3.8/dist-packages/sympy/interactive/printing.py in _print_latex_png(o)
    184         """
    185         if _can_print(o):
--> 186             s = latex(o, mode=latex_mode, **settings)
    187             if latex_mode == 'plain':
    188                 s = '$\\displaystyle %s$' % s

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in __call__(self, *args, **kwargs)
    371 
    372     def __call__(self, *args, **kwargs):
--> 373         return self.__wrapped__(*args, **kwargs)
    374 
    375     @property

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in latex(expr, **settings)
   2913 
   2914     """
-> 2915     return LatexPrinter(settings).doprint(expr)
   2916 
   2917 

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in doprint(self, expr)
    252 
    253     def doprint(self, expr):
--> 254         tex = Printer.doprint(self, expr)
    255 
    256         if self._settings['mode'] == 'plain':

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in doprint(self, expr)
    289     def doprint(self, expr):
    290         """Returns printer's representation for expr (as a string)"""
--> 291         return self._str(self._print(expr))
    292 
    293     def _print(self, expr, **kwargs):

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in _print_Add(self, expr, order)
    381             else:
    382                 tex += " + "
--> 383             term_tex = self._print(term)
    384             if self._needs_add_brackets(term):
    385                 term_tex = r"\left(%s\right)" % term_tex

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in _print_Mul(self, expr)
    565             # use the original expression here, since fraction() may have
    566             # altered it when producing numer and denom
--> 567             tex += convert(expr)
    568 
    569         else:

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in convert(expr)
    517                                isinstance(x.base, Quantity)))
    518 
--> 519                 return convert_args(args)
    520 
    521         def convert_args(args):

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in convert_args(args)
    523 
    524                 for i, term in enumerate(args):
--> 525                     term_tex = self._print(term)
    526 
    527                     if self._needs_mul_brackets(term, first=(i == 0),

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in _print_Add(self, expr, order)
    381             else:
    382                 tex += " + "
--> 383             term_tex = self._print(term)
    384             if self._needs_add_brackets(term):
    385                 term_tex = r"\left(%s\right)" % term_tex

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in _print_Mul(self, expr)
    569         else:
    570             snumer = convert(numer)
--> 571             sdenom = convert(denom)
    572             ldenom = len(sdenom.split())
    573             ratio = self._settings['long_frac_ratio']

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in convert(expr)
    505         def convert(expr):
    506             if not expr.is_Mul:
--> 507                 return str(self._print(expr))
    508             else:
    509                 if self.order not in ('old', 'none'):

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in _print_Add(self, expr, order)
    381             else:
    382                 tex += " + "
--> 383             term_tex = self._print(term)
    384             if self._needs_add_brackets(term):
    385                 term_tex = r"\left(%s\right)" % term_tex

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

/usr/local/lib/python3.8/dist-packages/sympy/printing/latex.py in _print_Pow(self, expr)
    649         else:
    650             if expr.base.is_Function:
--> 651                 return self._print(expr.base, exp=self._print(expr.exp))
    652             else:
    653                 tex = r"%s^{%s}"

/usr/local/lib/python3.8/dist-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

TypeError: _print_SingularityFunction() got an unexpected keyword argument 'exp'
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to fix the issue described in the PR description. Let me explore the repository structure first to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let me try a broader search to find all Python files:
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
/testbed/bin/test_optional_dependencies.py
/testbed/bin/test_py2_import.py
/testbed/bin/test_setup.py
/testbed/bin/test_submodule_imports.py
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
/testbed/release/authors.py
/testbed/release/build_docs.py
/testbed/release/compare_tar_against_git.py
/testbed/release/fabfile.py
/testbed/release/github_release.py
/testbed/release/helpers.py
/testbed/release/releasecheck.py
/testbed/release/sha256.py
/testbed/release/test_install.py
/testbed/release/update_docs.py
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
/testbed/sympy/assumptions/cnf.py
/testbed/sympy/assumptions/handlers/__init__.py
/testbed/sympy/assumptions/handlers/calculus.py
/testbed/sympy/assumptions/handlers/common.py
/testbed/sympy/assumptions/handlers/matrices.py
/testbed/sympy/assumptions/handlers/ntheory.py
/testbed/sympy/assumptions/handlers/order.py
/testbed/sympy/assumptions/handlers/sets.py
/testbed/sympy/assumptions/predicates/__init__.py
/testbed/sympy/assumptions/predicates/calculus.py
/testbed/sympy/assumptions/predicates/common.py
/testbed/sympy/assumptions/predicates/matrices.py
/testbed/sympy/assumptions/predicates/ntheory.py
/testbed/sympy/assumptions/predicates/order.py
/testbed/sympy/assumptions/predicates/sets.py
/testbed/sympy/assumptions/refine.py
/testbed/sympy/assumptions/relation/__init__.py
/testbed/sympy/assumptions/relation/binrel.py
/testbed/sympy/assumptions/relation/equality.py
/testbed/sympy/assumptions/relation/simplify.py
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
/testbed/sympy/codegen/matrix_nodes.py
/testbed/sympy/codegen/numpy_nodes.py
/testbed/sympy/codegen/pyutils.py
/testbed/sympy/codegen/rewriting.py
/testbed/sympy/codegen/scipy_nodes.py
/testbed/sympy/codegen/tests/__init__.py
/testbed/sympy/codegen/tests/test_algorithms.py
/testbed/sympy/codegen/tests/test_applications.py
/testbed/sympy/codegen/tests/test_approximations.py
/testbed/sympy/codegen/tests/test_ast.py
/testbed/sympy/codegen/tests/test_cfunctions.py
/testbed/sympy/codegen/tests/test_cnodes.py
/testbed/sympy/codegen/tests/test_cxxnodes.py
/testbed/sympy/codegen/tests/test_fnodes.py
/testbed/sympy/codegen/tests/test_numpy_nodes.py
/testbed/sympy/codegen/tests/test_pyutils.py
/testbed/sympy/codegen/tests/test_rewriting.py
/testbed/sympy/codegen/tests/test_scipy_nodes.py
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
/testbed/sympy/combinatorics/pc_groups.py
/testbed/sympy/combinatorics/perm_groups.py
/testbed/sympy/combinatorics/permutations.py
/testbed/sympy/combinatorics/polyhedron.py
/testbed/sympy/combinatorics/prufer.py
/testbed/sympy/combinatorics/rewritingsystem.py
/testbed/sympy/combinatorics/rewritingsystem_fsm.py
/testbed/sympy/combinatorics/schur_number.py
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
/testbed/sympy/combinatorics/tests/test_pc_groups.py
/testbed/sympy/combinatorics/tests/test_perm_groups.py
/testbed/sympy/combinatorics/tests/test_permutations.py
/testbed/sympy/combinatorics/tests/test_polyhedron.py
/testbed/sympy/combinatorics/tests/test_prufer.py
/testbed/sympy/combinatorics/tests/test_rewriting.py
/testbed/sympy/combinatorics/tests/test_schur_number.py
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
/testbed/sympy/core/_print_helpers.py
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
/testbed/sympy/core/expr.py
/testbed/sympy/core/exprtools.py
/testbed/sympy/core/facts.py
/testbed/sympy/core/function.py
/testbed/sympy/core/kind.py
/testbed/sympy/core/logic.py
/testbed/sympy/core/mod.py
/testbed/sympy/core/mul.py
/testbed/sympy/core/multidimensional.py
/testbed/sympy/core/numbers.py
/testbed/sympy/core/operations.py
/testbed/sympy/core/parameters.py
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
/testbed/sympy/core/tests/test_expand.py
/testbed/sympy/core/tests/test_expr.py
/testbed/sympy/core/tests/test_exprtools.py
/testbed/sympy/core/tests/test_facts.py
/testbed/sympy/core/tests/test_function.py
/testbed/sympy/core/tests/test_kind.py
/testbed/sympy/core/tests/test_logic.py
/testbed/sympy/core/tests/test_match.py
/testbed/sympy/core/tests/test_multidimensional.py
/testbed/sympy/core/tests/test_noncommutative.py
/testbed/sympy/core/tests/test_numbers.py
/testbed/sympy/core/tests/test_operations.py
/testbed/sympy/core/tests/test_parameters.py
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
/testbed/sympy/integrals/rubi/rubimain.py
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
/testbed/sympy/logic/algorithms/pycosat_wrapper.py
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
/testbed/sympy/matrices/decompositions.py
/testbed/sympy/matrices/dense.py
/testbed/sympy/matrices/densearith.py
/testbed/sympy/matrices/densesolve.py
/testbed/sympy/matrices/densetools.py
/testbed/sympy/matrices/determinant.py
/testbed/sympy/matrices/eigen.py
/testbed/sympy/matrices/expressions/__init__.py
/testbed/sympy/matrices/expressions/adjoint.py
/testbed/sympy/matrices/expressions/applyfunc.py
/testbed/sympy/matrices/expressions/blockmatrix.py
/testbed/sympy/matrices/expressions/companion.py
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
/testbed/sympy/matrices/expressions/permutation.py
/testbed/sympy/matrices/expressions/sets.py
/testbed/sympy/matrices/expressions/slice.py
/testbed/sympy/matrices/expressions/special.py
/testbed/sympy/matrices/expressions/tests/__init__.py
/testbed/sympy/matrices/expressions/tests/test_adjoint.py
/testbed/sympy/matrices/expressions/tests/test_applyfunc.py
/testbed/sympy/matrices/expressions/tests/test_blockmatrix.py
/testbed/sympy/matrices/expressions/tests/test_companion.py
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
/testbed/sympy/matrices/expressions/tests/test_permutation.py
/testbed/sympy/matrices/expressions/tests/test_sets.py
/testbed/sympy/matrices/expressions/tests/test_slice.py
/testbed/sympy/matrices/expressions/tests/test_special.py
/testbed/sympy/matrices/expressions/tests/test_trace.py
/testbed/sympy/matrices/expressions/tests/test_transpose.py
/testbed/sympy/matrices/expressions/trace.py
/testbed/sympy/matrices/expressions/transpose.py
/testbed/sympy/matrices/graph.py
/testbed/sympy/matrices/immutable.py
/testbed/sympy/matrices/inverse.py
/testbed/sympy/matrices/matrices.py
/testbed/sympy/matrices/normalforms.py
/testbed/sympy/matrices/reductions.py
/testbed/sympy/matrices/solvers.py
/testbed/sympy/matrices/sparse.py
/testbed/sympy/matrices/sparsetools.py
/testbed/sympy/matrices/subspaces.py
/testbed/sympy/matrices/tests/__init__.py
/testbed/sympy/matrices/tests/test_commonmatrix.py
/testbed/sympy/matrices/tests/test_decompositions.py
/testbed/sympy/matrices/tests/test_densearith.py
/testbed/sympy/matrices/tests/test_densesolve.py
/testbed/sympy/matrices/tests/test_densetools.py
/testbed/sympy/matrices/tests/test_determinant.py
/testbed/sympy/matrices/tests/test_eigen.py
/testbed/sympy/matrices/tests/test_graph.py
/testbed/sympy/matrices/tests/test_immutable.py
/testbed/sympy/matrices/tests/test_interactions.py
/testbed/sympy/matrices/tests/test_matrices.py
/testbed/sympy/matrices/tests/test_normalforms.py
/testbed/sympy/matrices/tests/test_reductions.py
/testbed/sympy/matrices/tests/test_solvers.py
/testbed/sympy/matrices/tests/test_sparse.py
/testbed/sympy/matrices/tests/test_sparsetools.py
/testbed/sympy/matrices/tests/test_subspaces.py
/testbed/sympy/matrices/utilities.py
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
/testbed/sympy/ntheory/digits.py
/testbed/sympy/ntheory/ecm.py
/testbed/sympy/ntheory/egyptian_fraction.py
/testbed/sympy/ntheory/elliptic_curve.py
/testbed/sympy/ntheory/factor_.py
/testbed/sympy/ntheory/generate.py
/testbed/sympy/ntheory/modular.py
/testbed/sympy/ntheory/multinomial.py
/testbed/sympy/ntheory/partitions_.py
/testbed/sympy/ntheory/primetest.py
/testbed/sympy/ntheory/qs.py
/testbed/sympy/ntheory/residue_ntheory.py
/testbed/sympy/ntheory/tests/__init__.py
/testbed/sympy/ntheory/tests/test_bbp_pi.py
/testbed/sympy/ntheory/tests/test_continued_fraction.py
/testbed/sympy/ntheory/tests/test_digits.py
/testbed/sympy/ntheory/tests/test_ecm.py
/testbed/sympy/ntheory/tests/test_egyptian_fraction.py
/testbed/sympy/ntheory/tests/test_elliptic_curve.py
/testbed/sympy/ntheory/tests/test_factor_.py
/testbed/sympy/ntheory/tests/test_generate.py
/testbed/sympy/ntheory/tests/test_modular.py
/testbed/sympy/ntheory/tests/test_multinomial.py
/testbed/sympy/ntheory/tests/test_partitions.py
/testbed/sympy/ntheory/tests/test_primetest.py
/testbed/sympy/ntheory/tests/test_qs.py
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
/testbed/sympy/parsing/c/__init__.py
/testbed/sympy/parsing/c/c_parser.py
/testbed/sympy/parsing/fortran/__init__.py
/testbed/sympy/parsing/fortran/fortran_parser.py
/testbed/sympy/parsing/latex/__init__.py
/testbed/sympy/parsing/latex/_antlr/__init__.py
/testbed/sympy/parsing/latex/_antlr/latexlexer.py
/testbed/sympy/parsing/latex/_antlr/latexparser.py
/testbed/sympy/parsing/latex/_build_latex_antlr.py
/testbed/sympy/parsing/latex/_parse_latex_antlr.py
/testbed/sympy/parsing/latex/errors.py
/testbed/sympy/parsing/mathematica.py
/testbed/sympy/parsing/maxima.py
/testbed/sympy/parsing/sym_expr.py
/testbed/sympy/parsing/sympy_parser.py
/testbed/sympy/parsing/tests/__init__.py
/testbed/sympy/parsing/tests/test_ast_parser.py
/testbed/sympy/parsing/tests/test_autolev.py
/testbed/sympy/parsing/tests/test_c_parser.py
/testbed/sympy/parsing/tests/test_fortran_parser.py
/testbed/sympy/parsing/tests/test_implicit_multiplication_application.py
/testbed/sympy/parsing/tests/test_latex.py
/testbed/sympy/parsing/tests/test_latex_deps.py
/testbed/sympy/parsing/tests/test_mathematica.py
/testbed/sympy/parsing/tests/test_maxima.py
/testbed/sympy/parsing/tests/test_sym_expr.py
/testbed/sympy/parsing/tests/test_sympy_parser.py
/testbed/sympy/physics/__init__.py
/testbed/sympy/physics/continuum_mechanics/__init__.py
/testbed/sympy/physics/continuum_mechanics/beam.py
/testbed/sympy/physics/continuum_mechanics/tests/__init__.py
/testbed/sympy/physics/continuum_mechanics/tests/test_beam.py
/testbed/sympy/physics/control/__init__.py
/testbed/sympy/physics/control/lti.py
/testbed/sympy/physics/control/tests/__init__.py
/testbed/sympy/physics/control/tests/test_lti.py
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
/testbed/sympy/physics/mechanics/tests/test_kane4.py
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
/testbed/sympy/physics/optics/polarization.py
/testbed/sympy/physics/optics/tests/__init__.py
/testbed/sympy/physics/optics/tests/test_gaussopt.py
/testbed/sympy/physics/optics/tests/test_medium.py
/testbed/sympy/physics/optics/tests/test_polarization.py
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
/testbed/sympy/physics/units/definitions/__init__.py
/testbed/sympy/physics/units/definitions/dimension_definitions.py
/testbed/sympy/physics/units/definitions/unit_definitions.py
/testbed/sympy/physics/units/dimensions.py
/testbed/sympy/physics/units/prefixes.py
/testbed/sympy/physics/units/quantities.py
/testbed/sympy/physics/units/systems/__init__.py
/testbed/sympy/physics/units/systems/cgs.py
/testbed/sympy/physics/units/systems/length_weight_time.py
/testbed/sympy/physics/units/systems/mks.py
/testbed/sympy/physics/units/systems/mksa.py
/testbed/sympy/physics/units/systems/natural.py
/testbed/sympy/physics/units/systems/si.py
/testbed/sympy/physics/units/tests/__init__.py
/testbed/sympy/physics/units/tests/test_dimensions.py
/testbed/sympy/physics/units/tests/test_dimensionsystem.py
/testbed/sympy/physics/units/tests/test_prefixes.py
/testbed/sympy/physics/units/tests/test_quantities.py
/testbed/sympy/physics/units/tests/test_unit_system_cgs_gauss.py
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
/testbed/sympy/plotting/intervalmath/interval_membership.py
/testbed/sympy/plotting/intervalmath/lib_interval.py
/testbed/sympy/plotting/intervalmath/tests/__init__.py
/testbed/sympy/plotting/intervalmath/tests/test_interval_functions.py
/testbed/sympy/plotting/intervalmath/tests/test_interval_membership.py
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
/testbed/sympy/plotting/tests/test_experimental_lambdify.py
/testbed/sympy/plotting/tests/test_plot.py
/testbed/sympy/plotting/tests/test_plot_implicit.py
/testbed/sympy/plotting/tests/test_textplot.py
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
/testbed/sympy/polys/domainmatrix.py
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
/testbed/sympy/polys/domains/gaussiandomains.py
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
/testbed/sympy/polys/matrices/__init__.py
/testbed/sympy/polys/matrices/ddm.py
/testbed/sympy/polys/matrices/dense.py
/testbed/sympy/polys/matrices/domainmatrix.py
/testbed/sympy/polys/matrices/eigen.py
/testbed/sympy/polys/matrices/exceptions.py
/testbed/sympy/polys/matrices/linsolve.py
/testbed/sympy/polys/matrices/sdm.py
/testbed/sympy/polys/matrices/tests/__init__.py
/testbed/sympy/polys/matrices/tests/test_ddm.py
/testbed/sympy/polys/matrices/tests/test_dense.py
/testbed/sympy/polys/matrices/tests/test_domainmatrix.py
/testbed/sympy/polys/matrices/tests/test_eigen.py
/testbed/sympy/polys/matrices/tests/test_linsolve.py
/testbed/sympy/polys/matrices/tests/test_sdm.py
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
/testbed/sympy/printing/c.py
/testbed/sympy/printing/ccode.py
/testbed/sympy/printing/codeprinter.py
/testbed/sympy/printing/conventions.py
/testbed/sympy/printing/cxx.py
/testbed/sympy/printing/cxxcode.py
/testbed/sympy/printing/defaults.py
/testbed/sympy/printing/dot.py
/testbed/sympy/printing/fcode.py
/testbed/sympy/printing/fortran.py
/testbed/sympy/printing/glsl.py
/testbed/sympy/printing/gtk.py
/testbed/sympy/printing/jscode.py
/testbed/sympy/printing/julia.py
/testbed/sympy/printing/lambdarepr.py
/testbed/sympy/printing/latex.py
/testbed/sympy/printing/llvmjitcode.py
/testbed/sympy/printing/maple.py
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
/testbed/sympy/printing/tests/test_c.py
/testbed/sympy/printing/tests/test_codeprinter.py
/testbed/sympy/printing/tests/test_conventions.py
/testbed/sympy/printing/tests/test_cxx.py
/testbed/sympy/printing/tests/test_dot.py
/testbed/sympy/printing/tests/test_fortran.py
/testbed/sympy/printing/tests/test_glsl.py
/testbed/sympy/printing/tests/test_gtk.py
/testbed/sympy/printing/tests/test_jscode.py
/testbed/sympy/printing/tests/test_julia.py
/testbed/sympy/printing/tests/test_lambdarepr.py
/testbed/sympy/printing/tests/test_latex.py
/testbed/sympy/printing/tests/test_llvmjit.py
/testbed/sympy/printing/tests/test_maple.py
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
/testbed/sympy/printing/tests/test_tree.py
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
/testbed/sympy/series/aseries.py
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
/testbed/sympy/series/tests/test_aseries.py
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
/testbed/sympy/sets/handlers/comparison.py
/testbed/sympy/sets/handlers/functions.py
/testbed/sympy/sets/handlers/intersection.py
/testbed/sympy/sets/handlers/issubset.py
/testbed/sympy/sets/handlers/mul.py
/testbed/sympy/sets/handlers/power.py
/testbed/sympy/sets/handlers/union.py
/testbed/sympy/sets/ordinals.py
/testbed/sympy/sets/powerset.py
/testbed/sympy/sets/setexpr.py
/testbed/sympy/sets/sets.py
/testbed/sympy/sets/tests/__init__.py
/testbed/sympy/sets/tests/test_conditionset.py
/testbed/sympy/sets/tests/test_contains.py
/testbed/sympy/sets/tests/test_fancysets.py
/testbed/sympy/sets/tests/test_ordinals.py
/testbed/sympy/sets/tests/test_powerset.py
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
/testbed/sympy/solvers/diophantine/__init__.py
/testbed/sympy/solvers/diophantine/diophantine.py
/testbed/sympy/solvers/diophantine/tests/__init__.py
/testbed/sympy/solvers/diophantine/tests/test_diophantine.py
/testbed/sympy/solvers/inequalities.py
/testbed/sympy/solvers/ode/__init__.py
/testbed/sympy/solvers/ode/ode.py
/testbed/sympy/solvers/ode/single.py
/testbed/sympy/solvers/ode/subscheck.py
/testbed/sympy/solvers/ode/systems.py
/testbed/sympy/solvers/ode/tests/__init__.py
/testbed/sympy/solvers/ode/tests/test_lie_group.py
/testbed/sympy/solvers/ode/tests/test_ode.py
/testbed/sympy/solvers/ode/tests/test_single.py
/testbed/sympy/solvers/ode/tests/test_subscheck.py
/testbed/sympy/solvers/ode/tests/test_systems.py
/testbed/sympy/solvers/pde.py
/testbed/sympy/solvers/polysys.py
/testbed/sympy/solvers/recurr.py
/testbed/sympy/solvers/solvers.py
/testbed/sympy/solvers/solveset.py
/testbed/sympy/solvers/tests/__init__.py
/testbed/sympy/solvers/tests/test_constantsimp.py
/testbed/sympy/solvers/tests/test_decompogen.py
/testbed/sympy/solvers/tests/test_inequalities.py
/testbed/sympy/solvers/tests/test_numeric.py
/testbed/sympy/solvers/tests/test_pde.py
/testbed/sympy/solvers/tests/test_polysys.py
/testbed/sympy/solvers/tests/test_recurr.py
/testbed/sympy/solvers/tests/test_solvers.py
/testbed/sympy/solvers/tests/test_solveset.py
/testbed/sympy/stats/__init__.py
/testbed/sympy/stats/compound_rv.py
/testbed/sympy/stats/crv.py
/testbed/sympy/stats/crv_types.py
/testbed/sympy/stats/drv.py
/testbed/sympy/stats/drv_types.py
/testbed/sympy/stats/error_prop.py
/testbed/sympy/stats/frv.py
/testbed/sympy/stats/frv_types.py
/testbed/sympy/stats/joint_rv.py
/testbed/sympy/stats/joint_rv_types.py
/testbed/sympy/stats/matrix_distributions.py
/testbed/sympy/stats/random_matrix.py
/testbed/sympy/stats/random_matrix_models.py
/testbed/sympy/stats/rv.py
/testbed/sympy/stats/rv_interface.py
/testbed/sympy/stats/sampling/__init__.py
/testbed/sympy/stats/sampling/sample_numpy.py
/testbed/sympy/stats/sampling/sample_pymc3.py
/testbed/sympy/stats/sampling/sample_scipy.py
/testbed/sympy/stats/sampling/tests/__init__.py
/testbed/sympy/stats/sampling/tests/test_sample_continuous_rv.py
/testbed/sympy/stats/sampling/tests/test_sample_discrete_rv.py
/testbed/sympy/stats/sampling/tests/test_sample_finite_rv.py
/testbed/sympy/stats/stochastic_process.py
/testbed/sympy/stats/stochastic_process_types.py
/testbed/sympy/stats/symbolic_multivariate_probability.py
/testbed/sympy/stats/symbolic_probability.py
/testbed/sympy/stats/tests/__init__.py
/testbed/sympy/stats/tests/test_compound_rv.py
/testbed/sympy/stats/tests/test_continuous_rv.py
/testbed/sympy/stats/tests/test_discrete_rv.py
/testbed/sympy/stats/tests/test_error_prop.py
/testbed/sympy/stats/tests/test_finite_rv.py
/testbed/sympy/stats/tests/test_joint_rv.py
/testbed/sympy/stats/tests/test_matrix_distributions.py
/testbed/sympy/stats/tests/test_mix.py
/testbed/sympy/stats/tests/test_random_matrix.py
/testbed/sympy/stats/tests/test_rv.py
/testbed/sympy/stats/tests/test_stochastic_process.py
/testbed/sympy/stats/tests/test_symbolic_multivariate.py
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
/testbed/sympy/tensor/array/array_comprehension.py
/testbed/sympy/tensor/array/array_derivatives.py
/testbed/sympy/tensor/array/arrayop.py
/testbed/sympy/tensor/array/dense_ndim_array.py
/testbed/sympy/tensor/array/expressions/__init__.py
/testbed/sympy/tensor/array/expressions/array_expressions.py
/testbed/sympy/tensor/array/expressions/arrayexpr_derivatives.py
/testbed/sympy/tensor/array/expressions/conv_array_to_matrix.py
/testbed/sympy/tensor/array/expressions/conv_indexed_to_array.py
/testbed/sympy/tensor/array/expressions/conv_matrix_to_array.py
/testbed/sympy/tensor/array/expressions/tests/__init__.py
/testbed/sympy/tensor/array/expressions/tests/test_array_expressions.py
/testbed/sympy/tensor/array/expressions/tests/test_arrayexpr_derivatives.py
/testbed/sympy/tensor/array/expressions/tests/test_as_explicit.py
/testbed/sympy/tensor/array/expressions/tests/test_convert_array_to_matrix.py
/testbed/sympy/tensor/array/expressions/tests/test_convert_index_to_array.py
/testbed/sympy/tensor/array/expressions/tests/test_convert_matrix_to_array.py
/testbed/sympy/tensor/array/expressions/utils.py
/testbed/sympy/tensor/array/mutable_ndim_array.py
/testbed/sympy/tensor/array/ndim_array.py
/testbed/sympy/tensor/array/sparse_ndim_array.py
/testbed/sympy/tensor/array/tests/__init__.py
/testbed/sympy/tensor/array/tests/test_array_comprehension.py
/testbed/sympy/tensor/array/tests/test_array_derivatives.py
/testbed/sympy/tensor/array/tests/test_arrayop.py
/testbed/sympy/tensor/array/tests/test_immutable_ndim_array.py
/testbed/sympy/tensor/array/tests/test_mutable_ndim_array.py
/testbed/sympy/tensor/array/tests/test_ndim_array.py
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
/testbed/sympy/testing/__init__.py
/testbed/sympy/testing/benchmarking.py
/testbed/sympy/testing/matrices.py
/testbed/sympy/testing/pytest.py
/testbed/sympy/testing/quality_unicode.py
/testbed/sympy/testing/randtest.py
/testbed/sympy/testing/runtests.py
/testbed/sympy/testing/tests/__init__.py
/testbed/sympy/testing/tests/diagnose_imports.py
/testbed/sympy/testing/tests/test_code_quality.py
/testbed/sympy/testing/tests/test_module_imports.py
/testbed/sympy/testing/tests/test_pytest.py
/testbed/sympy/testing/tmpfiles.py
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
/testbed/sympy/utilities/matchpy_connector.py
/testbed/sympy/utilities/mathml/__init__.py
/testbed/sympy/utilities/memoization.py
/testbed/sympy/utilities/misc.py
/testbed/sympy/utilities/pkgdata.py
/testbed/sympy/utilities/pytest.py
/testbed/sympy/utilities/quality_unicode.py
/testbed/sympy/utilities/randtest.py
/testbed/sympy/utilities/runtests.py
/testbed/sympy/utilities/source.py
/testbed/sympy/utilities/tests/__init__.py
/testbed/sympy/utilities/tests/test_autowrap.py
/testbed/sympy/utilities/tests/test_codegen.py
/testbed/sympy/utilities/tests/test_codegen_julia.py
/testbed/sympy/utilities/tests/test_codegen_octave.py
/testbed/sympy/utilities/tests/test_codegen_rust.py
/testbed/sympy/utilities/tests/test_decorator.py
/testbed/sympy/utilities/tests/test_deprecated.py
/testbed/sympy/utilities/tests/test_enumerative.py
/testbed/sympy/utilities/tests/test_iterables.py
/testbed/sympy/utilities/tests/test_lambdify.py
/testbed/sympy/utilities/tests/test_matchpy_connector.py
/testbed/sympy/utilities/tests/test_misc.py
/testbed/sympy/utilities/tests/test_pickling.py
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
/testbed/sympy/vector/implicitregion.py
/testbed/sympy/vector/integrals.py
/testbed/sympy/vector/operators.py
/testbed/sympy/vector/orienters.py
/testbed/sympy/vector/parametricregion.py
/testbed/sympy/vector/point.py
/testbed/sympy/vector/scalar.py
/testbed/sympy/vector/tests/__init__.py
/testbed/sympy/vector/tests/test_coordsysrect.py
/testbed/sympy/vector/tests/test_dyadic.py
/testbed/sympy/vector/tests/test_field_functions.py
/testbed/sympy/vector/tests/test_functions.py
/testbed/sympy/vector/tests/test_implicitregion.py
/testbed/sympy/vector/tests/test_integrals.py
/testbed/sympy/vector/tests/test_operators.py
/testbed/sympy/vector/tests/test_parametricregion.py
/testbed/sympy/vector/tests/test_printing.py
/testbed/sympy/vector/tests/test_vector.py
/testbed/sympy/vector/vector.py
```

---

## STEP 3

### RESPONSE
```
Now, let's look for files related to the SingularityFunction and the printing issue mentioned in the PR description. Based on the error, we need to find where the `_print_SingularityFunction` method is defined in the printing/latex.py file:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2 A Printer which converts an expression into its LaTeX equivalent.
     3 """
     4 
     5 from typing import Any, Dict
     6 
     7 import itertools
     8 
     9 from sympy.core import Add, Float, Mod, Mul, Number, S, Symbol
    10 from sympy.core.alphabets import greeks
    11 from sympy.core.containers import Tuple
    12 from sympy.core.function import _coeff_isneg, AppliedUndef, Derivative
    13 from sympy.core.operations import AssocOp
    14 from sympy.core.sympify import SympifyError
    15 from sympy.logic.boolalg import true
    16 
    17 # sympy.printing imports
    18 from sympy.printing.precedence import precedence_traditional
    19 from sympy.printing.printer import Printer, print_function
    20 from sympy.printing.conventions import split_super_sub, requires_partial
    21 from sympy.printing.precedence import precedence, PRECEDENCE
    22 
    23 import mpmath.libmp as mlib
    24 from mpmath.libmp import prec_to_dps
    25 
    26 from sympy.core.compatibility import default_sort_key
    27 from sympy.utilities.iterables import has_variety
    28 
    29 import re
    30 
    31 # Hand-picked functions which can be used directly in both LaTeX and MathJax
    32 # Complete list at
    33 # https://docs.mathjax.org/en/latest/tex.html#supported-latex-commands
    34 # This variable only contains those functions which sympy uses.
    35 accepted_latex_functions = ['arcsin', 'arccos', 'arctan', 'sin', 'cos', 'tan',
    36                             'sinh', 'cosh', 'tanh', 'sqrt', 'ln', 'log', 'sec',
    37                             'csc', 'cot', 'coth', 're', 'im', 'frac', 'root',
    38                             'arg',
    39                             ]
    40 
    41 tex_greek_dictionary = {
    42     'Alpha': 'A',
    43     'Beta': 'B',
    44     'Gamma': r'\Gamma',
    45     'Delta': r'\Delta',
    46     'Epsilon': 'E',
    47     'Zeta': 'Z',
    48     'Eta': 'H',
    49     'Theta': r'\Theta',
    50     'Iota': 'I',
    51     'Kappa': 'K',
    52     'Lambda': r'\Lambda',
    53     'Mu': 'M',
    54     'Nu': 'N',
    55     'Xi': r'\Xi',
    56     'omicron': 'o',
    57     'Omicron': 'O',
    58     'Pi': r'\Pi',
    59     'Rho': 'P',
    60     'Sigma': r'\Sigma',
    61     'Tau': 'T',
    62     'Upsilon': r'\Upsilon',
    63     'Phi': r'\Phi',
    64     'Chi': 'X',
    65     'Psi': r'\Psi',
    66     'Omega': r'\Omega',
    67     'lamda': r'\lambda',
    68     'Lamda': r'\Lambda',
    69     'khi': r'\chi',
    70     'Khi': r'X',
    71     'varepsilon': r'\varepsilon',
    72     'varkappa': r'\varkappa',
    73     'varphi': r'\varphi',
    74     'varpi': r'\varpi',
    75     'varrho': r'\varrho',
    76     'varsigma': r'\varsigma',
    77     'vartheta': r'\vartheta',
    78 }
    79 
    80 other_symbols = {'aleph', 'beth', 'daleth', 'gimel', 'ell', 'eth', 'hbar',
    81                      'hslash', 'mho', 'wp'}
    82 
    83 # Variable name modifiers
    84 modifier_dict = {
    85     # Accents
    86     'mathring': lambda s: r'\mathring{'+s+r'}',
    87     'ddddot': lambda s: r'\ddddot{'+s+r'}',
    88     'dddot': lambda s: r'\dddot{'+s+r'}',
    89     'ddot': lambda s: r'\ddot{'+s+r'}',
    90     'dot': lambda s: r'\dot{'+s+r'}',
    91     'check': lambda s: r'\check{'+s+r'}',
    92     'breve': lambda s: r'\breve{'+s+r'}',
    93     'acute': lambda s: r'\acute{'+s+r'}',
    94     'grave': lambda s: r'\grave{'+s+r'}',
    95     'tilde': lambda s: r'\tilde{'+s+r'}',
    96     'hat': lambda s: r'\hat{'+s+r'}',
    97     'bar': lambda s: r'\bar{'+s+r'}',
    98     'vec': lambda s: r'\vec{'+s+r'}',
    99     'prime': lambda s: "{"+s+"}'",
   100     'prm': lambda s: "{"+s+"}'",
   101     # Faces
   102     'bold': lambda s: r'\boldsymbol{'+s+r'}',
   103     'bm': lambda s: r'\boldsymbol{'+s+r'}',
   104     'cal': lambda s: r'\mathcal{'+s+r'}',
   105     'scr': lambda s: r'\mathscr{'+s+r'}',
   106     'frak': lambda s: r'\mathfrak{'+s+r'}',
   107     # Brackets
   108     'norm': lambda s: r'\left\|{'+s+r'}\right\|',
   109     'avg': lambda s: r'\left\langle{'+s+r'}\right\rangle',
   110     'abs': lambda s: r'\left|{'+s+r'}\right|',
   111     'mag': lambda s: r'\left|{'+s+r'}\right|',
   112 }
   113 
   114 greek_letters_set = frozenset(greeks)
   115 
   116 _between_two_numbers_p = (
   117     re.compile(r'[0-9][} ]*$'),  # search
   118     re.compile(r'[{ ]*[-+0-9]'),  # match
   119 )
   120 
   121 
   122 def latex_escape(s):
   123 ... eliding lines 123-134 ...
   135 
   136 
   137 class LatexPrinter(Printer):
   138     printmethod = "_latex"
   139 
   140     _default_settings = {
   141         "full_prec": False,
   142         "fold_frac_powers": False,
   143         "fold_func_brackets": False,
   144         "fold_short_frac": None,
   145         "inv_trig_style": "abbreviated",
   146         "itex": False,
   147         "ln_notation": False,
   148         "long_frac_ratio": None,
   149         "mat_delim": "[",
   150         "mat_str": None,
   151         "mode": "plain",
   152         "mul_symbol": None,
   153         "order": None,
   154         "symbol_names": {},
   155         "root_notation": True,
   156         "mat_symbol_style": "plain",
   157         "imaginary_unit": "i",
   158         "gothic_re_im": False,
   159         "decimal_separator": "period",
   160         "perm_cyclic": True,
   161         "parenthesize_super": True,
   162         "min": None,
   163         "max": None,
   164     }  # type: Dict[str, Any]
   165 
   166     def __init__(self, settings=None):
   167 ... eliding lines 167-220 ...
   221 
   222     def _add_parens(self, s):
   223         return r"\left({}\right)".format(s)
   224 
   225     # TODO: merge this with the above, which requires a lot of test changes
   226     def _add_parens_lspace(self, s):
   227         return r"\left( {}\right)".format(s)
   228 
   229     def parenthesize(self, item, level, is_neg=False, strict=False):
   230 ... eliding lines 230-237 ...
   238 
   239     def parenthesize_super(self, s):
   240 ... eliding lines 240-251 ...
   252 
   253     def doprint(self, expr):
   254 ... eliding lines 254-264 ...
   265 
   266     def _needs_brackets(self, expr):
   267 ... eliding lines 267-274 ...
   275 
   276     def _needs_function_brackets(self, expr):
   277 ... eliding lines 277-297 ...
   298 
   299     def _needs_mul_brackets(self, expr, first=False, last=False):
   300 ... eliding lines 300-326 ...
   327 
   328     def _needs_add_brackets(self, expr):
   329 ... eliding lines 329-340 ...
   341 
   342     def _mul_is_clean(self, expr):
   343         for arg in expr.args:
   344             if arg.is_Function:
   345                 return False
   346         return True
   347 
   348     def _pow_is_clean(self, expr):
   349         return not self._needs_brackets(expr.base)
   350 
   351     def _do_exponent(self, expr, exp):
   352         if exp is not None:
   353             return r"\left(%s\right)^{%s}" % (expr, exp)
   354         else:
   355             return expr
   356 
   357     def _print_Basic(self, expr):
   358         ls = [self._print(o) for o in expr.args]
   359         return self._deal_with_super_sub(expr.__class__.__name__) + \
   360             r"\left(%s\right)" % ", ".join(ls)
   361 
   362     def _print_bool(self, e):
   363         return r"\text{%s}" % e
   364 
   365     _print_BooleanTrue = _print_bool
   366     _print_BooleanFalse = _print_bool
   367 
   368     def _print_NoneType(self, e):
   369         return r"\text{%s}" % e
   370 
   371     def _print_Add(self, expr, order=None):
   372 ... eliding lines 372-388 ...
   389 
   390     def _print_Cycle(self, expr):
   391 ... eliding lines 391-404 ...
   405 
   406     def _print_Permutation(self, expr):
   407 ... eliding lines 407-433 ...
   434 
   435 
   436     def _print_AppliedPermutation(self, expr):
   437         perm, var = expr.args
   438         return r"\sigma_{%s}(%s)" % (self._print(perm), self._print(var))
   439 
   440     def _print_Float(self, expr):
   441         # Based off of that in StrPrinter
   442 ... eliding lines 442-468 ...
   469 
   470     def _print_Cross(self, expr):
   471         vec1 = expr._expr1
   472         vec2 = expr._expr2
   473         return r"%s \times %s" % (self.parenthesize(vec1, PRECEDENCE['Mul']),
   474                                   self.parenthesize(vec2, PRECEDENCE['Mul']))
   475 
   476     def _print_Curl(self, expr):
   477         vec = expr._expr
   478         return r"\nabla\times %s" % self.parenthesize(vec, PRECEDENCE['Mul'])
   479 
   480     def _print_Divergence(self, expr):
   481         vec = expr._expr
   482         return r"\nabla\cdot %s" % self.parenthesize(vec, PRECEDENCE['Mul'])
   483 
   484     def _print_Dot(self, expr):
   485         vec1 = expr._expr1
   486         vec2 = expr._expr2
   487         return r"%s \cdot %s" % (self.parenthesize(vec1, PRECEDENCE['Mul']),
   488                                  self.parenthesize(vec2, PRECEDENCE['Mul']))
   489 
   490     def _print_Gradient(self, expr):
   491         func = expr._expr
   492         return r"\nabla %s" % self.parenthesize(func, PRECEDENCE['Mul'])
   493 
   494     def _print_Laplacian(self, expr):
   495         func = expr._expr
   496         return r"\triangle %s" % self.parenthesize(func, PRECEDENCE['Mul'])
   497 
   498     def _print_Mul(self, expr):
   499 ... eliding lines 499-611 ...
   506 ... eliding lines 506-519 ...
   522 ... eliding lines 522-540 ...
   612 
   613     def _print_Pow(self, expr):
   614         # Treat x**Rational(1,n) as special case
   615 ... eliding lines 615-654 ...
   655 
   656     def _helper_print_standard_power(self, expr, template):
   657 ... eliding lines 657-669 ...
   670 
   671     def _print_UnevaluatedExpr(self, expr):
   672         return self._print(expr.args[0])
   673 
   674     def _print_Sum(self, expr):
   675 ... eliding lines 675-691 ...
   692 
   693     def _print_Product(self, expr):
   694 ... eliding lines 694-710 ...
   711 
   712     def _print_BasisDependent(self, expr):
   713 ... eliding lines 713-740 ...
   741 
   742     def _print_Indexed(self, expr):
   743         tex_base = self._print(expr.base)
   744         tex = '{'+tex_base+'}'+'_{%s}' % ','.join(
   745             map(self._print, expr.indices))
   746         return tex
   747 
   748     def _print_IndexedBase(self, expr):
   749         return self._print(expr.label)
   750 
   751     def _print_Derivative(self, expr):
   752 ... eliding lines 752-782 ...
   783 
   784     def _print_Subs(self, subs):
   785 ... eliding lines 785-792 ...
   793 
   794     def _print_Integral(self, expr):
   795 ... eliding lines 795-827 ...
   828 
   829     def _print_Limit(self, expr):
   830 ... eliding lines 830-841 ...
   842 
   843     def _hprint_Function(self, func):
   844 ... eliding lines 844-858 ...
   859 
   860     def _print_Function(self, expr, exp=None):
   861 ... eliding lines 861-934 ...
   935 
   936     def _print_UndefinedFunction(self, expr):
   937         return self._hprint_Function(str(expr))
   938 
   939     def _print_ElementwiseApplyFunction(self, expr):
   940         return r"{%s}_{\circ}\left({%s}\right)" % (
   941             self._print(expr.function),
   942             self._print(expr.expr),
   943         )
   944 
   945     @property
   946     def _special_function_classes(self):
   947 ... eliding lines 947-957 ...
   958 
   959     def _print_FunctionClass(self, expr):
   960         for cls in self._special_function_classes:
   961             if issubclass(expr, cls) and expr.__name__ == cls.__name__:
   962                 return self._special_function_classes[cls]
   963         return self._hprint_Function(str(expr))
   964 
   965     def _print_Lambda(self, expr):
   966 ... eliding lines 966-975 ...
   976 
   977     def _print_IdentityFunction(self, expr):
   978         return r"\left( x \mapsto x \right)"
   979 
   980     def _hprint_variadic_function(self, expr, exp=None):
   981 ... eliding lines 981-988 ...
   989 
   990     _print_Min = _print_Max = _hprint_variadic_function
   991 
   992     def _print_floor(self, expr, exp=None):
   993 ... eliding lines 993-998 ...
   999 
  1000     def _print_ceiling(self, expr, exp=None):
  1001 ... eliding lines 1001-1006 ...
  1007 
  1008     def _print_log(self, expr, exp=None):
  1009 ... eliding lines 1009-1017 ...
  1018 
  1019     def _print_Abs(self, expr, exp=None):
  1020 ... eliding lines 1020-1025 ...
  1026     _print_Determinant = _print_Abs
  1027 
  1028     def _print_re(self, expr, exp=None):
  1029 ... eliding lines 1029-1034 ...
  1035 
  1036     def _print_im(self, expr, exp=None):
  1037 ... eliding lines 1037-1042 ...
  1043 
  1044     def _print_Not(self, e):
  1045 ... eliding lines 1045-1053 ...
  1054 
  1055     def _print_LogOp(self, args, char):
  1056 ... eliding lines 1056-1068 ...
  1069 
  1070     def _print_And(self, e):
  1071         args = sorted(e.args, key=default_sort_key)
  1072         return self._print_LogOp(args, r"\wedge")
  1073 
  1074     def _print_Or(self, e):
  1075         args = sorted(e.args, key=default_sort_key)
  1076         return self._print_LogOp(args, r"\vee")
  1077 
  1078     def _print_Xor(self, e):
  1079         args = sorted(e.args, key=default_sort_key)
  1080         return self._print_LogOp(args, r"\veebar")
  1081 
  1082     def _print_Implies(self, e, altchar=None):
  1083         return self._print_LogOp(e.args, altchar or r"\Rightarrow")
  1084 
  1085     def _print_Equivalent(self, e, altchar=None):
  1086         args = sorted(e.args, key=default_sort_key)
  1087         return self._print_LogOp(args, altchar or r"\Leftrightarrow")
  1088 
  1089     def _print_conjugate(self, expr, exp=None):
  1090 ... eliding lines 1090-1095 ...
  1096 
  1097     def _print_polar_lift(self, expr, exp=None):
  1098 ... eliding lines 1098-1104 ...
  1105 
  1106     def _print_ExpBase(self, expr, exp=None):
  1107         # TODO should exp_polar be printed differently?
  1108         #      what about exp_polar(0), exp_polar(1)?
  1109         tex = r"e^{%s}" % self._print(expr.args[0])
  1110         return self._do_exponent(tex, exp)
  1111 
  1112     def _print_Exp1(self, expr, exp=None):
  1113         return "e"
  1114 
  1115     def _print_elliptic_k(self, expr, exp=None):
  1116         tex = r"\left(%s\right)" % self._print(expr.args[0])
  1117         if exp is not None:
  1118             return r"K^{%s}%s" % (exp, tex)
  1119         else:
  1120             return r"K%s" % tex
  1121 
  1122     def _print_elliptic_f(self, expr, exp=None):
  1123 ... eliding lines 1123-1128 ...
  1129 
  1130     def _print_elliptic_e(self, expr, exp=None):
  1131 ... eliding lines 1131-1139 ...
  1140 
  1141     def _print_elliptic_pi(self, expr, exp=None):
  1142 ... eliding lines 1142-1152 ...
  1153 
  1154     def _print_beta(self, expr, exp=None):
  1155 ... eliding lines 1155-1161 ...
  1162 
  1163     def _print_betainc(self, expr, exp=None, operator='B'):
  1164 ... eliding lines 1164-1170 ...
  1171 
  1172     def _print_betainc_regularized(self, expr, exp=None):
  1173         return self._print_betainc(expr, exp, operator='I')
  1174 
  1175     def _print_uppergamma(self, expr, exp=None):
  1176 ... eliding lines 1176-1182 ...
  1183 
  1184     def _print_lowergamma(self, expr, exp=None):
  1185 ... eliding lines 1185-1191 ...
  1192 
  1193     def _hprint_one_arg_func(self, expr, exp=None):
  1194 ... eliding lines 1194-1199 ...
  1200 
  1201     _print_gamma = _hprint_one_arg_func
  1202 
  1203     def _print_Chi(self, expr, exp=None):
  1204 ... eliding lines 1204-1209 ...
  1210 
  1211     def _print_expint(self, expr, exp=None):
  1212 ... eliding lines 1212-1218 ...
<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's search for the SingularityFunction in the latex.py file:
```

### ACTION
```
grep -n "_print_SingularityFunction" /testbed/sympy/printing/latex.py
```

### OBSERVATION
```
1971:    def _print_SingularityFunction(self, expr):
```

---

## STEP 5

### RESPONSE
```
Now let's look at the implementation of this method:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py --view_range 1970 1980
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/latex.py:
  1970	
  1971	    def _print_SingularityFunction(self, expr):
  1972	        shift = self._print(expr.args[0] - expr.args[1])
  1973	        power = self._print(expr.args[2])
  1974	        tex = r"{\left\langle %s \right\rangle}^{%s}" % (shift, power)
  1975	        return tex
  1976	
  1977	    def _print_Heaviside(self, expr, exp=None):
  1978	        tex = r"\theta\left(%s\right)" % self._print(expr.args[0])
  1979	        if exp:
  1980	            tex = r"\left(%s\right)^{%s}" % (tex, exp)
```

---

## STEP 6

### RESPONSE
```
Let's also look at the `_print_Function` method to understand how the `exp` parameter is passed:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py --view_range 860 870
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/latex.py:
   860	    def _print_Function(self, expr, exp=None):
   861	        r'''
   862	        Render functions to LaTeX, handling functions that LaTeX knows about
   863	        e.g., sin, cos, ... by using the proper LaTeX command (\sin, \cos, ...).
   864	        For single-letter function names, render them as regular LaTeX math
   865	        symbols. For multi-letter function names that LaTeX does not know
   866	        about, (e.g., Li, sech) use \operatorname{} so that the function name
   867	        is rendered in Roman font and LaTeX handles spacing properly.
   868	
   869	        expr is the expression involving the function
   870	        exp is an exponent
```

---

## STEP 7

### RESPONSE
```
Let's also look at the `_print_Pow` method to understand how it passes the `exp` parameter:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py --view_range 613 654
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/latex.py:
   613	    def _print_Pow(self, expr):
   614	        # Treat x**Rational(1,n) as special case
   615	        if expr.exp.is_Rational and abs(expr.exp.p) == 1 and expr.exp.q != 1 \
   616	                and self._settings['root_notation']:
   617	            base = self._print(expr.base)
   618	            expq = expr.exp.q
   619	
   620	            if expq == 2:
   621	                tex = r"\sqrt{%s}" % base
   622	            elif self._settings['itex']:
   623	                tex = r"\root{%d}{%s}" % (expq, base)
   624	            else:
   625	                tex = r"\sqrt[%d]{%s}" % (expq, base)
   626	
   627	            if expr.exp.is_negative:
   628	                return r"\frac{1}{%s}" % tex
   629	            else:
   630	                return tex
   631	        elif self._settings['fold_frac_powers'] \
   632	            and expr.exp.is_Rational \
   633	                and expr.exp.q != 1:
   634	            base = self.parenthesize(expr.base, PRECEDENCE['Pow'])
   635	            p, q = expr.exp.p, expr.exp.q
   636	            # issue #12886: add parentheses for superscripts raised to powers
   637	            if expr.base.is_Symbol:
   638	                base = self.parenthesize_super(base)
   639	            if expr.base.is_Function:
   640	                return self._print(expr.base, exp="%s/%s" % (p, q))
   641	            return r"%s^{%s/%s}" % (base, p, q)
   642	        elif expr.exp.is_Rational and expr.exp.is_negative and \
   643	                expr.base.is_commutative:
   644	            # special case for 1^(-x), issue 9216
   645	            if expr.base == 1:
   646	                return r"%s^{%s}" % (expr.base, expr.exp)
   647	            # things like 1/x
   648	            return self._print_Mul(expr)
   649	        else:
   650	            if expr.base.is_Function:
   651	                return self._print(expr.base, exp=self._print(expr.exp))
   652	            else:
   653	                tex = r"%s^{%s}"
   654	                return self._helper_print_standard_power(expr, tex)
```

---

## STEP 8

### RESPONSE
```
Now let's look at the SingularityFunction class to understand its structure:
```

### ACTION
```
find /testbed -name "singularity_functions.py" | xargs ls -la
```

### OBSERVATION
```
-rw-r--r-- 1 root root 7558 Oct 24 20:43 /testbed/sympy/functions/special/singularity_functions.py
```

---

## STEP 9

### ACTION
```
str_replace_editor view /testbed/sympy/functions/special/singularity_functions.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/functions/special/singularity_functions.py:
     1	from sympy.core import S, sympify, oo, diff
     2	from sympy.core.function import Function, ArgumentIndexError
     3	from sympy.core.logic import fuzzy_not
     4	from sympy.core.relational import Eq
     5	from sympy.functions.elementary.complexes import im
     6	from sympy.functions.elementary.piecewise import Piecewise
     7	from sympy.functions.special.delta_functions import Heaviside
     8	
     9	###############################################################################
    10	############################# SINGULARITY FUNCTION ############################
    11	###############################################################################
    12	
    13	
    14	class SingularityFunction(Function):
    15	    r"""
    16	    Singularity functions are a class of discontinuous functions.
    17	
    18	    Explanation
    19	    ===========
    20	
    21	    Singularity functions take a variable, an offset, and an exponent as
    22	    arguments. These functions are represented using Macaulay brackets as:
    23	
    24	    SingularityFunction(x, a, n) := <x - a>^n
    25	
    26	    The singularity function will automatically evaluate to
    27	    ``Derivative(DiracDelta(x - a), x, -n - 1)`` if ``n < 0``
    28	    and ``(x - a)**n*Heaviside(x - a)`` if ``n >= 0``.
    29	
    30	    Examples
    31	    ========
    32	
    33	    >>> from sympy import SingularityFunction, diff, Piecewise, DiracDelta, Heaviside, Symbol
    34	    >>> from sympy.abc import x, a, n
    35	    >>> SingularityFunction(x, a, n)
    36	    SingularityFunction(x, a, n)
    37	    >>> y = Symbol('y', positive=True)
    38	    >>> n = Symbol('n', nonnegative=True)
    39	    >>> SingularityFunction(y, -10, n)
    40	    (y + 10)**n
    41	    >>> y = Symbol('y', negative=True)
    42	    >>> SingularityFunction(y, 10, n)
    43	    0
    44	    >>> SingularityFunction(x, 4, -1).subs(x, 4)
    45	    oo
    46	    >>> SingularityFunction(x, 10, -2).subs(x, 10)
    47	    oo
    48	    >>> SingularityFunction(4, 1, 5)
    49	    243
    50	    >>> diff(SingularityFunction(x, 1, 5) + SingularityFunction(x, 1, 4), x)
    51	    4*SingularityFunction(x, 1, 3) + 5*SingularityFunction(x, 1, 4)
    52	    >>> diff(SingularityFunction(x, 4, 0), x, 2)
    53	    SingularityFunction(x, 4, -2)
    54	    >>> SingularityFunction(x, 4, 5).rewrite(Piecewise)
    55	    Piecewise(((x - 4)**5, x - 4 > 0), (0, True))
    56	    >>> expr = SingularityFunction(x, a, n)
    57	    >>> y = Symbol('y', positive=True)
    58	    >>> n = Symbol('n', nonnegative=True)
    59	    >>> expr.subs({x: y, a: -10, n: n})
    60	    (y + 10)**n
    61	
    62	    The methods ``rewrite(DiracDelta)``, ``rewrite(Heaviside)``, and
    63	    ``rewrite('HeavisideDiracDelta')`` returns the same output. One can use any
    64	    of these methods according to their choice.
    65	
    66	    >>> expr = SingularityFunction(x, 4, 5) + SingularityFunction(x, -3, -1) - SingularityFunction(x, 0, -2)
    67	    >>> expr.rewrite(Heaviside)
    68	    (x - 4)**5*Heaviside(x - 4) + DiracDelta(x + 3) - DiracDelta(x, 1)
    69	    >>> expr.rewrite(DiracDelta)
    70	    (x - 4)**5*Heaviside(x - 4) + DiracDelta(x + 3) - DiracDelta(x, 1)
    71	    >>> expr.rewrite('HeavisideDiracDelta')
    72	    (x - 4)**5*Heaviside(x - 4) + DiracDelta(x + 3) - DiracDelta(x, 1)
    73	
    74	    See Also
    75	    ========
    76	
    77	    DiracDelta, Heaviside
    78	
    79	    References
    80	    ==========
    81	
    82	    .. [1] https://en.wikipedia.org/wiki/Singularity_function
    83	
    84	    """
    85	
    86	    is_real = True
    87	
    88	    def fdiff(self, argindex=1):
    89	        """
    90	        Returns the first derivative of a DiracDelta Function.
    91	
    92	        Explanation
    93	        ===========
    94	
    95	        The difference between ``diff()`` and ``fdiff()`` is: ``diff()`` is the
    96	        user-level function and ``fdiff()`` is an object method. ``fdiff()`` is
    97	        a convenience method available in the ``Function`` class. It returns
    98	        the derivative of the function without considering the chain rule.
    99	        ``diff(function, x)`` calls ``Function._eval_derivative`` which in turn
   100	        calls ``fdiff()`` internally to compute the derivative of the function.
   101	
   102	        """
   103	
   104	        if argindex == 1:
   105	            x = sympify(self.args[0])
   106	            a = sympify(self.args[1])
   107	            n = sympify(self.args[2])
   108	            if n == 0 or n == -1:
   109	                return self.func(x, a, n-1)
   110	            elif n.is_positive:
   111	                return n*self.func(x, a, n-1)
   112	        else:
   113	            raise ArgumentIndexError(self, argindex)
   114	
   115	    @classmethod
   116	    def eval(cls, variable, offset, exponent):
   117	        """
   118	        Returns a simplified form or a value of Singularity Function depending
   119	        on the argument passed by the object.
   120	
   121	        Explanation
   122	        ===========
   123	
   124	        The ``eval()`` method is automatically called when the
   125	        ``SingularityFunction`` class is about to be instantiated and it
   126	        returns either some simplified instance or the unevaluated instance
   127	        depending on the argument passed. In other words, ``eval()`` method is
   128	        not needed to be called explicitly, it is being called and evaluated
   129	        once the object is called.
   130	
   131	        Examples
   132	        ========
   133	
   134	        >>> from sympy import SingularityFunction, Symbol, nan
   135	        >>> from sympy.abc import x, a, n
   136	        >>> SingularityFunction(x, a, n)
   137	        SingularityFunction(x, a, n)
   138	        >>> SingularityFunction(5, 3, 2)
   139	        4
   140	        >>> SingularityFunction(x, a, nan)
   141	        nan
   142	        >>> SingularityFunction(x, 3, 0).subs(x, 3)
   143	        1
   144	        >>> SingularityFunction(x, a, n).eval(3, 5, 1)
   145	        0
   146	        >>> SingularityFunction(x, a, n).eval(4, 1, 5)
   147	        243
   148	        >>> x = Symbol('x', positive = True)
   149	        >>> a = Symbol('a', negative = True)
   150	        >>> n = Symbol('n', nonnegative = True)
   151	        >>> SingularityFunction(x, a, n)
   152	        (-a + x)**n
   153	        >>> x = Symbol('x', negative = True)
   154	        >>> a = Symbol('a', positive = True)
   155	        >>> SingularityFunction(x, a, n)
   156	        0
   157	
   158	        """
   159	
   160	        x = sympify(variable)
   161	        a = sympify(offset)
   162	        n = sympify(exponent)
   163	        shift = (x - a)
   164	
   165	        if fuzzy_not(im(shift).is_zero):
   166	            raise ValueError("Singularity Functions are defined only for Real Numbers.")
   167	        if fuzzy_not(im(n).is_zero):
   168	            raise ValueError("Singularity Functions are not defined for imaginary exponents.")
   169	        if shift is S.NaN or n is S.NaN:
   170	            return S.NaN
   171	        if (n + 2).is_negative:
   172	            raise ValueError("Singularity Functions are not defined for exponents less than -2.")
   173	        if shift.is_extended_negative:
   174	            return S.Zero
   175	        if n.is_nonnegative and shift.is_extended_nonnegative:
   176	            return (x - a)**n
   177	        if n == -1 or n == -2:
   178	            if shift.is_negative or shift.is_extended_positive:
   179	                return S.Zero
   180	            if shift.is_zero:
   181	                return S.Infinity
   182	
   183	    def _eval_rewrite_as_Piecewise(self, *args, **kwargs):
   184	        '''
   185	        Converts a Singularity Function expression into its Piecewise form.
   186	
   187	        '''
   188	        x = self.args[0]
   189	        a = self.args[1]
   190	        n = sympify(self.args[2])
   191	
   192	        if n == -1 or n == -2:
   193	            return Piecewise((oo, Eq((x - a), 0)), (0, True))
   194	        elif n.is_nonnegative:
   195	            return Piecewise(((x - a)**n, (x - a) > 0), (0, True))
   196	
   197	    def _eval_rewrite_as_Heaviside(self, *args, **kwargs):
   198	        '''
   199	        Rewrites a Singularity Function expression using Heavisides and DiracDeltas.
   200	
   201	        '''
   202	        x = self.args[0]
   203	        a = self.args[1]
   204	        n = sympify(self.args[2])
   205	
   206	        if n == -2:
   207	            return diff(Heaviside(x - a), x.free_symbols.pop(), 2)
   208	        if n == -1:
   209	            return diff(Heaviside(x - a), x.free_symbols.pop(), 1)
   210	        if n.is_nonnegative:
   211	            return (x - a)**n*Heaviside(x - a)
   212	
   213	    _eval_rewrite_as_DiracDelta = _eval_rewrite_as_Heaviside
   214	    _eval_rewrite_as_HeavisideDiracDelta = _eval_rewrite_as_Heaviside
   215
```

---

## STEP 10

### RESPONSE
```
Let's also look at the implementation of the Heaviside function to see how it handles the `exp` parameter:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/latex.py --view_range 1976 1985
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/latex.py:
  1976	
  1977	    def _print_Heaviside(self, expr, exp=None):
  1978	        tex = r"\theta\left(%s\right)" % self._print(expr.args[0])
  1979	        if exp:
  1980	            tex = r"\left(%s\right)^{%s}" % (tex, exp)
  1981	        return tex
  1982	
  1983	    def _print_KroneckerDelta(self, expr, exp=None):
  1984	        i = self._print(expr.args[0])
  1985	        j = self._print(expr.args[1])
```

---

## STEP 11

### RESPONSE
```
Based on my analysis, I've identified the issue. The `_print_SingularityFunction` method in the `LatexPrinter` class doesn't accept the `exp` parameter, but it should. This is causing the error when trying to print a power of a SingularityFunction.

The fix would be to modify the `_print_SingularityFunction` method to accept the `exp` parameter and handle it similarly to how it's handled in the `_print_Heaviside` method.

Here's the file that needs to be modified:
- `/testbed/sympy/printing/latex.py`

The change needed is to update the `_print_SingularityFunction` method to accept and handle the `exp` parameter, similar to how it's done in other special function printing methods.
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
diff --git a/sympy/printing/latex.py b/sympy/printing/latex.py
--- a/sympy/printing/latex.py
+++ b/sympy/printing/latex.py
@@ -1968,10 +1968,12 @@ def _print_DiracDelta(self, expr, exp=None):
             tex = r"\left(%s\right)^{%s}" % (tex, exp)
         return tex
 
-    def _print_SingularityFunction(self, expr):
+    def _print_SingularityFunction(self, expr, exp=None):
         shift = self._print(expr.args[0] - expr.args[1])
         power = self._print(expr.args[2])
         tex = r"{\left\langle %s \right\rangle}^{%s}" % (shift, power)
+        if exp is not None:
+            tex = r"{\left({\langle %s \rangle}^{%s}\right)}^{%s}" % (shift, power, exp)
         return tex
 
     def _print_Heaviside(self, expr, exp=None):

```

