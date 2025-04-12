# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-7432

## Problem Statement
```
skipping: --runxfail breaks pytest.mark.skip location reporting
pytest versions: 5.4.x, current master

When `@pytest.mark.skip`/`skipif` marks are used to skip a test, for example

```py
import pytest
@pytest.mark.skip
def test_skip_location() -> None:
    assert 0
```

the expected skip location reported should point to the item itself, and this is indeed what happens when running with `pytest -rs`:

```
SKIPPED [1] test_it.py:3: unconditional skip
```

However, adding `pytest -rs --runxfail` breaks this:

```
SKIPPED [1] src/_pytest/skipping.py:238: unconditional skip
```

The `--runxfail` is only about xfail and should not affect this at all.

---

Hint: the bug is in `src/_pytest/skipping.py`, the `pytest_runtest_makereport` hook.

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
According to the PR description, the bug is in `src/_pytest/skipping.py`, specifically in the `pytest_runtest_makereport` hook. Let's examine this file first.
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/skipping.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/skipping.py:
     1	""" support for skip/xfail functions and markers. """
     2	import os
     3	import platform
     4	import sys
     5	import traceback
     6	from typing import Generator
     7	from typing import Optional
     8	from typing import Tuple
     9	
    10	import attr
    11	
    12	import _pytest._code
    13	from _pytest.compat import TYPE_CHECKING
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
    26	if TYPE_CHECKING:
    27	    from typing import Type
    28	
    29	
    30	def pytest_addoption(parser: Parser) -> None:
    31	    group = parser.getgroup("general")
    32	    group.addoption(
    33	        "--runxfail",
    34	        action="store_true",
    35	        dest="runxfail",
    36	        default=False,
    37	        help="report the results of xfail tests as if they were not marked",
    38	    )
    39	
    40	    parser.addini(
    41	        "xfail_strict",
    42	        "default for the strict parameter of xfail "
    43	        "markers when not given explicitly (default: False)",
    44	        default=False,
    45	        type="bool",
    46	    )
    47	
    48	
    49	def pytest_configure(config: Config) -> None:
    50	    if config.option.runxfail:
    51	        # yay a hack
    52	        import pytest
    53	
    54	        old = pytest.xfail
    55	        config._cleanup.append(lambda: setattr(pytest, "xfail", old))
    56	
    57	        def nop(*args, **kwargs):
    58	            pass
    59	
    60	        nop.Exception = xfail.Exception  # type: ignore[attr-defined] # noqa: F821
    61	        setattr(pytest, "xfail", nop)
    62	
    63	    config.addinivalue_line(
    64	        "markers",
    65	        "skip(reason=None): skip the given test function with an optional reason. "
    66	        'Example: skip(reason="no way of currently testing this") skips the '
    67	        "test.",
    68	    )
    69	    config.addinivalue_line(
    70	        "markers",
    71	        "skipif(condition, ..., *, reason=...): "
    72	        "skip the given test function if any of the conditions evaluate to True. "
    73	        "Example: skipif(sys.platform == 'win32') skips the test if we are on the win32 platform. "
    74	        "See https://docs.pytest.org/en/stable/reference.html#pytest-mark-skipif",
    75	    )
    76	    config.addinivalue_line(
    77	        "markers",
    78	        "xfail(condition, ..., *, reason=..., run=True, raises=None, strict=xfail_strict): "
    79	        "mark the test function as an expected failure if any of the conditions "
    80	        "evaluate to True. Optionally specify a reason for better reporting "
    81	        "and run=False if you don't even want to execute the test function. "
    82	        "If only specific exception(s) are expected, you can list them in "
    83	        "raises, and if the test fails in other ways, it will be reported as "
    84	        "a true failure. See https://docs.pytest.org/en/stable/reference.html#pytest-mark-xfail",
    85	    )
    86	
    87	
    88	def evaluate_condition(item: Item, mark: Mark, condition: object) -> Tuple[bool, str]:
    89	    """Evaluate a single skipif/xfail condition.
    90	
    91	    If an old-style string condition is given, it is eval()'d, otherwise the
    92	    condition is bool()'d. If this fails, an appropriately formatted pytest.fail
    93	    is raised.
    94	
    95	    Returns (result, reason). The reason is only relevant if the result is True.
    96	    """
    97	    # String condition.
    98	    if isinstance(condition, str):
    99	        globals_ = {
   100	            "os": os,
   101	            "sys": sys,
   102	            "platform": platform,
   103	            "config": item.config,
   104	        }
   105	        if hasattr(item, "obj"):
   106	            globals_.update(item.obj.__globals__)  # type: ignore[attr-defined]
   107	        try:
   108	            condition_code = _pytest._code.compile(condition, mode="eval")
   109	            result = eval(condition_code, globals_)
   110	        except SyntaxError as exc:
   111	            msglines = [
   112	                "Error evaluating %r condition" % mark.name,
   113	                "    " + condition,
   114	                "    " + " " * (exc.offset or 0) + "^",
   115	                "SyntaxError: invalid syntax",
   116	            ]
   117	            fail("\n".join(msglines), pytrace=False)
   118	        except Exception as exc:
   119	            msglines = [
   120	                "Error evaluating %r condition" % mark.name,
   121	                "    " + condition,
   122	                *traceback.format_exception_only(type(exc), exc),
   123	            ]
   124	            fail("\n".join(msglines), pytrace=False)
   125	
   126	    # Boolean condition.
   127	    else:
   128	        try:
   129	            result = bool(condition)
   130	        except Exception as exc:
   131	            msglines = [
   132	                "Error evaluating %r condition as a boolean" % mark.name,
   133	                *traceback.format_exception_only(type(exc), exc),
   134	            ]
   135	            fail("\n".join(msglines), pytrace=False)
   136	
   137	    reason = mark.kwargs.get("reason", None)
   138	    if reason is None:
   139	        if isinstance(condition, str):
   140	            reason = "condition: " + condition
   141	        else:
   142	            # XXX better be checked at collection time
   143	            msg = (
   144	                "Error evaluating %r: " % mark.name
   145	                + "you need to specify reason=STRING when using booleans as conditions."
   146	            )
   147	            fail(msg, pytrace=False)
   148	
   149	    return result, reason
   150	
   151	
   152	@attr.s(slots=True, frozen=True)
   153	class Skip:
   154	    """The result of evaluate_skip_marks()."""
   155	
   156	    reason = attr.ib(type=str)
   157	
   158	
   159	def evaluate_skip_marks(item: Item) -> Optional[Skip]:
   160	    """Evaluate skip and skipif marks on item, returning Skip if triggered."""
   161	    for mark in item.iter_markers(name="skipif"):
   162	        if "condition" not in mark.kwargs:
   163	            conditions = mark.args
   164	        else:
   165	            conditions = (mark.kwargs["condition"],)
   166	
   167	        # Unconditional.
   168	        if not conditions:
   169	            reason = mark.kwargs.get("reason", "")
   170	            return Skip(reason)
   171	
   172	        # If any of the conditions are true.
   173	        for condition in conditions:
   174	            result, reason = evaluate_condition(item, mark, condition)
   175	            if result:
   176	                return Skip(reason)
   177	
   178	    for mark in item.iter_markers(name="skip"):
   179	        if "reason" in mark.kwargs:
   180	            reason = mark.kwargs["reason"]
   181	        elif mark.args:
   182	            reason = mark.args[0]
   183	        else:
   184	            reason = "unconditional skip"
   185	        return Skip(reason)
   186	
   187	    return None
   188	
   189	
   190	@attr.s(slots=True, frozen=True)
   191	class Xfail:
   192	    """The result of evaluate_xfail_marks()."""
   193	
   194	    reason = attr.ib(type=str)
   195	    run = attr.ib(type=bool)
   196	    strict = attr.ib(type=bool)
   197	    raises = attr.ib(type=Optional[Tuple["Type[BaseException]", ...]])
   198	
   199	
   200	def evaluate_xfail_marks(item: Item) -> Optional[Xfail]:
   201	    """Evaluate xfail marks on item, returning Xfail if triggered."""
   202	    for mark in item.iter_markers(name="xfail"):
   203	        run = mark.kwargs.get("run", True)
   204	        strict = mark.kwargs.get("strict", item.config.getini("xfail_strict"))
   205	        raises = mark.kwargs.get("raises", None)
   206	        if "condition" not in mark.kwargs:
   207	            conditions = mark.args
   208	        else:
   209	            conditions = (mark.kwargs["condition"],)
   210	
   211	        # Unconditional.
   212	        if not conditions:
   213	            reason = mark.kwargs.get("reason", "")
   214	            return Xfail(reason, run, strict, raises)
   215	
   216	        # If any of the conditions are true.
   217	        for condition in conditions:
   218	            result, reason = evaluate_condition(item, mark, condition)
   219	            if result:
   220	                return Xfail(reason, run, strict, raises)
   221	
   222	    return None
   223	
   224	
   225	# Whether skipped due to skip or skipif marks.
   226	skipped_by_mark_key = StoreKey[bool]()
   227	# Saves the xfail mark evaluation. Can be refreshed during call if None.
   228	xfailed_key = StoreKey[Optional[Xfail]]()
   229	unexpectedsuccess_key = StoreKey[str]()
   230	
   231	
   232	@hookimpl(tryfirst=True)
   233	def pytest_runtest_setup(item: Item) -> None:
   234	    item._store[skipped_by_mark_key] = False
   235	
   236	    skipped = evaluate_skip_marks(item)
   237	    if skipped:
   238	        item._store[skipped_by_mark_key] = True
   239	        skip(skipped.reason)
   240	
   241	    if not item.config.option.runxfail:
   242	        item._store[xfailed_key] = xfailed = evaluate_xfail_marks(item)
   243	        if xfailed and not xfailed.run:
   244	            xfail("[NOTRUN] " + xfailed.reason)
   245	
   246	
   247	@hookimpl(hookwrapper=True)
   248	def pytest_runtest_call(item: Item) -> Generator[None, None, None]:
   249	    xfailed = item._store.get(xfailed_key, None)
   250	    if xfailed is None:
   251	        item._store[xfailed_key] = xfailed = evaluate_xfail_marks(item)
   252	
   253	    if not item.config.option.runxfail:
   254	        if xfailed and not xfailed.run:
   255	            xfail("[NOTRUN] " + xfailed.reason)
   256	
   257	    yield
   258	
   259	
   260	@hookimpl(hookwrapper=True)
   261	def pytest_runtest_makereport(item: Item, call: CallInfo[None]):
   262	    outcome = yield
   263	    rep = outcome.get_result()
   264	    xfailed = item._store.get(xfailed_key, None)
   265	    # unittest special case, see setting of unexpectedsuccess_key
   266	    if unexpectedsuccess_key in item._store and rep.when == "call":
   267	        reason = item._store[unexpectedsuccess_key]
   268	        if reason:
   269	            rep.longrepr = "Unexpected success: {}".format(reason)
   270	        else:
   271	            rep.longrepr = "Unexpected success"
   272	        rep.outcome = "failed"
   273	    elif item.config.option.runxfail:
   274	        pass  # don't interfere
   275	    elif call.excinfo and isinstance(call.excinfo.value, xfail.Exception):
   276	        assert call.excinfo.value.msg is not None
   277	        rep.wasxfail = "reason: " + call.excinfo.value.msg
   278	        rep.outcome = "skipped"
   279	    elif not rep.skipped and xfailed:
   280	        if call.excinfo:
   281	            raises = xfailed.raises
   282	            if raises is not None and not isinstance(call.excinfo.value, raises):
   283	                rep.outcome = "failed"
   284	            else:
   285	                rep.outcome = "skipped"
   286	                rep.wasxfail = xfailed.reason
   287	        elif call.when == "call":
   288	            if xfailed.strict:
   289	                rep.outcome = "failed"
   290	                rep.longrepr = "[XPASS(strict)] " + xfailed.reason
   291	            else:
   292	                rep.outcome = "passed"
   293	                rep.wasxfail = xfailed.reason
   294	    elif (
   295	        item._store.get(skipped_by_mark_key, True)
   296	        and rep.skipped
   297	        and type(rep.longrepr) is tuple
   298	    ):
   299	        # skipped by mark.skipif; change the location of the failure
   300	        # to point to the item definition, otherwise it will display
   301	        # the location of where the skip exception was raised within pytest
   302	        _, _, reason = rep.longrepr
   303	        filename, line = item.reportinfo()[:2]
   304	        assert line is not None
   305	        rep.longrepr = str(filename), line + 1, reason
   306	
   307	
   308	def pytest_report_teststatus(report: BaseReport) -> Optional[Tuple[str, str, str]]:
   309	    if hasattr(report, "wasxfail"):
   310	        if report.skipped:
   311	            return "xfailed", "x", "XFAIL"
   312	        elif report.passed:
   313	            return "xpassed", "X", "XPASS"
   314	    return None
   315
```

---

## STEP 3

### RESPONSE
```
Now let's look at the test files related to skipping to understand the issue better:
```

### ACTION
```
str_replace_editor view /testbed/testing/test_skipping.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import sys
     2 
     3 import pytest
     4 from _pytest.runner import runtestprotocol
     5 from _pytest.skipping import evaluate_skip_marks
     6 from _pytest.skipping import evaluate_xfail_marks
     7 from _pytest.skipping import pytest_runtest_setup
     8 
     9 
    10 class TestEvaluation:
    11     def test_no_marker(self, testdir):
    12         item = testdir.getitem("def test_func(): pass")
    13         skipped = evaluate_skip_marks(item)
    14         assert not skipped
    15 
    16     def test_marked_xfail_no_args(self, testdir):
    17 ... eliding lines 17-28 ...
    29 
    30     def test_marked_skipif_no_args(self, testdir):
    31 ... eliding lines 31-41 ...
    42 
    43     def test_marked_one_arg(self, testdir):
    44 ... eliding lines 44-54 ...
    55 
    56     def test_marked_one_arg_with_reason(self, testdir):
    57 ... eliding lines 57-67 ...
    68 
    69     def test_marked_one_arg_twice(self, testdir):
    70 ... eliding lines 70-87 ...
    88 
    89     def test_marked_one_arg_twice2(self, testdir):
    90 ... eliding lines 90-101 ...
   102 
   103     def test_marked_skipif_with_boolean_without_reason(self, testdir) -> None:
   104 ... eliding lines 104-118 ...
   119 
   120     def test_marked_skipif_with_invalid_boolean(self, testdir) -> None:
   121 ... eliding lines 121-138 ...
   139 
   140     def test_skipif_class(self, testdir):
   141 ... eliding lines 141-153 ...
   154 
   155 
   156 class TestXFail:
   157     @pytest.mark.parametrize("strict", [True, False])
   158     def test_xfail_simple(self, testdir, strict):
   159 ... eliding lines 159-172 ...
   173 
   174     def test_xfail_xpassed(self, testdir):
   175 ... eliding lines 175-187 ...
   188 
   189     def test_xfail_using_platform(self, testdir):
   190 ... eliding lines 190-204 ...
   205 
   206     def test_xfail_xpassed_strict(self, testdir):
   207 ... eliding lines 207-220 ...
   221 
   222     def test_xfail_run_anyway(self, testdir):
   223 ... eliding lines 223-236 ...
   237 
   238     def test_xfail_evalfalse_but_fails(self, testdir):
   239 ... eliding lines 239-251 ...
   252 
   253     def test_xfail_not_report_default(self, testdir):
   254 ... eliding lines 254-265 ...
   266 
   267     def test_xfail_not_run_xfail_reporting(self, testdir):
   268 ... eliding lines 268-291 ...
   292 
   293     def test_xfail_not_run_no_setup_run(self, testdir):
   294 ... eliding lines 294-307 ...
   308 
   309     def test_xfail_xpass(self, testdir):
   310 ... eliding lines 310-320 ...
   321 
   322     def test_xfail_imperative(self, testdir):
   323 ... eliding lines 323-335 ...
   336 
   337     def test_xfail_imperative_in_setup_function(self, testdir):
   338 ... eliding lines 338-358 ...
   359 
   360     def xtest_dynamic_xfail_set_during_setup(self, testdir):
   361 ... eliding lines 361-373 ...
   374 
   375     def test_dynamic_xfail_no_run(self, testdir):
   376 ... eliding lines 376-387 ...
   388 
   389     def test_dynamic_xfail_set_during_funcarg_setup(self, testdir):
   390 ... eliding lines 390-401 ...
   402 
   403     @pytest.mark.parametrize(
   404         "expected, actual, matchline",
   405         [
   406             ("TypeError", "TypeError", "*1 xfailed*"),
   407             ("(AttributeError, TypeError)", "TypeError", "*1 xfailed*"),
   408             ("TypeError", "IndexError", "*1 failed*"),
   409             ("(AttributeError, TypeError)", "IndexError", "*1 failed*"),
   410         ],
   411     )
   412     def test_xfail_raises(self, expected, actual, matchline, testdir):
   413 ... eliding lines 413-423 ...
   424 
   425     def test_strict_sanity(self, testdir):
   426 ... eliding lines 426-439 ...
   440 
   441     @pytest.mark.parametrize("strict", [True, False])
   442     def test_strict_xfail(self, testdir, strict):
   443 ... eliding lines 443-466 ...
   467 
   468     @pytest.mark.parametrize("strict", [True, False])
   469     def test_strict_xfail_condition(self, testdir, strict):
   470 ... eliding lines 470-482 ...
   483 
   484     @pytest.mark.parametrize("strict", [True, False])
   485     def test_xfail_condition_keyword(self, testdir, strict):
   486 ... eliding lines 486-498 ...
   499 
   500     @pytest.mark.parametrize("strict_val", ["true", "false"])
   501     def test_strict_xfail_default_from_file(self, testdir, strict_val):
   502 ... eliding lines 502-520 ...
   521 
   522 
   523 class TestXFailwithSetupTeardown:
   524     def test_failing_setup_issue9(self, testdir):
   525 ... eliding lines 525-537 ...
   538 
   539     def test_failing_teardown_issue9(self, testdir):
   540 ... eliding lines 540-552 ...
   553 
   554 
   555 class TestSkip:
   556     def test_skip_class(self, testdir):
   557 ... eliding lines 557-572 ...
   573 
   574     def test_skips_on_false_string(self, testdir):
   575 ... eliding lines 575-584 ...
   585 
   586     def test_arg_as_reason(self, testdir):
   587 ... eliding lines 587-596 ...
   597 
   598     def test_skip_no_reason(self, testdir):
   599 ... eliding lines 599-608 ...
   609 
   610     def test_skip_with_reason(self, testdir):
   611 ... eliding lines 611-620 ...
   621 
   622     def test_only_skips_marked_test(self, testdir):
   623 ... eliding lines 623-637 ...
   638 
   639     def test_strict_and_skip(self, testdir):
   640 ... eliding lines 640-649 ...
   650 
   651 
   652 class TestSkipif:
   653     def test_skipif_conditional(self, testdir):
   654 ... eliding lines 654-663 ...
   664 
   665     @pytest.mark.parametrize(
   666         "params", ["\"hasattr(sys, 'platform')\"", 'True, reason="invalid platform"']
   667     )
   668     def test_skipif_reporting(self, testdir, params):
   669 ... eliding lines 669-680 ...
   681 
   682     def test_skipif_using_platform(self, testdir):
   683 ... eliding lines 683-691 ...
   692 
   693     @pytest.mark.parametrize(
   694         "marker, msg1, msg2",
   695         [("skipif", "SKIP", "skipped"), ("xfail", "XPASS", "xpassed")],
   696     )
   697     def test_skipif_reporting_multiple(self, testdir, marker, msg1, msg2):
   698 ... eliding lines 698-716 ...
   717 
   718 
   719 def test_skip_not_report_default(testdir):
   720 ... eliding lines 720-733 ...
   734 
   735 
   736 def test_skipif_class(testdir):
   737 ... eliding lines 737-750 ...
   751 
   752 
   753 def test_skipped_reasons_functional(testdir):
   754 ... eliding lines 754-787 ...
   788 
   789 
   790 def test_skipped_folding(testdir):
   791 ... eliding lines 791-806 ...
   807 
   808 
   809 def test_reportchars(testdir):
   810 ... eliding lines 810-828 ...
   829 
   830 
   831 def test_reportchars_error(testdir):
   832 ... eliding lines 832-843 ...
   844 
   845 
   846 def test_reportchars_all(testdir):
   847 ... eliding lines 847-876 ...
   877 
   878 
   879 def test_reportchars_all_error(testdir):
   880 ... eliding lines 880-891 ...
   892 
   893 
   894 def test_errors_in_xfail_skip_expressions(testdir) -> None:
   895 ... eliding lines 895-928 ...
   929 
   930 
   931 def test_xfail_skipif_with_globals(testdir):
   932 ... eliding lines 932-945 ...
   946 
   947 
   948 def test_default_markers(testdir):
   949 ... eliding lines 949-955 ...
   956 
   957 
   958 def test_xfail_test_setup_exception(testdir):
   959 ... eliding lines 959-976 ...
   977 
   978 
   979 def test_imperativeskip_on_xfail_test(testdir):
   980 ... eliding lines 980-1006 ...
  1007 
  1008 
  1009 class TestBooleanCondition:
  1010     def test_skipif(self, testdir):
  1011 ... eliding lines 1011-1027 ...
  1028 
  1029     def test_skipif_noreason(self, testdir):
  1030 ... eliding lines 1030-1043 ...
  1044 
  1045     def test_xfail(self, testdir):
  1046 ... eliding lines 1046-1061 ...
  1062 
  1063 
  1064 def test_xfail_item(testdir):
  1065     # Ensure pytest.xfail works with non-Python Item
  1066 ... eliding lines 1066-1083 ...
  1084 
  1085 
  1086 def test_module_level_skip_error(testdir):
  1087 ... eliding lines 1087-1102 ...
  1103 
  1104 
  1105 def test_module_level_skip_with_allow_module_level(testdir):
  1106 ... eliding lines 1106-1119 ...
  1120 
  1121 
  1122 def test_invalid_skip_keyword_parameter(testdir):
  1123 ... eliding lines 1123-1136 ...
  1137 
  1138 
  1139 def test_mark_xfail_item(testdir):
  1140     # Ensure pytest.mark.xfail works with non-Python Item
  1141 ... eliding lines 1141-1163 ...
  1164 
  1165 
  1166 def test_summary_list_after_errors(testdir):
  1167 ... eliding lines 1167-1182 ...
  1183 
  1184 
  1185 def test_importorskip():
  1186     with pytest.raises(
  1187         pytest.skip.Exception,
  1188         match="^could not import 'doesnotexist': No module named .*",
  1189     ):
  1190         pytest.importorskip("doesnotexist")
  1191 
  1192 
  1193 def test_relpath_rootdir(testdir):
  1194 ... eliding lines 1194-1207 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's also look at the runner.py file since it's related to the test execution:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/runner.py --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/runner.py:
     1	""" basic collect and runtest protocol implementations """
     2	import bdb
     3	import os
     4	import sys
     5	from typing import Any
     6	from typing import Callable
     7	from typing import cast
     8	from typing import Dict
     9	from typing import Generic
    10	from typing import List
    11	from typing import Optional
    12	from typing import Tuple
    13	from typing import TypeVar
    14	from typing import Union
    15	
    16	import attr
    17	
    18	from .reports import BaseReport
    19	from .reports import CollectErrorRepr
    20	from .reports import CollectReport
    21	from .reports import TestReport
    22	from _pytest import timing
    23	from _pytest._code.code import ExceptionChainRepr
    24	from _pytest._code.code import ExceptionInfo
    25	from _pytest.compat import TYPE_CHECKING
    26	from _pytest.config.argparsing import Parser
    27	from _pytest.nodes import Collector
    28	from _pytest.nodes import Item
    29	from _pytest.nodes import Node
    30	from _pytest.outcomes import Exit
    31	from _pytest.outcomes import Skipped
    32	from _pytest.outcomes import TEST_OUTCOME
    33	
    34	if TYPE_CHECKING:
    35	    from typing import Type
    36	    from typing_extensions import Literal
    37	
    38	    from _pytest.main import Session
    39	    from _pytest.terminal import TerminalReporter
    40	
    41	#
    42	# pytest plugin hooks
    43	
    44	
    45	def pytest_addoption(parser: Parser) -> None:
    46	    group = parser.getgroup("terminal reporting", "reporting", after="general")
    47	    group.addoption(
    48	        "--durations",
    49	        action="store",
    50	        type=int,
```

---

## STEP 5

### RESPONSE
```
Now, let's look at the specific part of the skipping.py file that handles the pytest_runtest_makereport hook, which is mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/skipping.py --view_range 260 306
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/skipping.py:
   260	@hookimpl(hookwrapper=True)
   261	def pytest_runtest_makereport(item: Item, call: CallInfo[None]):
   262	    outcome = yield
   263	    rep = outcome.get_result()
   264	    xfailed = item._store.get(xfailed_key, None)
   265	    # unittest special case, see setting of unexpectedsuccess_key
   266	    if unexpectedsuccess_key in item._store and rep.when == "call":
   267	        reason = item._store[unexpectedsuccess_key]
   268	        if reason:
   269	            rep.longrepr = "Unexpected success: {}".format(reason)
   270	        else:
   271	            rep.longrepr = "Unexpected success"
   272	        rep.outcome = "failed"
   273	    elif item.config.option.runxfail:
   274	        pass  # don't interfere
   275	    elif call.excinfo and isinstance(call.excinfo.value, xfail.Exception):
   276	        assert call.excinfo.value.msg is not None
   277	        rep.wasxfail = "reason: " + call.excinfo.value.msg
   278	        rep.outcome = "skipped"
   279	    elif not rep.skipped and xfailed:
   280	        if call.excinfo:
   281	            raises = xfailed.raises
   282	            if raises is not None and not isinstance(call.excinfo.value, raises):
   283	                rep.outcome = "failed"
   284	            else:
   285	                rep.outcome = "skipped"
   286	                rep.wasxfail = xfailed.reason
   287	        elif call.when == "call":
   288	            if xfailed.strict:
   289	                rep.outcome = "failed"
   290	                rep.longrepr = "[XPASS(strict)] " + xfailed.reason
   291	            else:
   292	                rep.outcome = "passed"
   293	                rep.wasxfail = xfailed.reason
   294	    elif (
   295	        item._store.get(skipped_by_mark_key, True)
   296	        and rep.skipped
   297	        and type(rep.longrepr) is tuple
   298	    ):
   299	        # skipped by mark.skipif; change the location of the failure
   300	        # to point to the item definition, otherwise it will display
   301	        # the location of where the skip exception was raised within pytest
   302	        _, _, reason = rep.longrepr
   303	        filename, line = item.reportinfo()[:2]
   304	        assert line is not None
   305	        rep.longrepr = str(filename), line + 1, reason
   306
```

---

## STEP 6

### RESPONSE
```
Let's also look at the pytest_runtest_setup function in the same file:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/skipping.py --view_range 232 245
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/skipping.py:
   232	@hookimpl(tryfirst=True)
   233	def pytest_runtest_setup(item: Item) -> None:
   234	    item._store[skipped_by_mark_key] = False
   235	
   236	    skipped = evaluate_skip_marks(item)
   237	    if skipped:
   238	        item._store[skipped_by_mark_key] = True
   239	        skip(skipped.reason)
   240	
   241	    if not item.config.option.runxfail:
   242	        item._store[xfailed_key] = xfailed = evaluate_xfail_marks(item)
   243	        if xfailed and not xfailed.run:
   244	            xfail("[NOTRUN] " + xfailed.reason)
   245
```

---

## STEP 7

### RESPONSE
```
Based on my analysis of the code and the PR description, I've identified the issue. The problem is in the `pytest_runtest_makereport` hook in `src/_pytest/skipping.py`. 

The issue is that when `--runxfail` is used, the code in lines 273-274 simply passes without doing any further processing for skipped tests. This means that for tests marked with `@pytest.mark.skip`, the location reporting is not properly handled when `--runxfail` is used.

The fix would need to modify the condition in the `pytest_runtest_makereport` hook to ensure that the skip location reporting (lines 294-305) is still processed even when `--runxfail` is enabled.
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

## STEP 8

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/src/_pytest/skipping.py b/src/_pytest/skipping.py
--- a/src/_pytest/skipping.py
+++ b/src/_pytest/skipping.py
@@ -291,7 +291,8 @@ def pytest_runtest_makereport(item: Item, call: CallInfo[None]):
             else:
                 rep.outcome = "passed"
                 rep.wasxfail = xfailed.reason
-    elif (
+
+    if (
         item._store.get(skipped_by_mark_key, True)
         and rep.skipped
         and type(rep.longrepr) is tuple

```

