# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-7168

## Problem Statement
```
INTERNALERROR when exception in __repr__
Minimal code to reproduce the issue: 
```python
class SomeClass:
    def __getattribute__(self, attr):
        raise
    def __repr__(self):
        raise
def test():
    SomeClass().attr
```
Session traceback:
```
============================= test session starts ==============================
platform darwin -- Python 3.8.1, pytest-5.4.1, py-1.8.1, pluggy-0.13.1 -- /usr/local/opt/python@3.8/bin/python3.8
cachedir: .pytest_cache
rootdir: ******
plugins: asyncio-0.10.0, mock-3.0.0, cov-2.8.1
collecting ... collected 1 item

test_pytest.py::test 
INTERNALERROR> Traceback (most recent call last):
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/main.py", line 191, in wrap_session
INTERNALERROR>     session.exitstatus = doit(config, session) or 0
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/main.py", line 247, in _main
INTERNALERROR>     config.hook.pytest_runtestloop(session=session)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/hooks.py", line 286, in __call__
INTERNALERROR>     return self._hookexec(self, self.get_hookimpls(), kwargs)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/manager.py", line 93, in _hookexec
INTERNALERROR>     return self._inner_hookexec(hook, methods, kwargs)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/manager.py", line 84, in <lambda>
INTERNALERROR>     self._inner_hookexec = lambda hook, methods, kwargs: hook.multicall(
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 208, in _multicall
INTERNALERROR>     return outcome.get_result()
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 80, in get_result
INTERNALERROR>     raise ex[1].with_traceback(ex[2])
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 187, in _multicall
INTERNALERROR>     res = hook_impl.function(*args)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/main.py", line 272, in pytest_runtestloop
INTERNALERROR>     item.config.hook.pytest_runtest_protocol(item=item, nextitem=nextitem)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/hooks.py", line 286, in __call__
INTERNALERROR>     return self._hookexec(self, self.get_hookimpls(), kwargs)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/manager.py", line 93, in _hookexec
INTERNALERROR>     return self._inner_hookexec(hook, methods, kwargs)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/manager.py", line 84, in <lambda>
INTERNALERROR>     self._inner_hookexec = lambda hook, methods, kwargs: hook.multicall(
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 208, in _multicall
INTERNALERROR>     return outcome.get_result()
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 80, in get_result
INTERNALERROR>     raise ex[1].with_traceback(ex[2])
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 187, in _multicall
INTERNALERROR>     res = hook_impl.function(*args)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/runner.py", line 85, in pytest_runtest_protocol
INTERNALERROR>     runtestprotocol(item, nextitem=nextitem)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/runner.py", line 100, in runtestprotocol
INTERNALERROR>     reports.append(call_and_report(item, "call", log))
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/runner.py", line 188, in call_and_report
INTERNALERROR>     report = hook.pytest_runtest_makereport(item=item, call=call)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/hooks.py", line 286, in __call__
INTERNALERROR>     return self._hookexec(self, self.get_hookimpls(), kwargs)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/manager.py", line 93, in _hookexec
INTERNALERROR>     return self._inner_hookexec(hook, methods, kwargs)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/manager.py", line 84, in <lambda>
INTERNALERROR>     self._inner_hookexec = lambda hook, methods, kwargs: hook.multicall(
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 203, in _multicall
INTERNALERROR>     gen.send(outcome)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/skipping.py", line 129, in pytest_runtest_makereport
INTERNALERROR>     rep = outcome.get_result()
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 80, in get_result
INTERNALERROR>     raise ex[1].with_traceback(ex[2])
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/pluggy/callers.py", line 187, in _multicall
INTERNALERROR>     res = hook_impl.function(*args)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/runner.py", line 260, in pytest_runtest_makereport
INTERNALERROR>     return TestReport.from_item_and_call(item, call)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/reports.py", line 294, in from_item_and_call
INTERNALERROR>     longrepr = item.repr_failure(excinfo)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/python.py", line 1513, in repr_failure
INTERNALERROR>     return self._repr_failure_py(excinfo, style=style)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/nodes.py", line 355, in _repr_failure_py
INTERNALERROR>     return excinfo.getrepr(
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_code/code.py", line 634, in getrepr
INTERNALERROR>     return fmt.repr_excinfo(self)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_code/code.py", line 879, in repr_excinfo
INTERNALERROR>     reprtraceback = self.repr_traceback(excinfo_)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_code/code.py", line 823, in repr_traceback
INTERNALERROR>     reprentry = self.repr_traceback_entry(entry, einfo)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_code/code.py", line 784, in repr_traceback_entry
INTERNALERROR>     reprargs = self.repr_args(entry) if not short else None
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_code/code.py", line 693, in repr_args
INTERNALERROR>     args.append((argname, saferepr(argvalue)))
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 82, in saferepr
INTERNALERROR>     return SafeRepr(maxsize).repr(obj)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 51, in repr
INTERNALERROR>     s = _format_repr_exception(exc, x)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 23, in _format_repr_exception
INTERNALERROR>     exc_info, obj.__class__.__name__, id(obj)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 47, in repr
INTERNALERROR>     s = super().repr(x)
INTERNALERROR>   File "/usr/local/Cellar/python@3.8/3.8.1/Frameworks/Python.framework/Versions/3.8/lib/python3.8/reprlib.py", line 52, in repr
INTERNALERROR>     return self.repr1(x, self.maxlevel)
INTERNALERROR>   File "/usr/local/Cellar/python@3.8/3.8.1/Frameworks/Python.framework/Versions/3.8/lib/python3.8/reprlib.py", line 62, in repr1
INTERNALERROR>     return self.repr_instance(x, level)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 60, in repr_instance
INTERNALERROR>     s = _format_repr_exception(exc, x)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 23, in _format_repr_exception
INTERNALERROR>     exc_info, obj.__class__.__name__, id(obj)
INTERNALERROR>   File "/usr/local/lib/python3.8/site-packages/_pytest/_io/saferepr.py", line 56, in repr_instance
INTERNALERROR>     s = repr(x)
INTERNALERROR>   File "/Users/stiflou/Documents/projets/apischema/tests/test_pytest.py", line 6, in __repr__
INTERNALERROR>     raise
INTERNALERROR> RuntimeError: No active exception to reraise

============================ no tests ran in 0.09s ============================
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to fix the INTERNALERROR issue described in the PR. Let's start by exploring the repository structure to understand the codebase better.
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
/testbed/doc/en/_themes/flask_theme_support.py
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
/testbed/setup.py
/testbed/src/_pytest/__init__.py
/testbed/src/_pytest/_argcomplete.py
/testbed/src/_pytest/_code/__init__.py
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
/testbed/src/_pytest/store.py
/testbed/src/_pytest/terminal.py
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
/testbed/testing/code/test_terminal_writer.py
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
/testbed/testing/test_helpconfig.py
/testbed/testing/test_junitxml.py
/testbed/testing/test_main.py
/testbed/testing/test_mark.py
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
Based on the PR description, the issue occurs when an exception is raised in a `__repr__` method, causing an INTERNALERROR in pytest. Let's look at the traceback to identify the problematic file:

The error occurs in the saferepr module, which is responsible for safely representing objects in error reports. Looking at the traceback, the issue is in:
`/testbed/src/_pytest/_io/saferepr.py`

Let's examine this file:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/_io/saferepr.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/_io/saferepr.py:
     1	import pprint
     2	import reprlib
     3	from typing import Any
     4	
     5	
     6	def _try_repr_or_str(obj):
     7	    try:
     8	        return repr(obj)
     9	    except (KeyboardInterrupt, SystemExit):
    10	        raise
    11	    except BaseException:
    12	        return '{}("{}")'.format(type(obj).__name__, obj)
    13	
    14	
    15	def _format_repr_exception(exc: BaseException, obj: Any) -> str:
    16	    try:
    17	        exc_info = _try_repr_or_str(exc)
    18	    except (KeyboardInterrupt, SystemExit):
    19	        raise
    20	    except BaseException as exc:
    21	        exc_info = "unpresentable exception ({})".format(_try_repr_or_str(exc))
    22	    return "<[{} raised in repr()] {} object at 0x{:x}>".format(
    23	        exc_info, obj.__class__.__name__, id(obj)
    24	    )
    25	
    26	
    27	def _ellipsize(s: str, maxsize: int) -> str:
    28	    if len(s) > maxsize:
    29	        i = max(0, (maxsize - 3) // 2)
    30	        j = max(0, maxsize - 3 - i)
    31	        return s[:i] + "..." + s[len(s) - j :]
    32	    return s
    33	
    34	
    35	class SafeRepr(reprlib.Repr):
    36	    """subclass of repr.Repr that limits the resulting size of repr()
    37	    and includes information on exceptions raised during the call.
    38	    """
    39	
    40	    def __init__(self, maxsize: int) -> None:
    41	        super().__init__()
    42	        self.maxstring = maxsize
    43	        self.maxsize = maxsize
    44	
    45	    def repr(self, x: Any) -> str:
    46	        try:
    47	            s = super().repr(x)
    48	        except (KeyboardInterrupt, SystemExit):
    49	            raise
    50	        except BaseException as exc:
    51	            s = _format_repr_exception(exc, x)
    52	        return _ellipsize(s, self.maxsize)
    53	
    54	    def repr_instance(self, x: Any, level: int) -> str:
    55	        try:
    56	            s = repr(x)
    57	        except (KeyboardInterrupt, SystemExit):
    58	            raise
    59	        except BaseException as exc:
    60	            s = _format_repr_exception(exc, x)
    61	        return _ellipsize(s, self.maxsize)
    62	
    63	
    64	def safeformat(obj: Any) -> str:
    65	    """return a pretty printed string for the given object.
    66	    Failing __repr__ functions of user instances will be represented
    67	    with a short exception info.
    68	    """
    69	    try:
    70	        return pprint.pformat(obj)
    71	    except Exception as exc:
    72	        return _format_repr_exception(exc, obj)
    73	
    74	
    75	def saferepr(obj: Any, maxsize: int = 240) -> str:
    76	    """return a size-limited safe repr-string for the given object.
    77	    Failing __repr__ functions of user instances will be represented
    78	    with a short exception info and 'saferepr' generally takes
    79	    care to never raise exceptions itself.  This function is a wrapper
    80	    around the Repr/reprlib functionality of the standard 2.6 lib.
    81	    """
    82	    return SafeRepr(maxsize).repr(obj)
    83	
    84	
    85	class AlwaysDispatchingPrettyPrinter(pprint.PrettyPrinter):
    86	    """PrettyPrinter that always dispatches (regardless of width)."""
    87	
    88	    def _format(self, object, stream, indent, allowance, context, level):
    89	        p = self._dispatch.get(type(object).__repr__, None)
    90	
    91	        objid = id(object)
    92	        if objid in context or p is None:
    93	            return super()._format(object, stream, indent, allowance, context, level)
    94	
    95	        context[objid] = 1
    96	        p(self, object, stream, indent, allowance, context, level + 1)
    97	        del context[objid]
    98	
    99	
   100	def _pformat_dispatch(object, indent=1, width=80, depth=None, *, compact=False):
   101	    return AlwaysDispatchingPrettyPrinter(
   102	        indent=indent, width=width, depth=depth, compact=compact
   103	    ).pformat(object)
   104
```

---

## STEP 3

### RESPONSE
```
Looking at the error traceback from the PR description, the issue occurs when an exception is raised in `__repr__` method. The error happens in the `_format_repr_exception` function, specifically at line 23 where it tries to access `obj.__class__.__name__`.

The problem is that when a class has a `__getattribute__` method that raises an exception (as in the test case), accessing `obj.__class__` will also raise an exception, causing the error handling code itself to fail.

Let's also check the test file mentioned in the PR description to understand the issue better:
```

### ACTION
```
cd /testbed && find . -name "test_saferepr.py"
```

### OBSERVATION
```
./testing/io/test_saferepr.py
```

---

## STEP 4

### RESPONSE
```
Let's look at the test file:
```

### ACTION
```
str_replace_editor view /testbed/testing/io/test_saferepr.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/testing/io/test_saferepr.py:
     1	import pytest
     2	from _pytest._io.saferepr import _pformat_dispatch
     3	from _pytest._io.saferepr import saferepr
     4	
     5	
     6	def test_simple_repr():
     7	    assert saferepr(1) == "1"
     8	    assert saferepr(None) == "None"
     9	
    10	
    11	def test_maxsize():
    12	    s = saferepr("x" * 50, maxsize=25)
    13	    assert len(s) == 25
    14	    expected = repr("x" * 10 + "..." + "x" * 10)
    15	    assert s == expected
    16	
    17	
    18	def test_maxsize_error_on_instance():
    19	    class A:
    20	        def __repr__(self):
    21	            raise ValueError("...")
    22	
    23	    s = saferepr(("*" * 50, A()), maxsize=25)
    24	    assert len(s) == 25
    25	    assert s[0] == "(" and s[-1] == ")"
    26	
    27	
    28	def test_exceptions():
    29	    class BrokenRepr:
    30	        def __init__(self, ex):
    31	            self.ex = ex
    32	
    33	        def __repr__(self):
    34	            raise self.ex
    35	
    36	    class BrokenReprException(Exception):
    37	        __str__ = None
    38	        __repr__ = None
    39	
    40	    assert "Exception" in saferepr(BrokenRepr(Exception("broken")))
    41	    s = saferepr(BrokenReprException("really broken"))
    42	    assert "TypeError" in s
    43	    assert "TypeError" in saferepr(BrokenRepr("string"))
    44	
    45	    none = None
    46	    try:
    47	        none()
    48	    except BaseException as exc:
    49	        exp_exc = repr(exc)
    50	    obj = BrokenRepr(BrokenReprException("omg even worse"))
    51	    s2 = saferepr(obj)
    52	    assert s2 == (
    53	        "<[unpresentable exception ({!s}) raised in repr()] BrokenRepr object at 0x{:x}>".format(
    54	            exp_exc, id(obj)
    55	        )
    56	    )
    57	
    58	
    59	def test_baseexception():
    60	    """Test saferepr() with BaseExceptions, which includes pytest outcomes."""
    61	
    62	    class RaisingOnStrRepr(BaseException):
    63	        def __init__(self, exc_types):
    64	            self.exc_types = exc_types
    65	
    66	        def raise_exc(self, *args):
    67	            try:
    68	                self.exc_type = self.exc_types.pop(0)
    69	            except IndexError:
    70	                pass
    71	            if hasattr(self.exc_type, "__call__"):
    72	                raise self.exc_type(*args)
    73	            raise self.exc_type
    74	
    75	        def __str__(self):
    76	            self.raise_exc("__str__")
    77	
    78	        def __repr__(self):
    79	            self.raise_exc("__repr__")
    80	
    81	    class BrokenObj:
    82	        def __init__(self, exc):
    83	            self.exc = exc
    84	
    85	        def __repr__(self):
    86	            raise self.exc
    87	
    88	        __str__ = __repr__
    89	
    90	    baseexc_str = BaseException("__str__")
    91	    obj = BrokenObj(RaisingOnStrRepr([BaseException]))
    92	    assert saferepr(obj) == (
    93	        "<[unpresentable exception ({!r}) "
    94	        "raised in repr()] BrokenObj object at 0x{:x}>".format(baseexc_str, id(obj))
    95	    )
    96	    obj = BrokenObj(RaisingOnStrRepr([RaisingOnStrRepr([BaseException])]))
    97	    assert saferepr(obj) == (
    98	        "<[{!r} raised in repr()] BrokenObj object at 0x{:x}>".format(
    99	            baseexc_str, id(obj)
   100	        )
   101	    )
   102	
   103	    with pytest.raises(KeyboardInterrupt):
   104	        saferepr(BrokenObj(KeyboardInterrupt()))
   105	
   106	    with pytest.raises(SystemExit):
   107	        saferepr(BrokenObj(SystemExit()))
   108	
   109	    with pytest.raises(KeyboardInterrupt):
   110	        saferepr(BrokenObj(RaisingOnStrRepr([KeyboardInterrupt])))
   111	
   112	    with pytest.raises(SystemExit):
   113	        saferepr(BrokenObj(RaisingOnStrRepr([SystemExit])))
   114	
   115	    with pytest.raises(KeyboardInterrupt):
   116	        print(saferepr(BrokenObj(RaisingOnStrRepr([BaseException, KeyboardInterrupt]))))
   117	
   118	    with pytest.raises(SystemExit):
   119	        saferepr(BrokenObj(RaisingOnStrRepr([BaseException, SystemExit])))
   120	
   121	
   122	def test_buggy_builtin_repr():
   123	    # Simulate a case where a repr for a builtin raises.
   124	    # reprlib dispatches by type name, so use "int".
   125	
   126	    class int:
   127	        def __repr__(self):
   128	            raise ValueError("Buggy repr!")
   129	
   130	    assert "Buggy" in saferepr(int())
   131	
   132	
   133	def test_big_repr():
   134	    from _pytest._io.saferepr import SafeRepr
   135	
   136	    assert len(saferepr(range(1000))) <= len("[" + SafeRepr(0).maxlist * "1000" + "]")
   137	
   138	
   139	def test_repr_on_newstyle():
   140	    class Function:
   141	        def __repr__(self):
   142	            return "<%s>" % (self.name)
   143	
   144	    assert saferepr(Function())
   145	
   146	
   147	def test_unicode():
   148	    val = "£€"
   149	    reprval = "'£€'"
   150	    assert saferepr(val) == reprval
   151	
   152	
   153	def test_pformat_dispatch():
   154	    assert _pformat_dispatch("a") == "'a'"
   155	    assert _pformat_dispatch("a" * 10, width=5) == "'aaaaaaaaaa'"
   156	    assert _pformat_dispatch("foo bar", width=5) == "('foo '\n 'bar')"
   157
```

---

## STEP 5

### RESPONSE
```
Based on the PR description and the code examination, I've identified the issue:

In `/testbed/src/_pytest/_io/saferepr.py`, the `_format_repr_exception` function tries to access `obj.__class__.__name__` when handling an exception raised in a `__repr__` method. However, if the object has a `__getattribute__` method that raises an exception (as in the test case), accessing `obj.__class__` will also raise an exception, causing the error handling code itself to fail.

The fix would need to be in the `_format_repr_exception` function in `/testbed/src/_pytest/_io/saferepr.py`. The function should be modified to handle the case where accessing `obj.__class__` might also raise an exception.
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
diff --git a/src/_pytest/_io/saferepr.py b/src/_pytest/_io/saferepr.py
--- a/src/_pytest/_io/saferepr.py
+++ b/src/_pytest/_io/saferepr.py
@@ -20,7 +20,7 @@ def _format_repr_exception(exc: BaseException, obj: Any) -> str:
     except BaseException as exc:
         exc_info = "unpresentable exception ({})".format(_try_repr_or_str(exc))
     return "<[{} raised in repr()] {} object at 0x{:x}>".format(
-        exc_info, obj.__class__.__name__, id(obj)
+        exc_info, type(obj).__name__, id(obj)
     )
 
 

```

