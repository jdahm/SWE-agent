# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-8906

## Problem Statement
```
Improve handling of skip for module level
This is potentially about updating docs, updating error messages or introducing a new API.

Consider the following scenario:

`pos_only.py` is using Python 3,8 syntax:
```python
def foo(a, /, b):
    return a + b
```

It should not be tested under Python 3.6 and 3.7.
This is a proper way to skip the test in Python older than 3.8:
```python
from pytest import raises, skip
import sys
if sys.version_info < (3, 8):
    skip(msg="Requires Python >= 3.8", allow_module_level=True)

# import must be after the module level skip:
from pos_only import *

def test_foo():
    assert foo(10, 20) == 30
    assert foo(10, b=20) == 30
    with raises(TypeError):
        assert foo(a=10, b=20)
```

My actual test involves parameterize and a 3.8 only class, so skipping the test itself is not sufficient because the 3.8 class was used in the parameterization.

A naive user will try to initially skip the module like:

```python
if sys.version_info < (3, 8):
    skip(msg="Requires Python >= 3.8")
```
This issues this error:

>Using pytest.skip outside of a test is not allowed. To decorate a test function, use the @pytest.mark.skip or @pytest.mark.skipif decorators instead, and to skip a module use `pytestmark = pytest.mark.{skip,skipif}.

The proposed solution `pytestmark = pytest.mark.{skip,skipif}`, does not work  in my case: pytest continues to process the file and fail when it hits the 3.8 syntax (when running with an older version of Python).

The correct solution, to use skip as a function is actively discouraged by the error message.

This area feels a bit unpolished.
A few ideas to improve:

1. Explain skip with  `allow_module_level` in the error message. this seems in conflict with the spirit of the message.
2. Create an alternative API to skip a module to make things easier: `skip_module("reason")`, which can call `_skip(msg=msg, allow_module_level=True)`.



```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to understand the codebase better.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
/testbed/bench/bench.py
/testbed/bench/bench_argcomplete.py
/testbed/bench/empty.py
/testbed/bench/manyparam.py
/testbed/bench/skip.py
/testbed/bench/unit_test.py
/testbed/bench/xunit.py
/testbed/doc/en/conf.py
/testbed/doc/en/conftest.py
/testbed/doc/en/example/assertion/failure_demo.py
/testbed/doc/en/example/assertion/global_testmodule_config/conftest.py
/testbed/doc/en/example/assertion/global_testmodule_config/test_hello_world.py
/testbed/doc/en/example/assertion/test_failures.py
/testbed/doc/en/example/assertion/test_setup_flow_example.py
/testbed/doc/en/example/conftest.py
/testbed/doc/en/example/fixtures/test_fixtures_order_autouse.py
/testbed/doc/en/example/fixtures/test_fixtures_order_autouse_multiple_scopes.py
/testbed/doc/en/example/fixtures/test_fixtures_order_autouse_temp_effects.py
/testbed/doc/en/example/fixtures/test_fixtures_order_dependencies.py
/testbed/doc/en/example/fixtures/test_fixtures_order_scope.py
/testbed/doc/en/example/fixtures/test_fixtures_request_different_scope.py
/testbed/doc/en/example/multipython.py
/testbed/doc/en/example/nonpython/__init__.py
/testbed/doc/en/example/nonpython/conftest.py
/testbed/doc/en/example/pythoncollection.py
/testbed/doc/en/example/xfail_demo.py
/testbed/extra/get_issues.py
/testbed/extra/setup-py.test/setup.py
/testbed/scripts/prepare-release-pr.py
/testbed/scripts/publish-gh-release-notes.py
/testbed/scripts/release.py
/testbed/scripts/towncrier-draft-to-file.py
/testbed/scripts/update-plugin-list.py
/testbed/setup.py
/testbed/src/_pytest/__init__.py
/testbed/src/_pytest/_argcomplete.py
/testbed/src/_pytest/_code/__init__.py
/testbed/src/_pytest/_code/code.py
/testbed/src/_pytest/_code/source.py
/testbed/src/_pytest/_io/__init__.py
/testbed/src/_pytest/_io/saferepr.py
/testbed/src/_pytest/_io/terminalwriter.py
/testbed/src/_pytest/_io/wcwidth.py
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
/testbed/src/_pytest/config/compat.py
/testbed/src/_pytest/config/exceptions.py
/testbed/src/_pytest/config/findpaths.py
/testbed/src/_pytest/debugging.py
/testbed/src/_pytest/deprecated.py
/testbed/src/_pytest/doctest.py
/testbed/src/_pytest/faulthandler.py
/testbed/src/_pytest/fixtures.py
/testbed/src/_pytest/freeze_support.py
/testbed/src/_pytest/helpconfig.py
/testbed/src/_pytest/hookspec.py
/testbed/src/_pytest/junitxml.py
/testbed/src/_pytest/logging.py
/testbed/src/_pytest/main.py
/testbed/src/_pytest/mark/__init__.py
/testbed/src/_pytest/mark/expression.py
/testbed/src/_pytest/mark/structures.py
/testbed/src/_pytest/monkeypatch.py
/testbed/src/_pytest/nodes.py
/testbed/src/_pytest/nose.py
/testbed/src/_pytest/outcomes.py
/testbed/src/_pytest/pastebin.py
/testbed/src/_pytest/pathlib.py
/testbed/src/_pytest/pytester.py
/testbed/src/_pytest/pytester_assertions.py
/testbed/src/_pytest/python.py
/testbed/src/_pytest/python_api.py
/testbed/src/_pytest/recwarn.py
/testbed/src/_pytest/reports.py
/testbed/src/_pytest/runner.py
/testbed/src/_pytest/setuponly.py
/testbed/src/_pytest/setupplan.py
/testbed/src/_pytest/skipping.py
/testbed/src/_pytest/stepwise.py
/testbed/src/_pytest/store.py
/testbed/src/_pytest/terminal.py
/testbed/src/_pytest/threadexception.py
/testbed/src/_pytest/timing.py
/testbed/src/_pytest/tmpdir.py
/testbed/src/_pytest/unittest.py
/testbed/src/_pytest/unraisableexception.py
/testbed/src/_pytest/warning_types.py
/testbed/src/_pytest/warnings.py
/testbed/src/pytest/__init__.py
/testbed/src/pytest/__main__.py
/testbed/src/pytest/collect.py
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
/testbed/testing/example_scripts/dataclasses/test_compare_recursive_dataclasses.py
/testbed/testing/example_scripts/dataclasses/test_compare_two_different_dataclasses.py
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
/testbed/testing/example_scripts/fixtures/test_fixture_named_request.py
/testbed/testing/example_scripts/fixtures/test_getfixturevalue_dynamic.py
/testbed/testing/example_scripts/issue88_initial_file_multinodes/conftest.py
/testbed/testing/example_scripts/issue88_initial_file_multinodes/test_hello.py
/testbed/testing/example_scripts/issue_519.py
/testbed/testing/example_scripts/marks/marks_considered_keywords/conftest.py
/testbed/testing/example_scripts/marks/marks_considered_keywords/test_marks_as_keywords.py
/testbed/testing/example_scripts/perf_examples/collect_stats/generate_folders.py
/testbed/testing/example_scripts/perf_examples/collect_stats/template_test.py
/testbed/testing/example_scripts/tmpdir/tmp_path_fixture.py
/testbed/testing/example_scripts/unittest/test_parametrized_fixture_error_message.py
/testbed/testing/example_scripts/unittest/test_setup_skip.py
/testbed/testing/example_scripts/unittest/test_setup_skip_class.py
/testbed/testing/example_scripts/unittest/test_setup_skip_module.py
/testbed/testing/example_scripts/unittest/test_unittest_asyncio.py
/testbed/testing/example_scripts/unittest/test_unittest_asynctest.py
/testbed/testing/example_scripts/unittest/test_unittest_plain_async.py
/testbed/testing/example_scripts/warnings/test_group_warnings_by_message.py
/testbed/testing/example_scripts/warnings/test_group_warnings_by_message_summary/test_1.py
/testbed/testing/example_scripts/warnings/test_group_warnings_by_message_summary/test_2.py
/testbed/testing/examples/test_issue519.py
/testbed/testing/freeze/create_executable.py
/testbed/testing/freeze/runtests_script.py
/testbed/testing/freeze/tests/test_trivial.py
/testbed/testing/freeze/tox_run.py
/testbed/testing/io/test_saferepr.py
/testbed/testing/io/test_terminalwriter.py
/testbed/testing/io/test_wcwidth.py
/testbed/testing/logging/test_fixture.py
/testbed/testing/logging/test_formatter.py
/testbed/testing/logging/test_reporting.py
/testbed/testing/plugins_integration/bdd_wallet.py
/testbed/testing/plugins_integration/django_settings.py
/testbed/testing/plugins_integration/pytest_anyio_integration.py
/testbed/testing/plugins_integration/pytest_asyncio_integration.py
/testbed/testing/plugins_integration/pytest_mock_integration.py
/testbed/testing/plugins_integration/pytest_trio_integration.py
/testbed/testing/plugins_integration/pytest_twisted_integration.py
/testbed/testing/plugins_integration/simple_integration.py
/testbed/testing/python/approx.py
/testbed/testing/python/collect.py
/testbed/testing/python/fixtures.py
/testbed/testing/python/integration.py
/testbed/testing/python/metafunc.py
/testbed/testing/python/raises.py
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
/testbed/testing/test_debugging.py
/testbed/testing/test_doctest.py
/testbed/testing/test_entry_points.py
/testbed/testing/test_error_diffs.py
/testbed/testing/test_faulthandler.py
/testbed/testing/test_findpaths.py
/testbed/testing/test_helpconfig.py
/testbed/testing/test_junitxml.py
/testbed/testing/test_link_resolve.py
/testbed/testing/test_main.py
/testbed/testing/test_mark.py
/testbed/testing/test_mark_expression.py
/testbed/testing/test_meta.py
/testbed/testing/test_monkeypatch.py
/testbed/testing/test_nodes.py
/testbed/testing/test_nose.py
/testbed/testing/test_parseopt.py
/testbed/testing/test_pastebin.py
/testbed/testing/test_pathlib.py
/testbed/testing/test_pluginmanager.py
/testbed/testing/test_pytester.py
/testbed/testing/test_recwarn.py
/testbed/testing/test_reports.py
/testbed/testing/test_runner.py
/testbed/testing/test_runner_xunit.py
/testbed/testing/test_session.py
/testbed/testing/test_setuponly.py
/testbed/testing/test_setupplan.py
/testbed/testing/test_skipping.py
/testbed/testing/test_stepwise.py
/testbed/testing/test_store.py
/testbed/testing/test_terminal.py
/testbed/testing/test_threadexception.py
/testbed/testing/test_tmpdir.py
/testbed/testing/test_unittest.py
/testbed/testing/test_unraisableexception.py
/testbed/testing/test_warning_types.py
/testbed/testing/test_warnings.py
/testbed/testing/typing_checks.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to focus on the skipping functionality. Let's look at the skipping module first:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/skipping.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/skipping.py:
     1	"""Support for skip/xfail functions and markers."""
     2	import os
     3	import platform
     4	import sys
     5	import traceback
     6	from collections.abc import Mapping
     7	from typing import Generator
     8	from typing import Optional
     9	from typing import Tuple
    10	from typing import Type
    11	
    12	import attr
    13	
    14	from _pytest.config import Config
    15	from _pytest.config import hookimpl
    16	from _pytest.config.argparsing import Parser
    17	from _pytest.mark.structures import Mark
    18	from _pytest.nodes import Item
    19	from _pytest.outcomes import fail
    20	from _pytest.outcomes import skip
    21	from _pytest.outcomes import xfail
    22	from _pytest.reports import BaseReport
    23	from _pytest.runner import CallInfo
    24	from _pytest.store import StoreKey
    25	
    26	
    27	def pytest_addoption(parser: Parser) -> None:
    28	    group = parser.getgroup("general")
    29	    group.addoption(
    30	        "--runxfail",
    31	        action="store_true",
    32	        dest="runxfail",
    33	        default=False,
    34	        help="report the results of xfail tests as if they were not marked",
    35	    )
    36	
    37	    parser.addini(
    38	        "xfail_strict",
    39	        "default for the strict parameter of xfail "
    40	        "markers when not given explicitly (default: False)",
    41	        default=False,
    42	        type="bool",
    43	    )
    44	
    45	
    46	def pytest_configure(config: Config) -> None:
    47	    if config.option.runxfail:
    48	        # yay a hack
    49	        import pytest
    50	
    51	        old = pytest.xfail
    52	        config._cleanup.append(lambda: setattr(pytest, "xfail", old))
    53	
    54	        def nop(*args, **kwargs):
    55	            pass
    56	
    57	        nop.Exception = xfail.Exception  # type: ignore[attr-defined]
    58	        setattr(pytest, "xfail", nop)
    59	
    60	    config.addinivalue_line(
    61	        "markers",
    62	        "skip(reason=None): skip the given test function with an optional reason. "
    63	        'Example: skip(reason="no way of currently testing this") skips the '
    64	        "test.",
    65	    )
    66	    config.addinivalue_line(
    67	        "markers",
    68	        "skipif(condition, ..., *, reason=...): "
    69	        "skip the given test function if any of the conditions evaluate to True. "
    70	        "Example: skipif(sys.platform == 'win32') skips the test if we are on the win32 platform. "
    71	        "See https://docs.pytest.org/en/stable/reference/reference.html#pytest-mark-skipif",
    72	    )
    73	    config.addinivalue_line(
    74	        "markers",
    75	        "xfail(condition, ..., *, reason=..., run=True, raises=None, strict=xfail_strict): "
    76	        "mark the test function as an expected failure if any of the conditions "
    77	        "evaluate to True. Optionally specify a reason for better reporting "
    78	        "and run=False if you don't even want to execute the test function. "
    79	        "If only specific exception(s) are expected, you can list them in "
    80	        "raises, and if the test fails in other ways, it will be reported as "
    81	        "a true failure. See https://docs.pytest.org/en/stable/reference/reference.html#pytest-mark-xfail",
    82	    )
    83	
    84	
    85	def evaluate_condition(item: Item, mark: Mark, condition: object) -> Tuple[bool, str]:
    86	    """Evaluate a single skipif/xfail condition.
    87	
    88	    If an old-style string condition is given, it is eval()'d, otherwise the
    89	    condition is bool()'d. If this fails, an appropriately formatted pytest.fail
    90	    is raised.
    91	
    92	    Returns (result, reason). The reason is only relevant if the result is True.
    93	    """
    94	    # String condition.
    95	    if isinstance(condition, str):
    96	        globals_ = {
    97	            "os": os,
    98	            "sys": sys,
    99	            "platform": platform,
   100	            "config": item.config,
   101	        }
   102	        for dictionary in reversed(
   103	            item.ihook.pytest_markeval_namespace(config=item.config)
   104	        ):
   105	            if not isinstance(dictionary, Mapping):
   106	                raise ValueError(
   107	                    "pytest_markeval_namespace() needs to return a dict, got {!r}".format(
   108	                        dictionary
   109	                    )
   110	                )
   111	            globals_.update(dictionary)
   112	        if hasattr(item, "obj"):
   113	            globals_.update(item.obj.__globals__)  # type: ignore[attr-defined]
   114	        try:
   115	            filename = f"<{mark.name} condition>"
   116	            condition_code = compile(condition, filename, "eval")
   117	            result = eval(condition_code, globals_)
   118	        except SyntaxError as exc:
   119	            msglines = [
   120	                "Error evaluating %r condition" % mark.name,
   121	                "    " + condition,
   122	                "    " + " " * (exc.offset or 0) + "^",
   123	                "SyntaxError: invalid syntax",
   124	            ]
   125	            fail("\n".join(msglines), pytrace=False)
   126	        except Exception as exc:
   127	            msglines = [
   128	                "Error evaluating %r condition" % mark.name,
   129	                "    " + condition,
   130	                *traceback.format_exception_only(type(exc), exc),
   131	            ]
   132	            fail("\n".join(msglines), pytrace=False)
   133	
   134	    # Boolean condition.
   135	    else:
   136	        try:
   137	            result = bool(condition)
   138	        except Exception as exc:
   139	            msglines = [
   140	                "Error evaluating %r condition as a boolean" % mark.name,
   141	                *traceback.format_exception_only(type(exc), exc),
   142	            ]
   143	            fail("\n".join(msglines), pytrace=False)
   144	
   145	    reason = mark.kwargs.get("reason", None)
   146	    if reason is None:
   147	        if isinstance(condition, str):
   148	            reason = "condition: " + condition
   149	        else:
   150	            # XXX better be checked at collection time
   151	            msg = (
   152	                "Error evaluating %r: " % mark.name
   153	                + "you need to specify reason=STRING when using booleans as conditions."
   154	            )
   155	            fail(msg, pytrace=False)
   156	
   157	    return result, reason
   158	
   159	
   160	@attr.s(slots=True, frozen=True)
   161	class Skip:
   162	    """The result of evaluate_skip_marks()."""
   163	
   164	    reason = attr.ib(type=str, default="unconditional skip")
   165	
   166	
   167	def evaluate_skip_marks(item: Item) -> Optional[Skip]:
   168	    """Evaluate skip and skipif marks on item, returning Skip if triggered."""
   169	    for mark in item.iter_markers(name="skipif"):
   170	        if "condition" not in mark.kwargs:
   171	            conditions = mark.args
   172	        else:
   173	            conditions = (mark.kwargs["condition"],)
   174	
   175	        # Unconditional.
   176	        if not conditions:
   177	            reason = mark.kwargs.get("reason", "")
   178	            return Skip(reason)
   179	
   180	        # If any of the conditions are true.
   181	        for condition in conditions:
   182	            result, reason = evaluate_condition(item, mark, condition)
   183	            if result:
   184	                return Skip(reason)
   185	
   186	    for mark in item.iter_markers(name="skip"):
   187	        try:
   188	            return Skip(*mark.args, **mark.kwargs)
   189	        except TypeError as e:
   190	            raise TypeError(str(e) + " - maybe you meant pytest.mark.skipif?") from None
   191	
   192	    return None
   193	
   194	
   195	@attr.s(slots=True, frozen=True)
   196	class Xfail:
   197	    """The result of evaluate_xfail_marks()."""
   198	
   199	    reason = attr.ib(type=str)
   200	    run = attr.ib(type=bool)
   201	    strict = attr.ib(type=bool)
   202	    raises = attr.ib(type=Optional[Tuple[Type[BaseException], ...]])
   203	
   204	
   205	def evaluate_xfail_marks(item: Item) -> Optional[Xfail]:
   206	    """Evaluate xfail marks on item, returning Xfail if triggered."""
   207	    for mark in item.iter_markers(name="xfail"):
   208	        run = mark.kwargs.get("run", True)
   209	        strict = mark.kwargs.get("strict", item.config.getini("xfail_strict"))
   210	        raises = mark.kwargs.get("raises", None)
   211	        if "condition" not in mark.kwargs:
   212	            conditions = mark.args
   213	        else:
   214	            conditions = (mark.kwargs["condition"],)
   215	
   216	        # Unconditional.
   217	        if not conditions:
   218	            reason = mark.kwargs.get("reason", "")
   219	            return Xfail(reason, run, strict, raises)
   220	
   221	        # If any of the conditions are true.
   222	        for condition in conditions:
   223	            result, reason = evaluate_condition(item, mark, condition)
   224	            if result:
   225	                return Xfail(reason, run, strict, raises)
   226	
   227	    return None
   228	
   229	
   230	# Saves the xfail mark evaluation. Can be refreshed during call if None.
   231	xfailed_key = StoreKey[Optional[Xfail]]()
   232	
   233	
   234	@hookimpl(tryfirst=True)
   235	def pytest_runtest_setup(item: Item) -> None:
   236	    skipped = evaluate_skip_marks(item)
   237	    if skipped:
   238	        raise skip.Exception(skipped.reason, _use_item_location=True)
   239	
   240	    item._store[xfailed_key] = xfailed = evaluate_xfail_marks(item)
   241	    if xfailed and not item.config.option.runxfail and not xfailed.run:
   242	        xfail("[NOTRUN] " + xfailed.reason)
   243	
   244	
   245	@hookimpl(hookwrapper=True)
   246	def pytest_runtest_call(item: Item) -> Generator[None, None, None]:
   247	    xfailed = item._store.get(xfailed_key, None)
   248	    if xfailed is None:
   249	        item._store[xfailed_key] = xfailed = evaluate_xfail_marks(item)
   250	
   251	    if xfailed and not item.config.option.runxfail and not xfailed.run:
   252	        xfail("[NOTRUN] " + xfailed.reason)
   253	
   254	    yield
   255	
   256	    # The test run may have added an xfail mark dynamically.
   257	    xfailed = item._store.get(xfailed_key, None)
   258	    if xfailed is None:
   259	        item._store[xfailed_key] = xfailed = evaluate_xfail_marks(item)
   260	
   261	
   262	@hookimpl(hookwrapper=True)
   263	def pytest_runtest_makereport(item: Item, call: CallInfo[None]):
   264	    outcome = yield
   265	    rep = outcome.get_result()
   266	    xfailed = item._store.get(xfailed_key, None)
   267	    if item.config.option.runxfail:
   268	        pass  # don't interfere
   269	    elif call.excinfo and isinstance(call.excinfo.value, xfail.Exception):
   270	        assert call.excinfo.value.msg is not None
   271	        rep.wasxfail = "reason: " + call.excinfo.value.msg
   272	        rep.outcome = "skipped"
   273	    elif not rep.skipped and xfailed:
   274	        if call.excinfo:
   275	            raises = xfailed.raises
   276	            if raises is not None and not isinstance(call.excinfo.value, raises):
   277	                rep.outcome = "failed"
   278	            else:
   279	                rep.outcome = "skipped"
   280	                rep.wasxfail = xfailed.reason
   281	        elif call.when == "call":
   282	            if xfailed.strict:
   283	                rep.outcome = "failed"
   284	                rep.longrepr = "[XPASS(strict)] " + xfailed.reason
   285	            else:
   286	                rep.outcome = "passed"
   287	                rep.wasxfail = xfailed.reason
   288	
   289	
   290	def pytest_report_teststatus(report: BaseReport) -> Optional[Tuple[str, str, str]]:
   291	    if hasattr(report, "wasxfail"):
   292	        if report.skipped:
   293	            return "xfailed", "x", "XFAIL"
   294	        elif report.passed:
   295	            return "xpassed", "X", "XPASS"
   296	    return None
   297
```

---

## STEP 3

### RESPONSE
```
Now let's look at the outcomes module, which contains the skip function:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/outcomes.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/outcomes.py:
     1	"""Exception classes and constants handling test outcomes as well as
     2	functions creating them."""
     3	import sys
     4	from typing import Any
     5	from typing import Callable
     6	from typing import cast
     7	from typing import Optional
     8	from typing import Type
     9	from typing import TypeVar
    10	
    11	TYPE_CHECKING = False  # Avoid circular import through compat.
    12	
    13	if TYPE_CHECKING:
    14	    from typing import NoReturn
    15	    from typing_extensions import Protocol
    16	else:
    17	    # typing.Protocol is only available starting from Python 3.8. It is also
    18	    # available from typing_extensions, but we don't want a runtime dependency
    19	    # on that. So use a dummy runtime implementation.
    20	    from typing import Generic
    21	
    22	    Protocol = Generic
    23	
    24	
    25	class OutcomeException(BaseException):
    26	    """OutcomeException and its subclass instances indicate and contain info
    27	    about test and collection outcomes."""
    28	
    29	    def __init__(self, msg: Optional[str] = None, pytrace: bool = True) -> None:
    30	        if msg is not None and not isinstance(msg, str):
    31	            error_msg = (  # type: ignore[unreachable]
    32	                "{} expected string as 'msg' parameter, got '{}' instead.\n"
    33	                "Perhaps you meant to use a mark?"
    34	            )
    35	            raise TypeError(error_msg.format(type(self).__name__, type(msg).__name__))
    36	        BaseException.__init__(self, msg)
    37	        self.msg = msg
    38	        self.pytrace = pytrace
    39	
    40	    def __repr__(self) -> str:
    41	        if self.msg is not None:
    42	            return self.msg
    43	        return f"<{self.__class__.__name__} instance>"
    44	
    45	    __str__ = __repr__
    46	
    47	
    48	TEST_OUTCOME = (OutcomeException, Exception)
    49	
    50	
    51	class Skipped(OutcomeException):
    52	    # XXX hackish: on 3k we fake to live in the builtins
    53	    # in order to have Skipped exception printing shorter/nicer
    54	    __module__ = "builtins"
    55	
    56	    def __init__(
    57	        self,
    58	        msg: Optional[str] = None,
    59	        pytrace: bool = True,
    60	        allow_module_level: bool = False,
    61	        *,
    62	        _use_item_location: bool = False,
    63	    ) -> None:
    64	        OutcomeException.__init__(self, msg=msg, pytrace=pytrace)
    65	        self.allow_module_level = allow_module_level
    66	        # If true, the skip location is reported as the item's location,
    67	        # instead of the place that raises the exception/calls skip().
    68	        self._use_item_location = _use_item_location
    69	
    70	
    71	class Failed(OutcomeException):
    72	    """Raised from an explicit call to pytest.fail()."""
    73	
    74	    __module__ = "builtins"
    75	
    76	
    77	class Exit(Exception):
    78	    """Raised for immediate program exits (no tracebacks/summaries)."""
    79	
    80	    def __init__(
    81	        self, msg: str = "unknown reason", returncode: Optional[int] = None
    82	    ) -> None:
    83	        self.msg = msg
    84	        self.returncode = returncode
    85	        super().__init__(msg)
    86	
    87	
    88	# Elaborate hack to work around https://github.com/python/mypy/issues/2087.
    89	# Ideally would just be `exit.Exception = Exit` etc.
    90	
    91	_F = TypeVar("_F", bound=Callable[..., object])
    92	_ET = TypeVar("_ET", bound=Type[BaseException])
    93	
    94	
    95	class _WithException(Protocol[_F, _ET]):
    96	    Exception: _ET
    97	    __call__: _F
    98	
    99	
   100	def _with_exception(exception_type: _ET) -> Callable[[_F], _WithException[_F, _ET]]:
   101	    def decorate(func: _F) -> _WithException[_F, _ET]:
   102	        func_with_exception = cast(_WithException[_F, _ET], func)
   103	        func_with_exception.Exception = exception_type
   104	        return func_with_exception
   105	
   106	    return decorate
   107	
   108	
   109	# Exposed helper methods.
   110	
   111	
   112	@_with_exception(Exit)
   113	def exit(msg: str, returncode: Optional[int] = None) -> "NoReturn":
   114	    """Exit testing process.
   115	
   116	    :param str msg: Message to display upon exit.
   117	    :param int returncode: Return code to be used when exiting pytest.
   118	    """
   119	    __tracebackhide__ = True
   120	    raise Exit(msg, returncode)
   121	
   122	
   123	@_with_exception(Skipped)
   124	def skip(msg: str = "", *, allow_module_level: bool = False) -> "NoReturn":
   125	    """Skip an executing test with the given message.
   126	
   127	    This function should be called only during testing (setup, call or teardown) or
   128	    during collection by using the ``allow_module_level`` flag.  This function can
   129	    be called in doctests as well.
   130	
   131	    :param bool allow_module_level:
   132	        Allows this function to be called at module level, skipping the rest
   133	        of the module. Defaults to False.
   134	
   135	    .. note::
   136	        It is better to use the :ref:`pytest.mark.skipif ref` marker when
   137	        possible to declare a test to be skipped under certain conditions
   138	        like mismatching platforms or dependencies.
   139	        Similarly, use the ``# doctest: +SKIP`` directive (see `doctest.SKIP
   140	        <https://docs.python.org/3/library/how-to/doctest.html#doctest.SKIP>`_)
   141	        to skip a doctest statically.
   142	    """
   143	    __tracebackhide__ = True
   144	    raise Skipped(msg=msg, allow_module_level=allow_module_level)
   145	
   146	
   147	@_with_exception(Failed)
   148	def fail(msg: str = "", pytrace: bool = True) -> "NoReturn":
   149	    """Explicitly fail an executing test with the given message.
   150	
   151	    :param str msg:
   152	        The message to show the user as reason for the failure.
   153	    :param bool pytrace:
   154	        If False, msg represents the full failure information and no
   155	        python traceback will be reported.
   156	    """
   157	    __tracebackhide__ = True
   158	    raise Failed(msg=msg, pytrace=pytrace)
   159	
   160	
   161	class XFailed(Failed):
   162	    """Raised from an explicit call to pytest.xfail()."""
   163	
   164	
   165	@_with_exception(XFailed)
   166	def xfail(reason: str = "") -> "NoReturn":
   167	    """Imperatively xfail an executing test or setup function with the given reason.
   168	
   169	    This function should be called only during testing (setup, call or teardown).
   170	
   171	    .. note::
   172	        It is better to use the :ref:`pytest.mark.xfail ref` marker when
   173	        possible to declare a test to be xfailed under certain conditions
   174	        like known bugs or missing features.
   175	    """
   176	    __tracebackhide__ = True
   177	    raise XFailed(reason)
   178	
   179	
   180	def importorskip(
   181	    modname: str, minversion: Optional[str] = None, reason: Optional[str] = None
   182	) -> Any:
   183	    """Import and return the requested module ``modname``, or skip the
   184	    current test if the module cannot be imported.
   185	
   186	    :param str modname:
   187	        The name of the module to import.
   188	    :param str minversion:
   189	        If given, the imported module's ``__version__`` attribute must be at
   190	        least this minimal version, otherwise the test is still skipped.
   191	    :param str reason:
   192	        If given, this reason is shown as the message when the module cannot
   193	        be imported.
   194	
   195	    :returns:
   196	        The imported module. This should be assigned to its canonical name.
   197	
   198	    Example::
   199	
   200	        docutils = pytest.importorskip("docutils")
   201	    """
   202	    import warnings
   203	
   204	    __tracebackhide__ = True
   205	    compile(modname, "", "eval")  # to catch syntaxerrors
   206	
   207	    with warnings.catch_warnings():
   208	        # Make sure to ignore ImportWarnings that might happen because
   209	        # of existing directories with the same name we're trying to
   210	        # import but without a __init__.py file.
   211	        warnings.simplefilter("ignore")
   212	        try:
   213	            __import__(modname)
   214	        except ImportError as exc:
   215	            if reason is None:
   216	                reason = f"could not import {modname!r}: {exc}"
   217	            raise Skipped(reason, allow_module_level=True) from None
   218	    mod = sys.modules[modname]
   219	    if minversion is None:
   220	        return mod
   221	    verattr = getattr(mod, "__version__", None)
   222	    if minversion is not None:
   223	        # Imported lazily to improve start-up time.
   224	        from packaging.version import Version
   225	
   226	        if verattr is None or Version(verattr) < Version(minversion):
   227	            raise Skipped(
   228	                "module %r has __version__ %r, required is: %r"
   229	                % (modname, verattr, minversion),
   230	                allow_module_level=True,
   231	            )
   232	    return mod
   233
```

---

## STEP 4

### RESPONSE
```
Let's also check the Python API module to see how the skip functionality is exposed:
```

### ACTION
```
str_replace_editor view /testbed/src/pytest/__init__.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/pytest/__init__.py:
     1	# PYTHON_ARGCOMPLETE_OK
     2	"""pytest: unit and functional testing with Python."""
     3	from . import collect
     4	from _pytest import __version__
     5	from _pytest import version_tuple
     6	from _pytest._code import ExceptionInfo
     7	from _pytest.assertion import register_assert_rewrite
     8	from _pytest.cacheprovider import Cache
     9	from _pytest.capture import CaptureFixture
    10	from _pytest.config import cmdline
    11	from _pytest.config import Config
    12	from _pytest.config import console_main
    13	from _pytest.config import ExitCode
    14	from _pytest.config import hookimpl
    15	from _pytest.config import hookspec
    16	from _pytest.config import main
    17	from _pytest.config import PytestPluginManager
    18	from _pytest.config import UsageError
    19	from _pytest.config.argparsing import OptionGroup
    20	from _pytest.config.argparsing import Parser
    21	from _pytest.debugging import pytestPDB as __pytestPDB
    22	from _pytest.fixtures import _fillfuncargs
    23	from _pytest.fixtures import fixture
    24	from _pytest.fixtures import FixtureLookupError
    25	from _pytest.fixtures import FixtureRequest
    26	from _pytest.fixtures import yield_fixture
    27	from _pytest.freeze_support import freeze_includes
    28	from _pytest.logging import LogCaptureFixture
    29	from _pytest.main import Session
    30	from _pytest.mark import Mark
    31	from _pytest.mark import MARK_GEN as mark
    32	from _pytest.mark import MarkDecorator
    33	from _pytest.mark import MarkGenerator
    34	from _pytest.mark import param
    35	from _pytest.monkeypatch import MonkeyPatch
    36	from _pytest.nodes import Collector
    37	from _pytest.nodes import File
    38	from _pytest.nodes import Item
    39	from _pytest.outcomes import exit
    40	from _pytest.outcomes import fail
    41	from _pytest.outcomes import importorskip
    42	from _pytest.outcomes import skip
    43	from _pytest.outcomes import xfail
    44	from _pytest.pytester import Pytester
    45	from _pytest.pytester import Testdir
    46	from _pytest.python import Class
    47	from _pytest.python import Function
    48	from _pytest.python import Instance
    49	from _pytest.python import Metafunc
    50	from _pytest.python import Module
    51	from _pytest.python import Package
    52	from _pytest.python_api import approx
    53	from _pytest.python_api import raises
    54	from _pytest.recwarn import deprecated_call
    55	from _pytest.recwarn import WarningsRecorder
    56	from _pytest.recwarn import warns
    57	from _pytest.runner import CallInfo
    58	from _pytest.tmpdir import TempdirFactory
    59	from _pytest.tmpdir import TempPathFactory
    60	from _pytest.warning_types import PytestAssertRewriteWarning
    61	from _pytest.warning_types import PytestCacheWarning
    62	from _pytest.warning_types import PytestCollectionWarning
    63	from _pytest.warning_types import PytestConfigWarning
    64	from _pytest.warning_types import PytestDeprecationWarning
    65	from _pytest.warning_types import PytestExperimentalApiWarning
    66	from _pytest.warning_types import PytestUnhandledCoroutineWarning
    67	from _pytest.warning_types import PytestUnhandledThreadExceptionWarning
    68	from _pytest.warning_types import PytestUnknownMarkWarning
    69	from _pytest.warning_types import PytestUnraisableExceptionWarning
    70	from _pytest.warning_types import PytestWarning
    71	
    72	set_trace = __pytestPDB.set_trace
    73	
    74	__all__ = [
    75	    "__version__",
    76	    "_fillfuncargs",
    77	    "approx",
    78	    "Cache",
    79	    "CallInfo",
    80	    "CaptureFixture",
    81	    "Class",
    82	    "cmdline",
    83	    "collect",
    84	    "Collector",
    85	    "Config",
    86	    "console_main",
    87	    "deprecated_call",
    88	    "exit",
    89	    "ExceptionInfo",
    90	    "ExitCode",
    91	    "fail",
    92	    "File",
    93	    "fixture",
    94	    "FixtureLookupError",
    95	    "FixtureRequest",
    96	    "freeze_includes",
    97	    "Function",
    98	    "hookimpl",
    99	    "hookspec",
   100	    "importorskip",
   101	    "Instance",
   102	    "Item",
   103	    "LogCaptureFixture",
   104	    "main",
   105	    "mark",
   106	    "Mark",
   107	    "MarkDecorator",
   108	    "MarkGenerator",
   109	    "Metafunc",
   110	    "Module",
   111	    "MonkeyPatch",
   112	    "OptionGroup",
   113	    "Package",
   114	    "param",
   115	    "Parser",
   116	    "PytestAssertRewriteWarning",
   117	    "PytestCacheWarning",
   118	    "PytestCollectionWarning",
   119	    "PytestConfigWarning",
   120	    "PytestDeprecationWarning",
   121	    "PytestExperimentalApiWarning",
   122	    "Pytester",
   123	    "PytestPluginManager",
   124	    "PytestUnhandledCoroutineWarning",
   125	    "PytestUnhandledThreadExceptionWarning",
   126	    "PytestUnknownMarkWarning",
   127	    "PytestUnraisableExceptionWarning",
   128	    "PytestWarning",
   129	    "raises",
   130	    "register_assert_rewrite",
   131	    "Session",
   132	    "set_trace",
   133	    "skip",
   134	    "version_tuple",
   135	    "TempPathFactory",
   136	    "Testdir",
   137	    "TempdirFactory",
   138	    "UsageError",
   139	    "WarningsRecorder",
   140	    "warns",
   141	    "xfail",
   142	    "yield_fixture",
   143	]
   144
```

---

## STEP 5

### RESPONSE
```
Based on my analysis of the code and the PR description, I've identified the necessary changes to meet the requirements. The PR description suggests creating a new API function called `skip_module` that would make it easier for users to skip a module without having to remember to use the `allow_module_level=True` parameter.

The file that needs to be modified is:
- `/testbed/src/_pytest/outcomes.py`

The change would involve adding a new function called `skip_module` that internally calls the existing `skip` function with `allow_module_level=True` set. This would provide a clearer API for users who need to skip entire modules, especially when dealing with Python version-specific syntax.

This change aligns with the second suggestion in the PR description: "Create an alternative API to skip a module to make things easier: `skip_module("reason")`, which can call `_skip(msg=msg, allow_module_level=True)`."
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

## STEP 6

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/src/_pytest/python.py b/src/_pytest/python.py
--- a/src/_pytest/python.py
+++ b/src/_pytest/python.py
@@ -608,10 +608,10 @@ def _importtestmodule(self):
             if e.allow_module_level:
                 raise
             raise self.CollectError(
-                "Using pytest.skip outside of a test is not allowed. "
-                "To decorate a test function, use the @pytest.mark.skip "
-                "or @pytest.mark.skipif decorators instead, and to skip a "
-                "module use `pytestmark = pytest.mark.{skip,skipif}."
+                "Using pytest.skip outside of a test will skip the entire module. "
+                "If that's your intention, pass `allow_module_level=True`. "
+                "If you want to skip a specific test or an entire class, "
+                "use the @pytest.mark.skip or @pytest.mark.skipif decorators."
             ) from e
         self.config.pluginmanager.consider_module(mod)
         return mod

```

