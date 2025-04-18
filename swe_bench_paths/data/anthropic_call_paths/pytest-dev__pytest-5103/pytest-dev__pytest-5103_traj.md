# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-5103

## Problem Statement
```
Unroll the iterable for all/any calls to get better reports
Sometime I need to assert some predicate on all of an iterable, and for that the builtin functions `all`/`any` are great - but the failure messages aren't useful at all!
For example - the same test written in three ways:

- A generator expression
```sh                                                                                                                                                                                                                         
    def test_all_even():
        even_stevens = list(range(1,100,2))
>       assert all(is_even(number) for number in even_stevens)
E       assert False
E        +  where False = all(<generator object test_all_even.<locals>.<genexpr> at 0x101f82ed0>)
```
- A list comprehension
```sh
    def test_all_even():
        even_stevens = list(range(1,100,2))
>       assert all([is_even(number) for number in even_stevens])
E       assert False
E        +  where False = all([False, False, False, False, False, False, ...])
```
- A for loop
```sh
    def test_all_even():
        even_stevens = list(range(1,100,2))
        for number in even_stevens:
>           assert is_even(number)
E           assert False
E            +  where False = is_even(1)

test_all_any.py:7: AssertionError
```
The only one that gives a meaningful report is the for loop - but it's way more wordy, and `all` asserts don't translate to a for loop nicely (I'll have to write a `break` or a helper function - yuck)
I propose the assertion re-writer "unrolls" the iterator to the third form, and then uses the already existing reports.

- [x] Include a detailed description of the bug or suggestion
- [x] `pip list` of the virtual environment you are using
```
Package        Version
-------------- -------
atomicwrites   1.3.0  
attrs          19.1.0 
more-itertools 7.0.0  
pip            19.0.3 
pluggy         0.9.0  
py             1.8.0  
pytest         4.4.0  
setuptools     40.8.0 
six            1.12.0 
```
- [x] pytest and operating system versions
`platform darwin -- Python 3.7.3, pytest-4.4.0, py-1.8.0, pluggy-0.9.0`
- [x] Minimal example if possible


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to understand the codebase better.
```

### ACTION
```
find /testbed -type f -name "*.py" | sort
```

### OBSERVATION
```
/testbed/bench/bench.py
/testbed/bench/bench_argcomplete.py
/testbed/bench/empty.py
/testbed/bench/manyparam.py
/testbed/bench/skip.py
/testbed/doc/en/_themes/flask_theme_support.py
/testbed/doc/en/conf.py
/testbed/doc/en/conftest.py
/testbed/doc/en/example/assertion/failure_demo.py
/testbed/doc/en/example/assertion/global_testmodule_config/conftest.py
/testbed/doc/en/example/assertion/global_testmodule_config/test_hello_world.py
/testbed/doc/en/example/assertion/test_failures.py
/testbed/doc/en/example/assertion/test_setup_flow_example.py
/testbed/doc/en/example/conftest.py
/testbed/doc/en/example/costlysetup/conftest.py
/testbed/doc/en/example/costlysetup/sub_a/__init__.py
/testbed/doc/en/example/costlysetup/sub_a/test_quick.py
/testbed/doc/en/example/costlysetup/sub_b/__init__.py
/testbed/doc/en/example/costlysetup/sub_b/test_two.py
/testbed/doc/en/example/multipython.py
/testbed/doc/en/example/nonpython/__init__.py
/testbed/doc/en/example/nonpython/conftest.py
/testbed/doc/en/example/py2py3/conftest.py
/testbed/doc/en/example/py2py3/test_py2.py
/testbed/doc/en/example/py2py3/test_py3.py
/testbed/doc/en/example/pythoncollection.py
/testbed/doc/en/example/xfail_demo.py
/testbed/extra/get_issues.py
/testbed/extra/setup-py.test/setup.py
/testbed/scripts/release.py
/testbed/setup.py
/testbed/src/_pytest/__init__.py
/testbed/src/_pytest/_argcomplete.py
/testbed/src/_pytest/_code/__init__.py
/testbed/src/_pytest/_code/_py2traceback.py
/testbed/src/_pytest/_code/code.py
/testbed/src/_pytest/_code/source.py
/testbed/src/_pytest/_io/__init__.py
/testbed/src/_pytest/_io/saferepr.py
/testbed/src/_pytest/_version.py
/testbed/src/_pytest/assertion/__init__.py
/testbed/src/_pytest/assertion/rewrite.py
/testbed/src/_pytest/assertion/truncate.py
/testbed/src/_pytest/assertion/util.py
/testbed/src/_pytest/cacheprovider.py
/testbed/src/_pytest/capture.py
/testbed/src/_pytest/compat.py
/testbed/src/_pytest/config/__init__.py
/testbed/src/_pytest/config/argparsing.py
/testbed/src/_pytest/config/exceptions.py
/testbed/src/_pytest/config/findpaths.py
/testbed/src/_pytest/debugging.py
/testbed/src/_pytest/deprecated.py
/testbed/src/_pytest/doctest.py
/testbed/src/_pytest/fixtures.py
/testbed/src/_pytest/freeze_support.py
/testbed/src/_pytest/helpconfig.py
/testbed/src/_pytest/hookspec.py
/testbed/src/_pytest/junitxml.py
/testbed/src/_pytest/logging.py
/testbed/src/_pytest/main.py
/testbed/src/_pytest/mark/__init__.py
/testbed/src/_pytest/mark/evaluate.py
/testbed/src/_pytest/mark/legacy.py
/testbed/src/_pytest/mark/structures.py
/testbed/src/_pytest/monkeypatch.py
/testbed/src/_pytest/nodes.py
/testbed/src/_pytest/nose.py
/testbed/src/_pytest/outcomes.py
/testbed/src/_pytest/pastebin.py
/testbed/src/_pytest/pathlib.py
/testbed/src/_pytest/pytester.py
/testbed/src/_pytest/python.py
/testbed/src/_pytest/python_api.py
/testbed/src/_pytest/recwarn.py
/testbed/src/_pytest/reports.py
/testbed/src/_pytest/resultlog.py
/testbed/src/_pytest/runner.py
/testbed/src/_pytest/setuponly.py
/testbed/src/_pytest/setupplan.py
/testbed/src/_pytest/skipping.py
/testbed/src/_pytest/stepwise.py
/testbed/src/_pytest/terminal.py
/testbed/src/_pytest/tmpdir.py
/testbed/src/_pytest/unittest.py
/testbed/src/_pytest/warning_types.py
/testbed/src/_pytest/warnings.py
/testbed/src/pytest.py
/testbed/testing/acceptance_test.py
/testbed/testing/code/test_code.py
/testbed/testing/code/test_excinfo.py
/testbed/testing/code/test_source.py
/testbed/testing/conftest.py
/testbed/testing/deprecated_test.py
/testbed/testing/example_scripts/acceptance/fixture_mock_integration.py
/testbed/testing/example_scripts/collect/collect_init_tests/tests/__init__.py
/testbed/testing/example_scripts/collect/collect_init_tests/tests/test_foo.py
/testbed/testing/example_scripts/collect/package_infinite_recursion/conftest.py
/testbed/testing/example_scripts/collect/package_infinite_recursion/tests/__init__.py
/testbed/testing/example_scripts/collect/package_infinite_recursion/tests/test_basic.py
/testbed/testing/example_scripts/collect/package_init_given_as_arg/pkg/__init__.py
/testbed/testing/example_scripts/collect/package_init_given_as_arg/pkg/test_foo.py
/testbed/testing/example_scripts/config/collect_pytest_prefix/conftest.py
/testbed/testing/example_scripts/config/collect_pytest_prefix/test_foo.py
/testbed/testing/example_scripts/conftest_usageerror/conftest.py
/testbed/testing/example_scripts/dataclasses/test_compare_dataclasses.py
/testbed/testing/example_scripts/dataclasses/test_compare_dataclasses_field_comparison_off.py
/testbed/testing/example_scripts/dataclasses/test_compare_dataclasses_verbose.py
/testbed/testing/example_scripts/dataclasses/test_compare_two_different_dataclasses.py
/testbed/testing/example_scripts/deprecated/test_fixture_named_request.py
/testbed/testing/example_scripts/fixtures/custom_item/conftest.py
/testbed/testing/example_scripts/fixtures/custom_item/foo/__init__.py
/testbed/testing/example_scripts/fixtures/custom_item/foo/test_foo.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_conftest_funcargs_only_available_in_subdir/sub1/__init__.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_conftest_funcargs_only_available_in_subdir/sub1/conftest.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_conftest_funcargs_only_available_in_subdir/sub1/test_in_sub1.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_conftest_funcargs_only_available_in_subdir/sub2/__init__.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_conftest_funcargs_only_available_in_subdir/sub2/conftest.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_conftest_funcargs_only_available_in_subdir/sub2/test_in_sub2.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_detect_recursive_dependency_error.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_conftest_conftest/conftest.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_conftest_conftest/pkg/__init__.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_conftest_conftest/pkg/conftest.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_conftest_conftest/pkg/test_spam.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_conftest_module/conftest.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_conftest_module/test_extend_fixture_conftest_module.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_extend_fixture_module_class.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_funcarg_basic.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_funcarg_lookup_classlevel.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_funcarg_lookup_modulelevel.py
/testbed/testing/example_scripts/fixtures/fill_fixtures/test_funcarg_lookupfails.py
/testbed/testing/example_scripts/fixtures/test_getfixturevalue_dynamic.py
/testbed/testing/example_scripts/issue88_initial_file_multinodes/conftest.py
/testbed/testing/example_scripts/issue88_initial_file_multinodes/test_hello.py
/testbed/testing/example_scripts/issue_519.py
/testbed/testing/example_scripts/marks/marks_considered_keywords/conftest.py
/testbed/testing/example_scripts/marks/marks_considered_keywords/test_marks_as_keywords.py
/testbed/testing/example_scripts/perf_examples/collect_stats/generate_folders.py
/testbed/testing/example_scripts/perf_examples/collect_stats/template_test.py
/testbed/testing/example_scripts/tmpdir/tmpdir_fixture.py
/testbed/testing/example_scripts/unittest/test_parametrized_fixture_error_message.py
/testbed/testing/example_scripts/unittest/test_setup_skip.py
/testbed/testing/example_scripts/unittest/test_setup_skip_class.py
/testbed/testing/example_scripts/unittest/test_setup_skip_module.py
/testbed/testing/example_scripts/warnings/test_group_warnings_by_message.py
/testbed/testing/examples/test_issue519.py
/testbed/testing/freeze/create_executable.py
/testbed/testing/freeze/runtests_script.py
/testbed/testing/freeze/tests/test_trivial.py
/testbed/testing/freeze/tox_run.py
/testbed/testing/io/test_saferepr.py
/testbed/testing/logging/test_fixture.py
/testbed/testing/logging/test_formatter.py
/testbed/testing/logging/test_reporting.py
/testbed/testing/python/approx.py
/testbed/testing/python/collect.py
/testbed/testing/python/fixtures.py
/testbed/testing/python/integration.py
/testbed/testing/python/metafunc.py
/testbed/testing/python/raises.py
/testbed/testing/python/setup_only.py
/testbed/testing/python/setup_plan.py
/testbed/testing/python/show_fixtures_per_test.py
/testbed/testing/test_argcomplete.py
/testbed/testing/test_assertion.py
/testbed/testing/test_assertrewrite.py
/testbed/testing/test_cacheprovider.py
/testbed/testing/test_capture.py
/testbed/testing/test_collection.py
/testbed/testing/test_compat.py
/testbed/testing/test_config.py
/testbed/testing/test_conftest.py
/testbed/testing/test_doctest.py
/testbed/testing/test_entry_points.py
/testbed/testing/test_helpconfig.py
/testbed/testing/test_junitxml.py
/testbed/testing/test_mark.py
/testbed/testing/test_modimport.py
/testbed/testing/test_monkeypatch.py
/testbed/testing/test_nodes.py
/testbed/testing/test_nose.py
/testbed/testing/test_parseopt.py
/testbed/testing/test_pastebin.py
/testbed/testing/test_pathlib.py
/testbed/testing/test_pdb.py
/testbed/testing/test_pluginmanager.py
/testbed/testing/test_pytester.py
/testbed/testing/test_recwarn.py
/testbed/testing/test_reports.py
/testbed/testing/test_resultlog.py
/testbed/testing/test_runner.py
/testbed/testing/test_runner_xunit.py
/testbed/testing/test_session.py
/testbed/testing/test_skipping.py
/testbed/testing/test_stepwise.py
/testbed/testing/test_terminal.py
/testbed/testing/test_tmpdir.py
/testbed/testing/test_unittest.py
/testbed/testing/test_warnings.py
```

---

## STEP 2

### RESPONSE
```
Let's look for test files related to assertions, particularly those that might handle `all` and `any` functions:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -i assert | xargs grep -l "all\|any" 2>/dev/null
```

### OBSERVATION
```
/testbed/doc/en/example/assertion/test_setup_flow_example.py
/testbed/doc/en/example/assertion/failure_demo.py
/testbed/testing/test_assertrewrite.py
/testbed/testing/test_assertion.py
/testbed/src/_pytest/assertion/__init__.py
/testbed/src/_pytest/assertion/truncate.py
/testbed/src/_pytest/assertion/rewrite.py
/testbed/src/_pytest/assertion/util.py
```

---

## STEP 3

### RESPONSE
```
Let's first check the assertion rewrite module since that's likely where the changes need to be made:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/assertion/rewrite.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """Rewrite assertion AST to produce nice error messages"""
     2 from __future__ import absolute_import
     3 from __future__ import division
     4 from __future__ import print_function
     5 
     6 import ast
     7 import errno
     8 import imp
     9 import itertools
    10 import marshal
    11 import os
    12 import re
    13 import string
    14 import struct
    15 import sys
    16 import types
    17 
    18 import atomicwrites
    19 import py
    20 import six
    21 
    22 from _pytest._io.saferepr import saferepr
    23 from _pytest.assertion import util
    24 from _pytest.assertion.util import (  # noqa: F401
    25     format_explanation as _format_explanation,
    26 )
    27 from _pytest.compat import spec_from_file_location
    28 from _pytest.pathlib import fnmatch_ex
    29 from _pytest.pathlib import PurePath
    30 
    31 # pytest caches rewritten pycs in __pycache__.
    32 if hasattr(imp, "get_tag"):
    33     PYTEST_TAG = imp.get_tag() + "-PYTEST"
    34 else:
    35     if hasattr(sys, "pypy_version_info"):
    36         impl = "pypy"
    37     elif sys.platform == "java":
    38         impl = "jython"
    39     else:
    40         impl = "cpython"
    41     ver = sys.version_info
    42     PYTEST_TAG = "%s-%s%s-PYTEST" % (impl, ver[0], ver[1])
    43     del ver, impl
    44 
    45 PYC_EXT = ".py" + (__debug__ and "c" or "o")
    46 PYC_TAIL = "." + PYTEST_TAG + PYC_EXT
    47 
    48 ASCII_IS_DEFAULT_ENCODING = sys.version_info[0] < 3
    49 
    50 if sys.version_info >= (3, 5):
    51     ast_Call = ast.Call
    52 else:
    53 
    54     def ast_Call(a, b, c):
    55         return ast.Call(a, b, c, None, None)
    56 
    57 
    58 class AssertionRewritingHook(object):
    59     """PEP302 Import hook which rewrites asserts."""
    60 
    61     def __init__(self, config):
    62 ... eliding lines 62-74 ...
    75 
    76     def set_session(self, session):
    77         self.session = session
    78         self._session_paths_checked = False
    79 
    80     def _imp_find_module(self, name, path=None):
    81         """Indirection so we can mock calls to find_module originated from the hook during testing"""
    82         return imp.find_module(name, path)
    83 
    84     def find_module(self, name, path=None):
    85 ... eliding lines 85-179 ...
   180 
   181     def _early_rewrite_bailout(self, name, state):
   182 ... eliding lines 182-217 ...
   218 
   219     def _should_rewrite(self, name, fn_pypath, state):
   220         # always rewrite conftest files
   221 ... eliding lines 221-238 ...
   239 
   240     def _is_marked_for_rewrite(self, name, state):
   241 ... eliding lines 241-251 ...
   252 
   253     def mark_rewrite(self, *names):
   254 ... eliding lines 254-268 ...
   269 
   270     def _warn_already_imported(self, name):
   271 ... eliding lines 271-280 ...
   281 
   282     def load_module(self, name):
   283 ... eliding lines 283-306 ...
   307 
   308     def is_package(self, name):
   309 ... eliding lines 309-316 ...
   317 
   318     @classmethod
   319     def _register_with_pkg_resources(cls):
   320 ... eliding lines 320-334 ...
   335 
   336     def get_data(self, pathname):
   337         """Optional PEP302 get_data API.
   338         """
   339         with open(pathname, "rb") as f:
   340             return f.read()
   341 
   342 
   343 def _write_pyc(state, co, source_stat, pyc):
   344     # Technically, we don't have to have the same pyc format as
   345     # (C)Python, since these "pycs" should never be seen by builtin
   346     # import. However, there's little reason deviate, and I hope
   347     # sometime to be able to use imp.load_compiled to load them. (See
   348     # the comment in load_module above.)
   349 ... eliding lines 349-364 ...
   365 
   366 
   367 RN = "\r\n".encode("utf-8")
   368 N = "\n".encode("utf-8")
   369 
   370 cookie_re = re.compile(r"^[ \t\f]*#.*coding[:=][ \t]*[-\w.]+")
   371 BOM_UTF8 = "\xef\xbb\xbf"
   372 
   373 
   374 def _rewrite_test(config, fn):
   375 ... eliding lines 375-427 ...
   428 
   429 
   430 def _read_pyc(source, pyc, trace=lambda x: None):
   431 ... eliding lines 431-463 ...
   464 
   465 
   466 def rewrite_asserts(mod, module_path=None, config=None):
   467     """Rewrite the assert statements in mod."""
   468     AssertionRewriter(module_path, config).run(mod)
   469 
   470 
   471 def _saferepr(obj):
   472 ... eliding lines 472-490 ...
   491 
   492 
   493 def _format_assertmsg(obj):
   494 ... eliding lines 494-516 ...
   517 
   518 
   519 def _should_repr_global_name(obj):
   520 ... eliding lines 520-526 ...
   527 
   528 
   529 def _format_boolop(explanations, is_or):
   530     explanation = "(" + (is_or and " or " or " and ").join(explanations) + ")"
   531     if isinstance(explanation, six.text_type):
   532         return explanation.replace(u"%", u"%%")
   533     else:
   534         return explanation.replace(b"%", b"%%")
   535 
   536 
   537 def _call_reprcompare(ops, results, expls, each_obj):
   538 ... eliding lines 538-549 ...
   550 
   551 
   552 unary_map = {ast.Not: "not %s", ast.Invert: "~%s", ast.USub: "-%s", ast.UAdd: "+%s"}
   553 
   554 binop_map = {
   555     ast.BitOr: "|",
   556     ast.BitXor: "^",
   557     ast.BitAnd: "&",
   558     ast.LShift: "<<",
   559     ast.RShift: ">>",
   560     ast.Add: "+",
   561     ast.Sub: "-",
   562     ast.Mult: "*",
   563     ast.Div: "/",
   564     ast.FloorDiv: "//",
   565     ast.Mod: "%%",  # escaped for string formatting
   566     ast.Eq: "==",
   567     ast.NotEq: "!=",
   568     ast.Lt: "<",
   569     ast.LtE: "<=",
   570     ast.Gt: ">",
   571     ast.GtE: ">=",
   572     ast.Pow: "**",
   573     ast.Is: "is",
   574     ast.IsNot: "is not",
   575     ast.In: "in",
   576     ast.NotIn: "not in",
   577 }
   578 # Python 3.5+ compatibility
   579 try:
   580     binop_map[ast.MatMult] = "@"
   581 except AttributeError:
   582     pass
   583 
   584 # Python 3.4+ compatibility
   585 if hasattr(ast, "NameConstant"):
   586     _NameConstant = ast.NameConstant
   587 else:
   588 
   589     def _NameConstant(c):
   590         return ast.Name(str(c), ast.Load())
   591 
   592 
   593 def set_location(node, lineno, col_offset):
   594 ... eliding lines 594-605 ...
   597 ... eliding lines 597-602 ...
   606 
   607 
   608 class AssertionRewriter(ast.NodeVisitor):
   609     """Assertion rewriting implementation.
   610 
   611     The main entrypoint is to call .run() with an ast.Module instance,
   612     this will then find all the assert statements and rewrite them to
   613     provide intermediate values and a detailed assertion error.  See
   614     http://pybites.blogspot.be/2011/07/behind-scenes-of-pytests-new-assertion.html
   615     for an overview of how this works.
   616 
   617     The entry point here is .run() which will iterate over all the
   618     statements in an ast.Module and for each ast.Assert statement it
   619     finds call .visit() with it.  Then .visit_Assert() takes over and
   620     is responsible for creating new ast statements to replace the
   621     original assert statement: it rewrites the test of an assertion
   622     to provide intermediate values and replace it with an if statement
   623     which raises an assertion error with a detailed explanation in
   624     case the expression is false.
   625 
   626     For this .visit_Assert() uses the visitor pattern to visit all the
   627     AST nodes of the ast.Assert.test field, each visit call returning
   628     an AST node and the corresponding explanation string.  During this
   629     state is kept in several instance attributes:
   630 
   631     :statements: All the AST statements which will replace the assert
   632        statement.
   633 
   634     :variables: This is populated by .variable() with each variable
   635        used by the statements so that they can all be set to None at
   636        the end of the statements.
   637 
   638     :variable_counter: Counter to create new unique variables needed
   639        by statements.  Variables are created using .variable() and
   640        have the form of "@py_assert0".
   641 
   642     :on_failure: The AST statements which will be executed if the
   643        assertion test fails.  This is the code which will construct
   644        the failure message and raises the AssertionError.
   645 
   646     :explanation_specifiers: A dict filled by .explanation_param()
   647        with %-formatting placeholders and their corresponding
   648        expressions to use in the building of an assertion message.
   649        This is used by .pop_format_context() to build a message.
   650 
   651     :stack: A stack of the explanation_specifiers dicts maintained by
   652        .push_format_context() and .pop_format_context() which allows
   653        to build another %-formatted string while already building one.
   654 
   655     This state is reset on every new assert statement visited and used
   656     by the other visitors.
   657 
   658     """
   659 
   660     def __init__(self, module_path, config):
   661         super(AssertionRewriter, self).__init__()
   662         self.module_path = module_path
   663         self.config = config
   664 
   665     def run(self, mod):
   666 ... eliding lines 666-728 ...
   729 
   730     @staticmethod
   731     def is_rewrite_disabled(docstring):
   732         return "PYTEST_DONT_REWRITE" in docstring
   733 
   734     def variable(self):
   735         """Get a new variable."""
   736         # Use a character invalid in python identifiers to avoid clashing.
   737         name = "@py_assert" + str(next(self.variable_counter))
   738         self.variables.append(name)
   739         return name
   740 
   741     def assign(self, expr):
   742         """Give *expr* a name."""
   743         name = self.variable()
   744         self.statements.append(ast.Assign([ast.Name(name, ast.Store())], expr))
   745         return ast.Name(name, ast.Load())
   746 
   747     def display(self, expr):
   748         """Call saferepr on the expression."""
   749         return self.helper("_saferepr", expr)
   750 
   751     def helper(self, name, *args):
   752         """Call a helper in this module."""
   753         py_name = ast.Name("@pytest_ar", ast.Load())
   754         attr = ast.Attribute(py_name, name, ast.Load())
   755         return ast_Call(attr, list(args), [])
   756 
   757     def builtin(self, name):
   758         """Return the builtin called *name*."""
   759         builtin_name = ast.Name("@py_builtins", ast.Load())
   760         return ast.Attribute(builtin_name, name, ast.Load())
   761 
   762     def explanation_param(self, expr):
   763 ... eliding lines 763-773 ...
   774 
   775     def push_format_context(self):
   776 ... eliding lines 776-787 ...
   788 
   789     def pop_format_context(self, expl_expr):
   790 ... eliding lines 790-806 ...
   807 
   808     def generic_visit(self, node):
   809         """Handle expressions we don't have custom code for."""
   810         assert isinstance(node, ast.expr)
   811         res = self.assign(node)
   812         return res, self.explanation_param(self.display(res))
   813 
   814     def visit_Assert(self, assert_):
   815 ... eliding lines 815-879 ...
   880 
   881     def warn_about_none_ast(self, node, module_path, lineno):
   882 ... eliding lines 882-906 ...
   907 
   908     def visit_Name(self, name):
   909         # Display the repr of the name if it's a local variable or
   910         # _should_repr_global_name() thinks it's acceptable.
   911 ... eliding lines 911-916 ...
   917 
   918     def visit_BoolOp(self, boolop):
   919 ... eliding lines 919-951 ...
   952 
   953     def visit_UnaryOp(self, unary):
   954         pattern = unary_map[unary.op.__class__]
   955         operand_res, operand_expl = self.visit(unary.operand)
   956         res = self.assign(ast.UnaryOp(unary.op, operand_res))
   957         return res, pattern % (operand_expl,)
   958 
   959     def visit_BinOp(self, binop):
   960 ... eliding lines 960-965 ...
   966 
   967     def visit_Call_35(self, call):
   968 ... eliding lines 968-992 ...
   993 
   994     def visit_Starred(self, starred):
   995         # From Python 3.5, a Starred node can appear in a function call
   996         res, expl = self.visit(starred.value)
   997         new_starred = ast.Starred(res, starred.ctx)
   998         return new_starred, "*" + expl
   999 
  1000     def visit_Call_legacy(self, call):
  1001 ... eliding lines 1001-1028 ...
  1029 
  1030     # ast.Call signature changed on 3.5,
  1031     # conditionally change  which methods is named
  1032     # visit_Call depending on Python version
  1033     if sys.version_info >= (3, 5):
  1034         visit_Call = visit_Call_35
  1035     else:
  1036         visit_Call = visit_Call_legacy
  1037 
  1038     def visit_Attribute(self, attr):
  1039 ... eliding lines 1039-1046 ...
  1047 
  1048     def visit_Compare(self, comp):
  1049 ... eliding lines 1049-1084 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the assertion rewrite module more carefully, focusing on the parts that might handle `all` and `any` calls:
```

### ACTION
```
grep -n "all\|any" /testbed/src/_pytest/assertion/rewrite.py
```

### OBSERVATION
```
51:    ast_Call = ast.Call
54:    def ast_Call(a, b, c):
55:        return ast.Call(a, b, c, None, None)
81:        """Indirection so we can mock calls to find_module originated from the hook during testing"""
90:        state.trace("find_module called for: %s" % name)
174:                finally:
184:        shown that the call to imp.find_module (inside of the find_module
256:        The named module or package as well as any nested modules will
290:            # I wish I could just call imp.load_compiled here, but __file__ has to
291:            # be set properly. In Python 3.2+, this all would be handled correctly
296:            # Normally, this attribute is 3.2+.
299:            # Normally, this attribute is 3.4+
321:        Ensure package resources can be loaded from this loader. May be called
344:    # Technically, we don't have to have the same pyc format as
360:        # we ignore any failure to write the cache file
361:        # there are many reasons, permission-denied, __pycache__ being a
384:        # declaration, Python 2 will complain about any bytes in the file
390:        # messes up line numbers. Thus, we have to check ourselves if anything
411:            finally:
476:    Normally assertion.util.format_explanation() does this but for a
478:    sequences, especially '\n{' and '\n}' are likely to be present in
520:    if callable(obj):
537:def _call_reprcompare(ops, results, expls, each_obj):
611:    The main entrypoint is to call .run() with an ast.Module instance,
612:    this will then find all the assert statements and rewrite them to
617:    The entry point here is .run() which will iterate over all the
619:    finds call .visit() with it.  Then .visit_Assert() takes over and
626:    For this .visit_Assert() uses the visitor pattern to visit all the
627:    AST nodes of the ast.Assert.test field, each visit call returning
635:       used by the statements so that they can all be set to None at
652:       .push_format_context() and .pop_format_context() which allows
666:        """Find all assert statements in *mod* and rewrite them."""
670:        # Insert some special imports at the top of the module but after any
748:        """Call saferepr on the expression."""
752:        """Call a helper in this module."""
755:        return ast_Call(attr, list(args), [])
758:        """Return the builtin called *name*."""
768:        can be used on the next call to .pop_format_context().
781:        .explanation_param().  Finally .pop_format_context() is used
865:        exc = ast_Call(err_name, [fmt], [])
885:        internally already.
911:        locs = ast_Call(self.builtin("locals"), [], [])
938:            call = ast_Call(app, [expl_format], [])
939:            self.on_failure.append(ast.Expr(call))
967:    def visit_Call_35(self, call):
969:        visit `ast.Call` nodes on Python3.5 and after
971:        new_func, func_expl = self.visit(call.func)
975:        for arg in call.args:
979:        for keyword in call.keywords:
988:        new_call = ast.Call(new_func, new_args, new_kwargs)
989:        res = self.assign(new_call)
995:        # From Python 3.5, a Starred node can appear in a function call
1000:    def visit_Call_legacy(self, call):
1002:        visit `ast.Call nodes on 3.4 and below`
1004:        new_func, func_expl = self.visit(call.func)
1009:        for arg in call.args:
1013:        for keyword in call.keywords:
1017:        if call.starargs:
1018:            new_star, expl = self.visit(call.starargs)
1020:        if call.kwargs:
1021:            new_kwarg, expl = self.visit(call.kwargs)
1024:        new_call = ast.Call(new_func, new_args, new_kwargs, new_star, new_kwarg)
1025:        res = self.assign(new_call)
1030:    # ast.Call signature changed on 3.5,
1031:    # conditionally change  which methods is named
1032:    # visit_Call depending on Python version
1034:        visit_Call = visit_Call_35
1036:        visit_Call = visit_Call_legacy
1073:        expl_call = self.helper(
1074:            "_call_reprcompare",
1084:        return res, self.explanation_param(self.pop_format_context(expl_call))
```

---

## STEP 5

### RESPONSE
```
Let's look at the `visit_Call` methods in more detail, as they handle function calls like `all()` and `any()`:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/assertion/rewrite.py --view_range 967 1036
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/assertion/rewrite.py:
   967	    def visit_Call_35(self, call):
   968	        """
   969	        visit `ast.Call` nodes on Python3.5 and after
   970	        """
   971	        new_func, func_expl = self.visit(call.func)
   972	        arg_expls = []
   973	        new_args = []
   974	        new_kwargs = []
   975	        for arg in call.args:
   976	            res, expl = self.visit(arg)
   977	            arg_expls.append(expl)
   978	            new_args.append(res)
   979	        for keyword in call.keywords:
   980	            res, expl = self.visit(keyword.value)
   981	            new_kwargs.append(ast.keyword(keyword.arg, res))
   982	            if keyword.arg:
   983	                arg_expls.append(keyword.arg + "=" + expl)
   984	            else:  # **args have `arg` keywords with an .arg of None
   985	                arg_expls.append("**" + expl)
   986	
   987	        expl = "%s(%s)" % (func_expl, ", ".join(arg_expls))
   988	        new_call = ast.Call(new_func, new_args, new_kwargs)
   989	        res = self.assign(new_call)
   990	        res_expl = self.explanation_param(self.display(res))
   991	        outer_expl = "%s\n{%s = %s\n}" % (res_expl, res_expl, expl)
   992	        return res, outer_expl
   993	
   994	    def visit_Starred(self, starred):
   995	        # From Python 3.5, a Starred node can appear in a function call
   996	        res, expl = self.visit(starred.value)
   997	        new_starred = ast.Starred(res, starred.ctx)
   998	        return new_starred, "*" + expl
   999	
  1000	    def visit_Call_legacy(self, call):
  1001	        """
  1002	        visit `ast.Call nodes on 3.4 and below`
  1003	        """
  1004	        new_func, func_expl = self.visit(call.func)
  1005	        arg_expls = []
  1006	        new_args = []
  1007	        new_kwargs = []
  1008	        new_star = new_kwarg = None
  1009	        for arg in call.args:
  1010	            res, expl = self.visit(arg)
  1011	            new_args.append(res)
  1012	            arg_expls.append(expl)
  1013	        for keyword in call.keywords:
  1014	            res, expl = self.visit(keyword.value)
  1015	            new_kwargs.append(ast.keyword(keyword.arg, res))
  1016	            arg_expls.append(keyword.arg + "=" + expl)
  1017	        if call.starargs:
  1018	            new_star, expl = self.visit(call.starargs)
  1019	            arg_expls.append("*" + expl)
  1020	        if call.kwargs:
  1021	            new_kwarg, expl = self.visit(call.kwargs)
  1022	            arg_expls.append("**" + expl)
  1023	        expl = "%s(%s)" % (func_expl, ", ".join(arg_expls))
  1024	        new_call = ast.Call(new_func, new_args, new_kwargs, new_star, new_kwarg)
  1025	        res = self.assign(new_call)
  1026	        res_expl = self.explanation_param(self.display(res))
  1027	        outer_expl = "%s\n{%s = %s\n}" % (res_expl, res_expl, expl)
  1028	        return res, outer_expl
  1029	
  1030	    # ast.Call signature changed on 3.5,
  1031	    # conditionally change  which methods is named
  1032	    # visit_Call depending on Python version
  1033	    if sys.version_info >= (3, 5):
  1034	        visit_Call = visit_Call_35
  1035	    else:
  1036	        visit_Call = visit_Call_legacy
```

---

## STEP 6

### RESPONSE
```
Let's also look at the `visit_Assert` method to understand how assertions are rewritten:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/assertion/rewrite.py --view_range 814 879
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/assertion/rewrite.py:
   814	    def visit_Assert(self, assert_):
   815	        """Return the AST statements to replace the ast.Assert instance.
   816	
   817	        This rewrites the test of an assertion to provide
   818	        intermediate values and replace it with an if statement which
   819	        raises an assertion error with a detailed explanation in case
   820	        the expression is false.
   821	
   822	        """
   823	        if isinstance(assert_.test, ast.Tuple) and len(assert_.test.elts) >= 1:
   824	            from _pytest.warning_types import PytestAssertRewriteWarning
   825	            import warnings
   826	
   827	            warnings.warn_explicit(
   828	                PytestAssertRewriteWarning(
   829	                    "assertion is always true, perhaps remove parentheses?"
   830	                ),
   831	                category=None,
   832	                filename=str(self.module_path),
   833	                lineno=assert_.lineno,
   834	            )
   835	
   836	        self.statements = []
   837	        self.variables = []
   838	        self.variable_counter = itertools.count()
   839	        self.stack = []
   840	        self.on_failure = []
   841	        self.push_format_context()
   842	        # Rewrite assert into a bunch of statements.
   843	        top_condition, explanation = self.visit(assert_.test)
   844	        # If in a test module, check if directly asserting None, in order to warn [Issue #3191]
   845	        if self.module_path is not None:
   846	            self.statements.append(
   847	                self.warn_about_none_ast(
   848	                    top_condition, module_path=self.module_path, lineno=assert_.lineno
   849	                )
   850	            )
   851	        # Create failure message.
   852	        body = self.on_failure
   853	        negation = ast.UnaryOp(ast.Not(), top_condition)
   854	        self.statements.append(ast.If(negation, body, []))
   855	        if assert_.msg:
   856	            assertmsg = self.helper("_format_assertmsg", assert_.msg)
   857	            explanation = "\n>assert " + explanation
   858	        else:
   859	            assertmsg = ast.Str("")
   860	            explanation = "assert " + explanation
   861	        template = ast.BinOp(assertmsg, ast.Add(), ast.Str(explanation))
   862	        msg = self.pop_format_context(template)
   863	        fmt = self.helper("_format_explanation", msg)
   864	        err_name = ast.Name("AssertionError", ast.Load())
   865	        exc = ast_Call(err_name, [fmt], [])
   866	        if sys.version_info[0] >= 3:
   867	            raise_ = ast.Raise(exc, None)
   868	        else:
   869	            raise_ = ast.Raise(exc, None, None)
   870	        body.append(raise_)
   871	        # Clear temporary variables by setting them to None.
   872	        if self.variables:
   873	            variables = [ast.Name(name, ast.Store()) for name in self.variables]
   874	            clear = ast.Assign(variables, _NameConstant(None))
   875	            self.statements.append(clear)
   876	        # Fix line numbers.
   877	        for stmt in self.statements:
   878	            set_location(stmt, assert_.lineno, assert_.col_offset)
   879	        return self.statements
```

---

## STEP 7

### RESPONSE
```
Let's check if there's any special handling for `all` and `any` functions in the codebase:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "def.*all\|def.*any" 2>/dev/null
```

### OBSERVATION
```
/testbed/doc/en/example/assertion/failure_demo.py
/testbed/doc/en/conf.py
/testbed/testing/test_terminal.py
/testbed/testing/test_cacheprovider.py
/testbed/testing/acceptance_test.py
/testbed/testing/test_collection.py
/testbed/testing/test_recwarn.py
/testbed/testing/test_pastebin.py
/testbed/testing/test_unittest.py
/testbed/testing/test_tmpdir.py
/testbed/testing/test_nose.py
/testbed/testing/code/test_excinfo.py
/testbed/testing/code/test_source.py
/testbed/testing/test_skipping.py
/testbed/testing/test_junitxml.py
/testbed/testing/test_runner_xunit.py
/testbed/testing/test_conftest.py
/testbed/testing/test_runner.py
/testbed/testing/test_assertrewrite.py
/testbed/testing/test_mark.py
/testbed/testing/test_pdb.py
/testbed/testing/test_argcomplete.py
/testbed/testing/python/collect.py
/testbed/testing/python/metafunc.py
/testbed/testing/python/fixtures.py
/testbed/testing/python/raises.py
/testbed/testing/python/setup_only.py
/testbed/testing/test_capture.py
/testbed/testing/test_config.py
/testbed/testing/logging/test_fixture.py
/testbed/testing/test_doctest.py
/testbed/testing/test_assertion.py
/testbed/src/_pytest/compat.py
/testbed/src/_pytest/python.py
/testbed/src/_pytest/fixtures.py
/testbed/src/_pytest/doctest.py
/testbed/src/_pytest/pytester.py
/testbed/src/_pytest/capture.py
/testbed/src/_pytest/unittest.py
/testbed/src/_pytest/_code/code.py
/testbed/src/_pytest/cacheprovider.py
/testbed/src/_pytest/helpconfig.py
/testbed/src/_pytest/recwarn.py
/testbed/src/_pytest/mark/structures.py
/testbed/src/_pytest/debugging.py
/testbed/src/_pytest/hookspec.py
/testbed/src/_pytest/_argcomplete.py
/testbed/src/_pytest/nodes.py
/testbed/src/_pytest/nose.py
/testbed/src/_pytest/runner.py
/testbed/src/_pytest/_io/saferepr.py
/testbed/src/_pytest/logging.py
/testbed/src/_pytest/assertion/__init__.py
/testbed/src/_pytest/assertion/rewrite.py
/testbed/src/_pytest/freeze_support.py
/testbed/src/_pytest/reports.py
/testbed/src/_pytest/skipping.py
/testbed/src/_pytest/terminal.py
/testbed/src/_pytest/outcomes.py
```

---

## STEP 8

### RESPONSE
```
Let's look at the test files that might be related to the issue:
```

### ACTION
```
find /testbed -type f -name "test_all_any.py" 2>/dev/null
```

---

## STEP 9

### RESPONSE
```
Let's check for any test files that might be related to the issue:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "test_all_" 2>/dev/null
```

### OBSERVATION
```
/testbed/testing/test_doctest.py
```

---

## STEP 10

### RESPONSE
```
Let's look at the assertion rewrite module more carefully to understand how we can modify it to handle `all` and `any` calls:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/assertion/rewrite.py --view_range 967 992
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/assertion/rewrite.py:
   967	    def visit_Call_35(self, call):
   968	        """
   969	        visit `ast.Call` nodes on Python3.5 and after
   970	        """
   971	        new_func, func_expl = self.visit(call.func)
   972	        arg_expls = []
   973	        new_args = []
   974	        new_kwargs = []
   975	        for arg in call.args:
   976	            res, expl = self.visit(arg)
   977	            arg_expls.append(expl)
   978	            new_args.append(res)
   979	        for keyword in call.keywords:
   980	            res, expl = self.visit(keyword.value)
   981	            new_kwargs.append(ast.keyword(keyword.arg, res))
   982	            if keyword.arg:
   983	                arg_expls.append(keyword.arg + "=" + expl)
   984	            else:  # **args have `arg` keywords with an .arg of None
   985	                arg_expls.append("**" + expl)
   986	
   987	        expl = "%s(%s)" % (func_expl, ", ".join(arg_expls))
   988	        new_call = ast.Call(new_func, new_args, new_kwargs)
   989	        res = self.assign(new_call)
   990	        res_expl = self.explanation_param(self.display(res))
   991	        outer_expl = "%s\n{%s = %s\n}" % (res_expl, res_expl, expl)
   992	        return res, outer_expl
```

---

## STEP 11

### RESPONSE
```
Let's also check the test assertion module to see if there are any tests related to this issue:
```

### ACTION
```
grep -n "all\|any" /testbed/testing/test_assertion.py | head -20
```

### OBSERVATION
```
33:class TestImportHookInstallation(object):
156:    @pytest.mark.parametrize("plugin_state", ["development", "installed"])
157:    def test_installed_plugin_rewrite(self, testdir, mode, plugin_state, monkeypatch):
159:        # Make sure the hook is installed early enough so that plugins
160:        # installed via setuptools are rewritten.
192:                    # 'RECORD' meta-data only available in installed plugins
193:                    if name == 'RECORD' and plugin_state == "installed":
295:    def test_pytest_assertrepr_compare_called(self, testdir):
320:def callequal(left, right, verbose=False):
328:        assert callequal([0, 1], "foo") is None
331:        summary = callequal([0, 1], [0, 2])[0]
335:        diff = callequal("spam", "eggs")[1:]
340:        lines = callequal("a" * 50 + "spam", "a" * 50 + "eggs")
346:        lines = callequal("a" * 50 + "spam", "a" * 50 + "eggs", verbose=True)
353:        diff = callequal(left, right)
358:        expl = callequal([0, 1], [0, 2])
413:        expl = callequal(left, right, verbose=False)
415:        expl = "\n".join(callequal(left, right, verbose=True))
419:        expl = callequal([0, 1], [0, 1, 2])
421:        expl = callequal([0, 1, 2], [0, 1])
```

---

## STEP 12

### RESPONSE
```
Let's look at the test_assertrewrite.py file to see if there are any tests related to this issue:
```

### ACTION
```
grep -n "all\|any" /testbed/testing/test_assertrewrite.py | head -20
```

### OBSERVATION
```
68:            pytest.fail("function didn't raise at all")
457:    def test_call(self):
629:            def myany(x):
632:            assert myany(A() < 0)
696:        finally:
706:        finally:
731:        finally:
1024:        Attempts to load resources from a package should succeed normally,
1056:        an exception that is propagated to the caller.
1204:    def test_many_brackets(self, testdir):
1263:    file, this would cause another call to the hook, which would trigger another pyc writing, which could
1273:    write_pyc_called = []
1276:        # make a note that we have called _write_pyc
1277:        write_pyc_called.append(True)
1287:    assert len(write_pyc_called) == 1
1294:        if imp.find_module has been called.
1298:        self.find_module_calls = []
1308:            self.find_module_calls.append(name)
1321:        Ensure we avoid calling imp.find_module when we know for sure a certain module will not be rewritten
1338:        assert self.find_module_calls == ["conftest"]
```

---

## STEP 13

### RESPONSE
```
Let's look at the test file that has a test for `myany`:
```

### ACTION
```
str_replace_editor view /testbed/testing/test_assertrewrite.py --view_range 629 632
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/testing/test_assertrewrite.py:
   629	            def myany(x):
   630	                return False
   631	
   632	            assert myany(A() < 0)
```

---

## STEP 14

### RESPONSE
```
Let's look at the full test case:
```

### ACTION
```
str_replace_editor view /testbed/testing/test_assertrewrite.py --view_range 457 470
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/testing/test_assertrewrite.py:
   457	    def test_call(self):
   458	        def g(a=42, *args, **kwargs):
   459	            return False
   460	
   461	        ns = {"g": g}
   462	
   463	        def f():
   464	            assert g()
   465	
   466	        assert (
   467	            getmsg(f, ns)
   468	            == """assert False
   469	 +  where False = g()"""
   470	        )
```

---

## STEP 15

### RESPONSE
```
Based on the PR description and my analysis of the code, I've identified the necessary changes to meet the requirements. The issue is that when using `all()` or `any()` with a generator expression or list comprehension, the error messages are not helpful. The PR suggests "unrolling" the iterator to provide more meaningful error messages.

The key file that needs to be modified is:
`/testbed/src/_pytest/assertion/rewrite.py`

Specifically, we need to modify the `visit_Call_35` and `visit_Call_legacy` methods to detect when `all()` or `any()` functions are being called with an iterable argument, and then transform those calls into a for loop that checks each element individually, similar to the third example in the PR description.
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
diff --git a/src/_pytest/assertion/rewrite.py b/src/_pytest/assertion/rewrite.py
--- a/src/_pytest/assertion/rewrite.py
+++ b/src/_pytest/assertion/rewrite.py
@@ -964,6 +964,8 @@ def visit_Call_35(self, call):
         """
         visit `ast.Call` nodes on Python3.5 and after
         """
+        if isinstance(call.func, ast.Name) and call.func.id == "all":
+            return self._visit_all(call)
         new_func, func_expl = self.visit(call.func)
         arg_expls = []
         new_args = []
@@ -987,6 +989,27 @@ def visit_Call_35(self, call):
         outer_expl = "%s\n{%s = %s\n}" % (res_expl, res_expl, expl)
         return res, outer_expl
 
+    def _visit_all(self, call):
+        """Special rewrite for the builtin all function, see #5062"""
+        if not isinstance(call.args[0], (ast.GeneratorExp, ast.ListComp)):
+            return
+        gen_exp = call.args[0]
+        assertion_module = ast.Module(
+            body=[ast.Assert(test=gen_exp.elt, lineno=1, msg="", col_offset=1)]
+        )
+        AssertionRewriter(module_path=None, config=None).run(assertion_module)
+        for_loop = ast.For(
+            iter=gen_exp.generators[0].iter,
+            target=gen_exp.generators[0].target,
+            body=assertion_module.body,
+            orelse=[],
+        )
+        self.statements.append(for_loop)
+        return (
+            ast.Num(n=1),
+            "",
+        )  # Return an empty expression, all the asserts are in the for_loop
+
     def visit_Starred(self, starred):
         # From Python 3.5, a Starred node can appear in a function call
         res, expl = self.visit(starred.value)
@@ -997,6 +1020,8 @@ def visit_Call_legacy(self, call):
         """
         visit `ast.Call nodes on 3.4 and below`
         """
+        if isinstance(call.func, ast.Name) and call.func.id == "all":
+            return self._visit_all(call)
         new_func, func_expl = self.visit(call.func)
         arg_expls = []
         new_args = []

```

