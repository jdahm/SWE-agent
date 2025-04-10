# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-7373

## Problem Statement
```
Incorrect caching of skipif/xfail string condition evaluation
Version: pytest 5.4.3, current master

pytest caches the evaluation of the string in e.g. `@pytest.mark.skipif("sys.platform == 'win32'")`. The caching key is only the string itself (see `cached_eval` in `_pytest/mark/evaluate.py`). However, the evaluation also depends on the item's globals, so the caching can lead to incorrect results. Example:

```py
# test_module_1.py
import pytest

skip = True

@pytest.mark.skipif("skip")
def test_should_skip():
    assert False
```

```py
# test_module_2.py
import pytest

skip = False

@pytest.mark.skipif("skip")
def test_should_not_skip():
    assert False
```

Running `pytest test_module_1.py test_module_2.py`.

Expected: `test_should_skip` is skipped, `test_should_not_skip` is not skipped.

Actual: both are skipped.

---

I think the most appropriate fix is to simply remove the caching, which I don't think is necessary really, and inline `cached_eval` into `MarkEvaluator._istrue`.

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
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
/testbed/doc/en/conf.py
/testbed/doc/en/conftest.py
/testbed/doc/en/example/assertion/failure_demo.py
/testbed/doc/en/example/assertion/global_testmodule_config/conftest.py
/testbed/doc/en/example/assertion/global_testmodule_config/test_hello_world.py
/testbed/doc/en/example/assertion/test_failures.py
/testbed/doc/en/example/assertion/test_setup_flow_example.py
/testbed/doc/en/example/conftest.py
/testbed/doc/en/example/fixtures/test_fixtures_order.py
/testbed/doc/en/example/multipython.py
/testbed/doc/en/example/nonpython/__init__.py
/testbed/doc/en/example/nonpython/conftest.py
/testbed/doc/en/example/pythoncollection.py
/testbed/doc/en/example/xfail_demo.py
/testbed/extra/get_issues.py
/testbed/extra/setup-py.test/setup.py
/testbed/scripts/append_codecov_token.py
/testbed/scripts/publish-gh-release-notes.py
/testbed/scripts/release-on-comment.py
/testbed/scripts/release.py
/testbed/scripts/towncrier-draft-to-file.py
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
/testbed/src/_pytest/mark/evaluate.py
/testbed/src/_pytest/mark/expression.py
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
/testbed/src/_pytest/store.py
/testbed/src/_pytest/terminal.py
/testbed/src/_pytest/timing.py
/testbed/src/_pytest/tmpdir.py
/testbed/src/_pytest/unittest.py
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
/testbed/testing/example_scripts/tmpdir/tmpdir_fixture.py
/testbed/testing/example_scripts/unittest/test_parametrized_fixture_error_message.py
/testbed/testing/example_scripts/unittest/test_setup_skip.py
/testbed/testing/example_scripts/unittest/test_setup_skip_class.py
/testbed/testing/example_scripts/unittest/test_setup_skip_module.py
/testbed/testing/example_scripts/unittest/test_unittest_asyncio.py
/testbed/testing/example_scripts/unittest/test_unittest_asynctest.py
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
/testbed/testing/test_resultlog.py
/testbed/testing/test_runner.py
/testbed/testing/test_runner_xunit.py
/testbed/testing/test_session.py
/testbed/testing/test_setuponly.py
/testbed/testing/test_setupplan.py
/testbed/testing/test_skipping.py
/testbed/testing/test_stepwise.py
/testbed/testing/test_store.py
/testbed/testing/test_terminal.py
/testbed/testing/test_tmpdir.py
/testbed/testing/test_unittest.py
/testbed/testing/test_warning_types.py
/testbed/testing/test_warnings.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to look at the file `_pytest/mark/evaluate.py` which contains the `cached_eval` function that's causing the issue. Let's examine this file:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/mark/evaluate.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/mark/evaluate.py:
     1	import os
     2	import platform
     3	import sys
     4	import traceback
     5	from typing import Any
     6	from typing import Dict
     7	from typing import List
     8	from typing import Optional
     9	
    10	from ..outcomes import fail
    11	from ..outcomes import TEST_OUTCOME
    12	from .structures import Mark
    13	from _pytest.config import Config
    14	from _pytest.nodes import Item
    15	from _pytest.store import StoreKey
    16	
    17	
    18	evalcache_key = StoreKey[Dict[str, Any]]()
    19	
    20	
    21	def cached_eval(config: Config, expr: str, d: Dict[str, object]) -> Any:
    22	    default = {}  # type: Dict[str, object]
    23	    evalcache = config._store.setdefault(evalcache_key, default)
    24	    try:
    25	        return evalcache[expr]
    26	    except KeyError:
    27	        import _pytest._code
    28	
    29	        exprcode = _pytest._code.compile(expr, mode="eval")
    30	        evalcache[expr] = x = eval(exprcode, d)
    31	        return x
    32	
    33	
    34	class MarkEvaluator:
    35	    def __init__(self, item: Item, name: str) -> None:
    36	        self.item = item
    37	        self._marks = None  # type: Optional[List[Mark]]
    38	        self._mark = None  # type: Optional[Mark]
    39	        self._mark_name = name
    40	
    41	    def __bool__(self) -> bool:
    42	        # don't cache here to prevent staleness
    43	        return bool(self._get_marks())
    44	
    45	    def wasvalid(self) -> bool:
    46	        return not hasattr(self, "exc")
    47	
    48	    def _get_marks(self) -> List[Mark]:
    49	        return list(self.item.iter_markers(name=self._mark_name))
    50	
    51	    def invalidraise(self, exc) -> Optional[bool]:
    52	        raises = self.get("raises")
    53	        if not raises:
    54	            return None
    55	        return not isinstance(exc, raises)
    56	
    57	    def istrue(self) -> bool:
    58	        try:
    59	            return self._istrue()
    60	        except TEST_OUTCOME:
    61	            self.exc = sys.exc_info()
    62	            if isinstance(self.exc[1], SyntaxError):
    63	                # TODO: Investigate why SyntaxError.offset is Optional, and if it can be None here.
    64	                assert self.exc[1].offset is not None
    65	                msg = [" " * (self.exc[1].offset + 4) + "^"]
    66	                msg.append("SyntaxError: invalid syntax")
    67	            else:
    68	                msg = traceback.format_exception_only(*self.exc[:2])
    69	            fail(
    70	                "Error evaluating %r expression\n"
    71	                "    %s\n"
    72	                "%s" % (self._mark_name, self.expr, "\n".join(msg)),
    73	                pytrace=False,
    74	            )
    75	
    76	    def _getglobals(self) -> Dict[str, object]:
    77	        d = {"os": os, "sys": sys, "platform": platform, "config": self.item.config}
    78	        if hasattr(self.item, "obj"):
    79	            d.update(self.item.obj.__globals__)  # type: ignore[attr-defined] # noqa: F821
    80	        return d
    81	
    82	    def _istrue(self) -> bool:
    83	        if hasattr(self, "result"):
    84	            result = getattr(self, "result")  # type: bool
    85	            return result
    86	        self._marks = self._get_marks()
    87	
    88	        if self._marks:
    89	            self.result = False
    90	            for mark in self._marks:
    91	                self._mark = mark
    92	                if "condition" not in mark.kwargs:
    93	                    args = mark.args
    94	                else:
    95	                    args = (mark.kwargs["condition"],)
    96	
    97	                for expr in args:
    98	                    self.expr = expr
    99	                    if isinstance(expr, str):
   100	                        d = self._getglobals()
   101	                        result = cached_eval(self.item.config, expr, d)
   102	                    else:
   103	                        if "reason" not in mark.kwargs:
   104	                            # XXX better be checked at collection time
   105	                            msg = (
   106	                                "you need to specify reason=STRING "
   107	                                "when using booleans as conditions."
   108	                            )
   109	                            fail(msg)
   110	                        result = bool(expr)
   111	                    if result:
   112	                        self.result = True
   113	                        self.reason = mark.kwargs.get("reason", None)
   114	                        self.expr = expr
   115	                        return self.result
   116	
   117	                if not args:
   118	                    self.result = True
   119	                    self.reason = mark.kwargs.get("reason", None)
   120	                    return self.result
   121	        return False
   122	
   123	    def get(self, attr, default=None):
   124	        if self._mark is None:
   125	            return default
   126	        return self._mark.kwargs.get(attr, default)
   127	
   128	    def getexplanation(self):
   129	        expl = getattr(self, "reason", None) or self.get("reason", None)
   130	        if not expl:
   131	            if not hasattr(self, "expr"):
   132	                return ""
   133	            else:
   134	                return "condition: " + str(self.expr)
   135	        return expl
   136
```

---

## STEP 3

### RESPONSE
```
Now, let's also look at the skipping module to understand how the `MarkEvaluator` is used:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/skipping.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/skipping.py:
     1	""" support for skip/xfail functions and markers. """
     2	from typing import Optional
     3	from typing import Tuple
     4	
     5	from _pytest.config import Config
     6	from _pytest.config import hookimpl
     7	from _pytest.config.argparsing import Parser
     8	from _pytest.mark.evaluate import MarkEvaluator
     9	from _pytest.nodes import Item
    10	from _pytest.outcomes import fail
    11	from _pytest.outcomes import skip
    12	from _pytest.outcomes import xfail
    13	from _pytest.python import Function
    14	from _pytest.reports import BaseReport
    15	from _pytest.runner import CallInfo
    16	from _pytest.store import StoreKey
    17	
    18	
    19	skipped_by_mark_key = StoreKey[bool]()
    20	evalxfail_key = StoreKey[MarkEvaluator]()
    21	unexpectedsuccess_key = StoreKey[str]()
    22	
    23	
    24	def pytest_addoption(parser: Parser) -> None:
    25	    group = parser.getgroup("general")
    26	    group.addoption(
    27	        "--runxfail",
    28	        action="store_true",
    29	        dest="runxfail",
    30	        default=False,
    31	        help="report the results of xfail tests as if they were not marked",
    32	    )
    33	
    34	    parser.addini(
    35	        "xfail_strict",
    36	        "default for the strict parameter of xfail "
    37	        "markers when not given explicitly (default: False)",
    38	        default=False,
    39	        type="bool",
    40	    )
    41	
    42	
    43	def pytest_configure(config: Config) -> None:
    44	    if config.option.runxfail:
    45	        # yay a hack
    46	        import pytest
    47	
    48	        old = pytest.xfail
    49	        config._cleanup.append(lambda: setattr(pytest, "xfail", old))
    50	
    51	        def nop(*args, **kwargs):
    52	            pass
    53	
    54	        nop.Exception = xfail.Exception  # type: ignore[attr-defined] # noqa: F821
    55	        setattr(pytest, "xfail", nop)
    56	
    57	    config.addinivalue_line(
    58	        "markers",
    59	        "skip(reason=None): skip the given test function with an optional reason. "
    60	        'Example: skip(reason="no way of currently testing this") skips the '
    61	        "test.",
    62	    )
    63	    config.addinivalue_line(
    64	        "markers",
    65	        "skipif(condition): skip the given test function if eval(condition) "
    66	        "results in a True value.  Evaluation happens within the "
    67	        "module global context. Example: skipif('sys.platform == \"win32\"') "
    68	        "skips the test if we are on the win32 platform. see "
    69	        "https://docs.pytest.org/en/latest/skipping.html",
    70	    )
    71	    config.addinivalue_line(
    72	        "markers",
    73	        "xfail(condition, reason=None, run=True, raises=None, strict=False): "
    74	        "mark the test function as an expected failure if eval(condition) "
    75	        "has a True value. Optionally specify a reason for better reporting "
    76	        "and run=False if you don't even want to execute the test function. "
    77	        "If only specific exception(s) are expected, you can list them in "
    78	        "raises, and if the test fails in other ways, it will be reported as "
    79	        "a true failure. See https://docs.pytest.org/en/latest/skipping.html",
    80	    )
    81	
    82	
    83	@hookimpl(tryfirst=True)
    84	def pytest_runtest_setup(item: Item) -> None:
    85	    # Check if skip or skipif are specified as pytest marks
    86	    item._store[skipped_by_mark_key] = False
    87	    eval_skipif = MarkEvaluator(item, "skipif")
    88	    if eval_skipif.istrue():
    89	        item._store[skipped_by_mark_key] = True
    90	        skip(eval_skipif.getexplanation())
    91	
    92	    for skip_info in item.iter_markers(name="skip"):
    93	        item._store[skipped_by_mark_key] = True
    94	        if "reason" in skip_info.kwargs:
    95	            skip(skip_info.kwargs["reason"])
    96	        elif skip_info.args:
    97	            skip(skip_info.args[0])
    98	        else:
    99	            skip("unconditional skip")
   100	
   101	    item._store[evalxfail_key] = MarkEvaluator(item, "xfail")
   102	    check_xfail_no_run(item)
   103	
   104	
   105	@hookimpl(hookwrapper=True)
   106	def pytest_pyfunc_call(pyfuncitem: Function):
   107	    check_xfail_no_run(pyfuncitem)
   108	    outcome = yield
   109	    passed = outcome.excinfo is None
   110	    if passed:
   111	        check_strict_xfail(pyfuncitem)
   112	
   113	
   114	def check_xfail_no_run(item: Item) -> None:
   115	    """check xfail(run=False)"""
   116	    if not item.config.option.runxfail:
   117	        evalxfail = item._store[evalxfail_key]
   118	        if evalxfail.istrue():
   119	            if not evalxfail.get("run", True):
   120	                xfail("[NOTRUN] " + evalxfail.getexplanation())
   121	
   122	
   123	def check_strict_xfail(pyfuncitem: Function) -> None:
   124	    """check xfail(strict=True) for the given PASSING test"""
   125	    evalxfail = pyfuncitem._store[evalxfail_key]
   126	    if evalxfail.istrue():
   127	        strict_default = pyfuncitem.config.getini("xfail_strict")
   128	        is_strict_xfail = evalxfail.get("strict", strict_default)
   129	        if is_strict_xfail:
   130	            del pyfuncitem._store[evalxfail_key]
   131	            explanation = evalxfail.getexplanation()
   132	            fail("[XPASS(strict)] " + explanation, pytrace=False)
   133	
   134	
   135	@hookimpl(hookwrapper=True)
   136	def pytest_runtest_makereport(item: Item, call: CallInfo[None]):
   137	    outcome = yield
   138	    rep = outcome.get_result()
   139	    evalxfail = item._store.get(evalxfail_key, None)
   140	    # unittest special case, see setting of unexpectedsuccess_key
   141	    if unexpectedsuccess_key in item._store and rep.when == "call":
   142	        reason = item._store[unexpectedsuccess_key]
   143	        if reason:
   144	            rep.longrepr = "Unexpected success: {}".format(reason)
   145	        else:
   146	            rep.longrepr = "Unexpected success"
   147	        rep.outcome = "failed"
   148	
   149	    elif item.config.option.runxfail:
   150	        pass  # don't interfere
   151	    elif call.excinfo and isinstance(call.excinfo.value, xfail.Exception):
   152	        assert call.excinfo.value.msg is not None
   153	        rep.wasxfail = "reason: " + call.excinfo.value.msg
   154	        rep.outcome = "skipped"
   155	    elif evalxfail and not rep.skipped and evalxfail.wasvalid() and evalxfail.istrue():
   156	        if call.excinfo:
   157	            if evalxfail.invalidraise(call.excinfo.value):
   158	                rep.outcome = "failed"
   159	            else:
   160	                rep.outcome = "skipped"
   161	                rep.wasxfail = evalxfail.getexplanation()
   162	        elif call.when == "call":
   163	            strict_default = item.config.getini("xfail_strict")
   164	            is_strict_xfail = evalxfail.get("strict", strict_default)
   165	            explanation = evalxfail.getexplanation()
   166	            if is_strict_xfail:
   167	                rep.outcome = "failed"
   168	                rep.longrepr = "[XPASS(strict)] {}".format(explanation)
   169	            else:
   170	                rep.outcome = "passed"
   171	                rep.wasxfail = explanation
   172	    elif (
   173	        item._store.get(skipped_by_mark_key, True)
   174	        and rep.skipped
   175	        and type(rep.longrepr) is tuple
   176	    ):
   177	        # skipped by mark.skipif; change the location of the failure
   178	        # to point to the item definition, otherwise it will display
   179	        # the location of where the skip exception was raised within pytest
   180	        _, _, reason = rep.longrepr
   181	        filename, line = item.reportinfo()[:2]
   182	        assert line is not None
   183	        rep.longrepr = str(filename), line + 1, reason
   184	
   185	
   186	# called by terminalreporter progress reporting
   187	
   188	
   189	def pytest_report_teststatus(report: BaseReport) -> Optional[Tuple[str, str, str]]:
   190	    if hasattr(report, "wasxfail"):
   191	        if report.skipped:
   192	            return "xfailed", "x", "XFAIL"
   193	        elif report.passed:
   194	            return "xpassed", "X", "XPASS"
   195	    return None
   196
```

---

## STEP 4

### RESPONSE
```
Let's also look at the mark structures to understand how the markers are defined:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/mark/structures.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import collections.abc
     2 import inspect
     3 import typing
     4 import warnings
     5 from typing import Any
     6 from typing import Callable
     7 from typing import Iterable
     8 from typing import List
     9 from typing import Mapping
    10 from typing import NamedTuple
    11 from typing import Optional
    12 from typing import Sequence
    13 from typing import Set
    14 from typing import Tuple
    15 from typing import TypeVar
    16 from typing import Union
    17 
    18 import attr
    19 
    20 from .._code import getfslineno
    21 from ..compat import ascii_escaped
    22 from ..compat import NOTSET
    23 from ..compat import NotSetType
    24 from ..compat import overload
    25 from ..compat import TYPE_CHECKING
    26 from _pytest.config import Config
    27 from _pytest.outcomes import fail
    28 from _pytest.warning_types import PytestUnknownMarkWarning
    29 
    30 if TYPE_CHECKING:
    31     from _pytest.python import FunctionDefinition
    32 
    33 
    34 EMPTY_PARAMETERSET_OPTION = "empty_parameter_set_mark"
    35 
    36 
    37 def istestfunc(func) -> bool:
    38     return (
    39         hasattr(func, "__call__")
    40         and getattr(func, "__name__", "<lambda>") != "<lambda>"
    41     )
    42 
    43 
    44 def get_empty_parameterset_mark(
    45     config: Config, argnames: Sequence[str], func
    46 ) -> "MarkDecorator":
    47 ... eliding lines 47-69 ...
    70 
    71 
    72 class ParameterSet(
    73     NamedTuple(
    74         "ParameterSet",
    75         [
    76             ("values", Sequence[Union[object, NotSetType]]),
    77             ("marks", "typing.Collection[Union[MarkDecorator, Mark]]"),
    78             ("id", Optional[str]),
    79         ],
    80     )
    81 ):
    82     @classmethod
    83     def param(
    84         cls,
    85         *values: object,
    86         marks: "Union[MarkDecorator, typing.Collection[Union[MarkDecorator, Mark]]]" = (),
    87         id: Optional[str] = None
    88     ) -> "ParameterSet":
    89 ... eliding lines 89-101 ...
   102 
   103     @classmethod
   104     def extract_from(
   105         cls,
   106         parameterset: Union["ParameterSet", Sequence[object], object],
   107         force_tuple: bool = False,
   108     ) -> "ParameterSet":
   109 ... eliding lines 109-129 ...
   130 
   131     @staticmethod
   132     def _parse_parametrize_args(
   133         argnames: Union[str, List[str], Tuple[str, ...]],
   134         argvalues: Iterable[Union["ParameterSet", Sequence[object], object]],
   135         *args,
   136         **kwargs
   137     ) -> Tuple[Union[List[str], Tuple[str, ...]], bool]:
   138 ... eliding lines 138-143 ...
   144 
   145     @staticmethod
   146     def _parse_parametrize_parameters(
   147         argvalues: Iterable[Union["ParameterSet", Sequence[object], object]],
   148         force_tuple: bool,
   149     ) -> List["ParameterSet"]:
   150         return [
   151             ParameterSet.extract_from(x, force_tuple=force_tuple) for x in argvalues
   152         ]
   153 
   154     @classmethod
   155     def _for_parametrize(
   156         cls,
   157         argnames: Union[str, List[str], Tuple[str, ...]],
   158         argvalues: Iterable[Union["ParameterSet", Sequence[object], object]],
   159         func,
   160         config: Config,
   161         function_definition: "FunctionDefinition",
   162     ) -> Tuple[Union[List[str], Tuple[str, ...]], List["ParameterSet"]]:
   163 ... eliding lines 163-194 ...
   195 
   196 
   197 @attr.s(frozen=True)
   198 class Mark:
   199     #: Name of the mark.
   200     name = attr.ib(type=str)
   201     #: Positional arguments of the mark decorator.
   202     args = attr.ib(type=Tuple[Any, ...])
   203     #: Keyword arguments of the mark decorator.
   204     kwargs = attr.ib(type=Mapping[str, Any])
   205 
   206     #: Source Mark for ids with parametrize Marks.
   207     _param_ids_from = attr.ib(type=Optional["Mark"], default=None, repr=False)
   208     #: Resolved/generated ids with parametrize Marks.
   209     _param_ids_generated = attr.ib(
   210         type=Optional[Sequence[str]], default=None, repr=False
   211     )
   212 
   213     def _has_param_ids(self) -> bool:
   214         return "ids" in self.kwargs or len(self.args) >= 4
   215 
   216     def combined_with(self, other: "Mark") -> "Mark":
   217 ... eliding lines 217-241 ...
   242 
   243 
   244 # A generic parameter designating an object to which a Mark may
   245 # be applied -- a test function (callable) or class.
   246 # Note: a lambda is not allowed, but this can't be represented.
   247 _Markable = TypeVar("_Markable", bound=Union[Callable[..., object], type])
   248 
   249 
   250 @attr.s
   251 class MarkDecorator:
   252     """A decorator for applying a mark on test functions and classes.
   253 
   254     MarkDecorators are created with ``pytest.mark``::
   255 
   256         mark1 = pytest.mark.NAME              # Simple MarkDecorator
   257         mark2 = pytest.mark.NAME(name1=value) # Parametrized MarkDecorator
   258 
   259     and can then be applied as decorators to test functions::
   260 
   261         @mark2
   262         def test_function():
   263             pass
   264 
   265     When a MarkDecorator is called it does the following:
   266 
   267     1. If called with a single class as its only positional argument and no
   268        additional keyword arguments, it attaches the mark to the class so it
   269        gets applied automatically to all test cases found in that class.
   270 
   271     2. If called with a single function as its only positional argument and
   272        no additional keyword arguments, it attaches the mark to the function,
   273        containing all the arguments already stored internally in the
   274        MarkDecorator.
   275 
   276     3. When called in any other case, it returns a new MarkDecorator instance
   277        with the original MarkDecorator's content updated with the arguments
   278        passed to this call.
   279 
   280     Note: The rules above prevent MarkDecorators from storing only a single
   281     function or class reference as their positional argument with no
   282     additional keyword or positional arguments. You can work around this by
   283     using `with_args()`.
   284     """
   285 
   286     mark = attr.ib(type=Mark, validator=attr.validators.instance_of(Mark))
   287 
   288     @property
   289     def name(self) -> str:
   290         """Alias for mark.name."""
   291         return self.mark.name
   292 
   293     @property
   294     def args(self) -> Tuple[Any, ...]:
   295         """Alias for mark.args."""
   296         return self.mark.args
   297 
   298     @property
   299     def kwargs(self) -> Mapping[str, Any]:
   300         """Alias for mark.kwargs."""
   301         return self.mark.kwargs
   302 
   303     @property
   304     def markname(self) -> str:
   305         return self.name  # for backward-compat (2.4.1 had this attr)
   306 
   307     def __repr__(self) -> str:
   308         return "<MarkDecorator {!r}>".format(self.mark)
   309 
   310     def with_args(self, *args: object, **kwargs: object) -> "MarkDecorator":
   311 ... eliding lines 311-319 ...
   320 
   321     # Type ignored because the overloads overlap with an incompatible
   322     # return type. Not much we can do about that. Thankfully mypy picks
   323     # the first match so it works out even if we break the rules.
   324     @overload
   325     def __call__(self, arg: _Markable) -> _Markable:  # type: ignore[misc] # noqa: F821
   326         raise NotImplementedError()
   327 
   328     @overload  # noqa: F811
   329     def __call__(  # noqa: F811
   330         self, *args: object, **kwargs: object
   331     ) -> "MarkDecorator":
   332         raise NotImplementedError()
   333 
   334     def __call__(self, *args: object, **kwargs: object):  # noqa: F811
   335 ... eliding lines 335-342 ...
   343 
   344 
   345 def get_unpacked_marks(obj) -> List[Mark]:
   346 ... eliding lines 346-352 ...
   353 
   354 
   355 def normalize_mark_list(mark_list: Iterable[Union[Mark, MarkDecorator]]) -> List[Mark]:
   356 ... eliding lines 356-368 ...
   369 
   370 
   371 def store_mark(obj, mark: Mark) -> None:
   372 ... eliding lines 372-379 ...
   380 
   381 
   382 class MarkGenerator:
   383     """Factory for :class:`MarkDecorator` objects - exposed as
   384     a ``pytest.mark`` singleton instance.
   385 
   386     Example::
   387 
   388          import pytest
   389 
   390          @pytest.mark.slowtest
   391          def test_function():
   392             pass
   393 
   394     applies a 'slowtest' :class:`Mark` on ``test_function``.
   395     """
   396 
   397     _config = None  # type: Optional[Config]
   398     _markers = set()  # type: Set[str]
   399 
   400     def __getattr__(self, name: str) -> MarkDecorator:
   401 ... eliding lines 401-438 ...
   439 
   440 
   441 MARK_GEN = MarkGenerator()
   442 
   443 
   444 class NodeKeywords(collections.abc.MutableMapping):
   445     def __init__(self, node):
   446         self.node = node
   447         self.parent = node.parent
   448         self._markers = {node.name: True}
   449 
   450     def __getitem__(self, key):
   451 ... eliding lines 451-456 ...
   457 
   458     def __setitem__(self, key, value):
   459         self._markers[key] = value
   460 
   461     def __delitem__(self, key):
   462         raise ValueError("cannot delete key in keywords dict")
   463 
   464     def __iter__(self):
   465         seen = self._seen()
   466         return iter(seen)
   467 
   468     def _seen(self):
   469         seen = set(self._markers)
   470         if self.parent is not None:
   471             seen.update(self.parent.keywords)
   472         return seen
   473 
   474     def __len__(self) -> int:
   475         return len(self._seen())
   476 
   477     def __repr__(self) -> str:
   478         return "<NodeKeywords for node {}>".format(self.node)
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 5

### RESPONSE
```
Based on the PR description and the code I've examined, I've identified the issue and the necessary changes. The problem is in the `cached_eval` function in `/testbed/src/_pytest/mark/evaluate.py`. 

The issue is that the caching mechanism only uses the expression string as the key, but the evaluation also depends on the item's globals. This causes incorrect results when the same string expression is used in different modules with different global values.

The necessary change would be to remove the caching mechanism by:

1. Removing the `cached_eval` function in `/testbed/src/_pytest/mark/evaluate.py`
2. Modifying the `_istrue` method in the `MarkEvaluator` class to directly evaluate the expression instead of using `cached_eval`

This aligns with the PR description's suggestion to "remove the caching, which I don't think is necessary really, and inline `cached_eval` into `MarkEvaluator._istrue`".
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
diff --git a/src/_pytest/mark/evaluate.py b/src/_pytest/mark/evaluate.py
--- a/src/_pytest/mark/evaluate.py
+++ b/src/_pytest/mark/evaluate.py
@@ -10,25 +10,14 @@
 from ..outcomes import fail
 from ..outcomes import TEST_OUTCOME
 from .structures import Mark
-from _pytest.config import Config
 from _pytest.nodes import Item
-from _pytest.store import StoreKey
 
 
-evalcache_key = StoreKey[Dict[str, Any]]()
+def compiled_eval(expr: str, d: Dict[str, object]) -> Any:
+    import _pytest._code
 
-
-def cached_eval(config: Config, expr: str, d: Dict[str, object]) -> Any:
-    default = {}  # type: Dict[str, object]
-    evalcache = config._store.setdefault(evalcache_key, default)
-    try:
-        return evalcache[expr]
-    except KeyError:
-        import _pytest._code
-
-        exprcode = _pytest._code.compile(expr, mode="eval")
-        evalcache[expr] = x = eval(exprcode, d)
-        return x
+    exprcode = _pytest._code.compile(expr, mode="eval")
+    return eval(exprcode, d)
 
 
 class MarkEvaluator:
@@ -98,7 +87,7 @@ def _istrue(self) -> bool:
                     self.expr = expr
                     if isinstance(expr, str):
                         d = self._getglobals()
-                        result = cached_eval(self.item.config, expr, d)
+                        result = compiled_eval(expr, d)
                     else:
                         if "reason" not in mark.kwargs:
                             # XXX better be checked at collection time

```

