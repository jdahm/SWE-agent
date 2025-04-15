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
I'll help you implement the necessary changes to fix the issue described in the PR description. Let's start by exploring the repository structure to understand the codebase better.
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
Based on the PR description, the issue is related to an INTERNALERROR that occurs when there's an exception in the `__repr__` method of a class. Looking at the traceback, the error happens in the `saferepr.py` file. Let's examine this file first:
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
Now, let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'import pytest

class SomeClass:
    def __getattribute__(self, attr):
        raise
    def __repr__(self):
        raise
        
def test():
    SomeClass().attr

if __name__ == "__main__":
    pytest.main(["-v", __file__])'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 4

### RESPONSE
```
Let's run the script to confirm the error:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
ERROR:
  ============================= test session starts ==============================
  platform linux -- Python 3.9.20, pytest-5.4.1.dev195+g4787fd64a, py-1.11.0, pluggy-0.13.1 -- /opt/miniconda3/envs/testbed/bin/python
  cachedir: .pytest_cache
  rootdir: /testbed, inifile: tox.ini
  collecting ... collected 1 item                                                               
  
  reproduce_error.py::test 
  INTERNALERROR> Traceback (most recent call last):
  INTERNALERROR>   File "/testbed/src/_pytest/main.py", line 191, in wrap_session
  INTERNALERROR>     session.exitstatus = doit(config, session) or 0
  INTERNALERROR>   File "/testbed/src/_pytest/main.py", line 247, in _main
  INTERNALERROR>     config.hook.pytest_runtestloop(session=session)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/hooks.py", line 286, in __call__
  INTERNALERROR>     return self._hookexec(self, self.get_hookimpls(), kwargs)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/manager.py", line 93, in _hookexec
  INTERNALERROR>     return self._inner_hookexec(hook, methods, kwargs)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/manager.py", line 84, in <lambda>
  INTERNALERROR>     self._inner_hookexec = lambda hook, methods, kwargs: hook.multicall(
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 208, in _multicall
  INTERNALERROR>     return outcome.get_result()
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 80, in get_result
  INTERNALERROR>     raise ex[1].with_traceback(ex[2])
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 187, in _multicall
  INTERNALERROR>     res = hook_impl.function(*args)
  INTERNALERROR>   File "/testbed/src/_pytest/main.py", line 272, in pytest_runtestloop
  INTERNALERROR>     item.config.hook.pytest_runtest_protocol(item=item, nextitem=nextitem)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/hooks.py", line 286, in __call__
  INTERNALERROR>     return self._hookexec(self, self.get_hookimpls(), kwargs)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/manager.py", line 93, in _hookexec
  INTERNALERROR>     return self._inner_hookexec(hook, methods, kwargs)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/manager.py", line 84, in <lambda>
  INTERNALERROR>     self._inner_hookexec = lambda hook, methods, kwargs: hook.multicall(
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 208, in _multicall
  INTERNALERROR>     return outcome.get_result()
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 80, in get_result
  INTERNALERROR>     raise ex[1].with_traceback(ex[2])
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 187, in _multicall
  INTERNALERROR>     res = hook_impl.function(*args)
  INTERNALERROR>   File "/testbed/src/_pytest/runner.py", line 89, in pytest_runtest_protocol
  INTERNALERROR>     runtestprotocol(item, nextitem=nextitem)
  INTERNALERROR>   File "/testbed/src/_pytest/runner.py", line 104, in runtestprotocol
  INTERNALERROR>     reports.append(call_and_report(item, "call", log))
  INTERNALERROR>   File "/testbed/src/_pytest/runner.py", line 192, in call_and_report
  INTERNALERROR>     report = hook.pytest_runtest_makereport(item=item, call=call)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/hooks.py", line 286, in __call__
  INTERNALERROR>     return self._hookexec(self, self.get_hookimpls(), kwargs)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/manager.py", line 93, in _hookexec
  INTERNALERROR>     return self._inner_hookexec(hook, methods, kwargs)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/manager.py", line 84, in <lambda>
  INTERNALERROR>     self._inner_hookexec = lambda hook, methods, kwargs: hook.multicall(
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 203, in _multicall
  INTERNALERROR>     gen.send(outcome)
  INTERNALERROR>   File "/testbed/src/_pytest/skipping.py", line 129, in pytest_runtest_makereport
  INTERNALERROR>     rep = outcome.get_result()
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 80, in get_result
  INTERNALERROR>     raise ex[1].with_traceback(ex[2])
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/pluggy/callers.py", line 187, in _multicall
  INTERNALERROR>     res = hook_impl.function(*args)
  INTERNALERROR>   File "/testbed/src/_pytest/runner.py", line 285, in pytest_runtest_makereport
  INTERNALERROR>     return TestReport.from_item_and_call(item, call)
  INTERNALERROR>   File "/testbed/src/_pytest/reports.py", line 294, in from_item_and_call
  INTERNALERROR>     longrepr = item.repr_failure(excinfo)
  INTERNALERROR>   File "/testbed/src/_pytest/python.py", line 1546, in repr_failure
  INTERNALERROR>     return self._repr_failure_py(excinfo, style=style)
  INTERNALERROR>   File "/testbed/src/_pytest/nodes.py", line 355, in _repr_failure_py
  INTERNALERROR>     return excinfo.getrepr(
  INTERNALERROR>   File "/testbed/src/_pytest/_code/code.py", line 635, in getrepr
  INTERNALERROR>     return fmt.repr_excinfo(self)
  INTERNALERROR>   File "/testbed/src/_pytest/_code/code.py", line 880, in repr_excinfo
  INTERNALERROR>     reprtraceback = self.repr_traceback(excinfo_)
  INTERNALERROR>   File "/testbed/src/_pytest/_code/code.py", line 824, in repr_traceback
  INTERNALERROR>     reprentry = self.repr_traceback_entry(entry, einfo)
  INTERNALERROR>   File "/testbed/src/_pytest/_code/code.py", line 785, in repr_traceback_entry
  INTERNALERROR>     reprargs = self.repr_args(entry) if not short else None
  INTERNALERROR>   File "/testbed/src/_pytest/_code/code.py", line 694, in repr_args
  INTERNALERROR>     args.append((argname, saferepr(argvalue)))
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 82, in saferepr
  INTERNALERROR>     return SafeRepr(maxsize).repr(obj)
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 51, in repr
  INTERNALERROR>     s = _format_repr_exception(exc, x)
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 23, in _format_repr_exception
  INTERNALERROR>     exc_info, obj.__class__.__name__, id(obj)
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 47, in repr
  INTERNALERROR>     s = super().repr(x)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/reprlib.py", line 52, in repr
  INTERNALERROR>     return self.repr1(x, self.maxlevel)
  INTERNALERROR>   File "/opt/miniconda3/envs/testbed/lib/python3.9/reprlib.py", line 62, in repr1
  INTERNALERROR>     return self.repr_instance(x, level)
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 60, in repr_instance
  INTERNALERROR>     s = _format_repr_exception(exc, x)
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 23, in _format_repr_exception
  INTERNALERROR>     exc_info, obj.__class__.__name__, id(obj)
  INTERNALERROR>   File "/testbed/src/_pytest/_io/saferepr.py", line 56, in repr_instance
  INTERNALERROR>     s = repr(x)
  INTERNALERROR>   File "/testbed/reproduce_error.py", line 7, in __repr__
  INTERNALERROR>     raise
  INTERNALERROR> RuntimeError: No active exception to reraise
  
  ============================ no tests ran in 0.04s =============================
```

---

## STEP 5

### RESPONSE
```
Great! We've successfully reproduced the issue. The problem is in the `__repr__` method of the `SomeClass` class, which uses a bare `raise` statement without an active exception context.

Looking at the traceback, the issue occurs in the `_format_repr_exception` function in `saferepr.py`. When an exception occurs in the `__repr__` method, pytest tries to handle it gracefully, but it's failing when the exception is a bare `raise` statement.

Let's fix the issue in the `saferepr.py` file:
```

### ACTION
```
str_replace_editor str_replace /testbed/src/_pytest/_io/saferepr.py   --old_str 'def _format_repr_exception(exc: BaseException, obj: Any) -> str:
    try:
        exc_info = _try_repr_or_str(exc)
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException as exc:
        exc_info = "unpresentable exception ({})".format(_try_repr_or_str(exc))
    return "<[{} raised in repr()] {} object at 0x{:x}>".format(
        exc_info, obj.__class__.__name__, id(obj)
    )' --new_str 'def _format_repr_exception(exc: BaseException, obj: Any) -> str:
    try:
        exc_info = _try_repr_or_str(exc)
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException as exc:
        exc_info = "unpresentable exception ({})".format(_try_repr_or_str(exc))
    try:
        class_name = obj.__class__.__name__
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException:
        class_name = "<unknown class name>"
    return "<[{} raised in repr()] {} object at 0x{:x}>".format(
        exc_info, class_name, id(obj)
    )'
```

### OBSERVATION
```
The file /testbed/src/_pytest/_io/saferepr.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/src/_pytest/_io/saferepr.py:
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
    22	    try:
    23	        class_name = obj.__class__.__name__
    24	    except (KeyboardInterrupt, SystemExit):
    25	        raise
    26	    except BaseException:
    27	        class_name = "<unknown class name>"
    28	    return "<[{} raised in repr()] {} object at 0x{:x}>".format(
    29	        exc_info, class_name, id(obj)
    30	    )
    31	
    32	
    33	def _ellipsize(s: str, maxsize: int) -> str:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 6

### RESPONSE
```
Now let's run our test script again to see if the issue is fixed:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
============================= test session starts ==============================
platform linux -- Python 3.9.20, pytest-5.4.1.dev195+g4787fd64a, py-1.11.0, pluggy-0.13.1 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed, inifile: tox.ini
collecting ... collected 1 item                                                               

reproduce_error.py::test FAILED                                          [100%]

=================================== FAILURES ===================================
_____________________________________ test _____________________________________

    def test():
>       SomeClass().attr

reproduce_error.py:10: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <[RuntimeError('No active exception to reraise') raised in repr()] <unknown class name> object at 0x7fd2bc192a00>
attr = 'attr'

    def __getattribute__(self, attr):
>       raise
E       RuntimeError: No active exception to reraise

reproduce_error.py:5: RuntimeError
=========================== short test summary info ============================
FAILED reproduce_error.py::test - RuntimeError: No active exception to reraise
============================== 1 failed in 0.04s ===============================
```

---

## STEP 7

### RESPONSE
```
Great! The test now fails with a proper error message instead of causing an INTERNALERROR. However, we should also check if there are other places in the code that might have the same issue. Let's look at the `repr_instance` method in the `SafeRepr` class:
```

### ACTION
```
str_replace_editor str_replace /testbed/src/_pytest/_io/saferepr.py   --old_str '    def repr_instance(self, x: Any, level: int) -> str:
        try:
            s = repr(x)
        except (KeyboardInterrupt, SystemExit):
            raise
        except BaseException as exc:
            s = _format_repr_exception(exc, x)
        return _ellipsize(s, self.maxsize)' --new_str '    def repr_instance(self, x: Any, level: int) -> str:
        try:
            s = repr(x)
        except (KeyboardInterrupt, SystemExit):
            raise
        except BaseException as exc:
            s = _format_repr_exception(exc, x)
        return _ellipsize(s, self.maxsize)'
```

### OBSERVATION
```
No replacement was performed, old_str `    def repr_instance(self, x: Any, level: int) -> str:
        try:
            s = repr(x)
        except (KeyboardInterrupt, SystemExit):
            raise
        except BaseException as exc:
            s = _format_repr_exception(exc, x)
        return _ellipsize(s, self.maxsize)` is the same as new_str `    def repr_instance(self, x: Any, level: int) -> str:
        try:
            s = repr(x)
        except (KeyboardInterrupt, SystemExit):
            raise
        except BaseException as exc:
            s = _format_repr_exception(exc, x)
        return _ellipsize(s, self.maxsize)`.
```

---

## STEP 8

### RESPONSE
```
The `repr_instance` method looks fine as it's already handling exceptions properly. Let's also check the `repr` method:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/_io/saferepr.py  --view_range 45 52
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/_io/saferepr.py:
    45	
    46	    def __init__(self, maxsize: int) -> None:
    47	        super().__init__()
    48	        self.maxstring = maxsize
    49	        self.maxsize = maxsize
    50	
    51	    def repr(self, x: Any) -> str:
    52	        try:
```

---

## STEP 9

### ACTION
```
str_replace_editor view /testbed/src/_pytest/_io/saferepr.py  --view_range 45 55
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/_io/saferepr.py:
    45	
    46	    def __init__(self, maxsize: int) -> None:
    47	        super().__init__()
    48	        self.maxstring = maxsize
    49	        self.maxsize = maxsize
    50	
    51	    def repr(self, x: Any) -> str:
    52	        try:
    53	            s = super().repr(x)
    54	        except (KeyboardInterrupt, SystemExit):
    55	            raise
```

---

## STEP 10

### ACTION
```
str_replace_editor view /testbed/src/_pytest/_io/saferepr.py  --view_range 45 60
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/_io/saferepr.py:
    45	
    46	    def __init__(self, maxsize: int) -> None:
    47	        super().__init__()
    48	        self.maxstring = maxsize
    49	        self.maxsize = maxsize
    50	
    51	    def repr(self, x: Any) -> str:
    52	        try:
    53	            s = super().repr(x)
    54	        except (KeyboardInterrupt, SystemExit):
    55	            raise
    56	        except BaseException as exc:
    57	            s = _format_repr_exception(exc, x)
    58	        return _ellipsize(s, self.maxsize)
    59	
    60	    def repr_instance(self, x: Any, level: int) -> str:
```

---

## STEP 11

### RESPONSE
```
The `repr` method also looks fine. Let's create a more complex test case to ensure our fix works in various scenarios:
```

### ACTION
```
str_replace_editor create /testbed/complex_test.py --file_text 'import pytest

class EmptyRaiseInRepr:
    def __repr__(self):
        raise
        
class EmptyRaiseInGetAttr:
    def __getattribute__(self, attr):
        raise
        
class RaiseExceptionInRepr:
    def __repr__(self):
        raise ValueError("Custom error in __repr__")
        
class RaiseExceptionInGetAttr:
    def __getattribute__(self, attr):
        raise ValueError("Custom error in __getattribute__")
        
class RaiseInBoth:
    def __getattribute__(self, attr):
        raise ValueError("Error in __getattribute__")
    def __repr__(self):
        raise RuntimeError("Error in __repr__")
        
class NestedRaise:
    def __repr__(self):
        try:
            EmptyRaiseInRepr().__repr__()
        except:
            raise
            
def test_empty_raise_in_repr():
    obj = EmptyRaiseInRepr()
    print(f"Object: {obj}")
    
def test_empty_raise_in_getattr():
    obj = EmptyRaiseInGetAttr()
    print(f"Attribute: {obj.attr}")
    
def test_exception_in_repr():
    obj = RaiseExceptionInRepr()
    print(f"Object: {obj}")
    
def test_exception_in_getattr():
    obj = RaiseExceptionInGetAttr()
    print(f"Attribute: {obj.attr}")
    
def test_raise_in_both():
    obj = RaiseInBoth()
    print(f"Object: {obj}")
    print(f"Attribute: {obj.attr}")
    
def test_nested_raise():
    obj = NestedRaise()
    print(f"Object: {obj}")

if __name__ == "__main__":
    pytest.main(["-v", __file__])'
```

### OBSERVATION
```
File created successfully at: /testbed/complex_test.py
```

---

## STEP 12

### RESPONSE
```
Let's run this more complex test:
```

### ACTION
```
cd /testbed && python complex_test.py
```

### OBSERVATION
```
============================= test session starts ==============================
platform linux -- Python 3.9.20, pytest-5.4.1.dev195+g4787fd64a, py-1.11.0, pluggy-0.13.1 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed, inifile: tox.ini
collecting ... collected 6 items                                                              

complex_test.py::test_empty_raise_in_repr FAILED                         [ 16%]
complex_test.py::test_empty_raise_in_getattr FAILED                      [ 33%]
complex_test.py::test_exception_in_repr FAILED                           [ 50%]
complex_test.py::test_exception_in_getattr FAILED                        [ 66%]
complex_test.py::test_raise_in_both FAILED                               [ 83%]
complex_test.py::test_nested_raise FAILED                                [100%]

=================================== FAILURES ===================================
___________________________ test_empty_raise_in_repr ___________________________

    def test_empty_raise_in_repr():
        obj = EmptyRaiseInRepr()
>       print(f"Object: {obj}")

complex_test.py:34: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <[RuntimeError('No active exception to reraise') raised in repr()] EmptyRaiseInRepr object at 0x7fb39892ae20>

    def __repr__(self):
>       raise
E       RuntimeError: No active exception to reraise

complex_test.py:5: RuntimeError
_________________________ test_empty_raise_in_getattr __________________________

    def test_empty_raise_in_getattr():
        obj = EmptyRaiseInGetAttr()
>       print(f"Attribute: {obj.attr}")

complex_test.py:38: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <complex_test.EmptyRaiseInGetAttr object at 0x7fb398929760>
attr = 'attr'

    def __getattribute__(self, attr):
>       raise
E       RuntimeError: No active exception to reraise

complex_test.py:9: RuntimeError
____________________________ test_exception_in_repr ____________________________

    def test_exception_in_repr():
        obj = RaiseExceptionInRepr()
>       print(f"Object: {obj}")

complex_test.py:42: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <[ValueError('Custom error in __repr__') raised in repr()] RaiseExceptionInRepr object at 0x7fb39892aa00>

    def __repr__(self):
>       raise ValueError("Custom error in __repr__")
E       ValueError: Custom error in __repr__

complex_test.py:13: ValueError
__________________________ test_exception_in_getattr ___________________________

    def test_exception_in_getattr():
        obj = RaiseExceptionInGetAttr()
>       print(f"Attribute: {obj.attr}")

complex_test.py:46: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <complex_test.RaiseExceptionInGetAttr object at 0x7fb39891a4c0>
attr = 'attr'

    def __getattribute__(self, attr):
>       raise ValueError("Custom error in __getattribute__")
E       ValueError: Custom error in __getattribute__

complex_test.py:17: ValueError
______________________________ test_raise_in_both ______________________________

    def test_raise_in_both():
        obj = RaiseInBoth()
>       print(f"Object: {obj}")

complex_test.py:50: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <[RuntimeError('Error in __repr__') raised in repr()] <unknown class name> object at 0x7fb3988efd00>

    def __repr__(self):
>       raise RuntimeError("Error in __repr__")
E       RuntimeError: Error in __repr__

complex_test.py:23: RuntimeError
______________________________ test_nested_raise _______________________________

    def test_nested_raise():
        obj = NestedRaise()
>       print(f"Object: {obj}")

complex_test.py:55: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
complex_test.py:28: in __repr__
    EmptyRaiseInRepr().__repr__()
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <[RuntimeError('No active exception to reraise') raised in repr()] EmptyRaiseInRepr object at 0x7fb3988758e0>

    def __repr__(self):
>       raise
E       RuntimeError: No active exception to reraise

complex_test.py:5: RuntimeError
=========================== short test summary info ============================
FAILED complex_test.py::test_empty_raise_in_repr - RuntimeError: No active ex...
FAILED complex_test.py::test_empty_raise_in_getattr - RuntimeError: No active...
FAILED complex_test.py::test_exception_in_repr - ValueError: Custom error in ...
FAILED complex_test.py::test_exception_in_getattr - ValueError: Custom error ...
FAILED complex_test.py::test_raise_in_both - RuntimeError: Error in __repr__
FAILED complex_test.py::test_nested_raise - RuntimeError: No active exception...
============================== 6 failed in 0.05s ===============================
```

---

## STEP 13

### RESPONSE
```
Great! All the tests are failing with proper error messages instead of causing an INTERNALERROR. This confirms that our fix is working correctly.

Let's also check if there are any other places in the codebase that might need similar fixes. Let's look for any other uses of `__class__.__name__` in the codebase:
```

### ACTION
```
cd /testbed && grep -r "__class__.__name__" --include="*.py" .
```

### OBSERVATION
```
./src/_pytest/capture.py:            self.__class__.__name__,
./src/_pytest/capture.py:            self.__class__.__name__,
./src/_pytest/_code/code.py:            self.__class__.__name__, saferepr(self._excinfo[1]), len(self.traceback)
./src/_pytest/nodes.py:        return "<{} {}>".format(self.__class__.__name__, getattr(self, "name", None))
./src/_pytest/_io/saferepr.py:        class_name = obj.__class__.__name__
./src/_pytest/reports.py:            self.__class__.__name__, self.nodeid, self.when, self.outcome
./src/_pytest/reports.py:        data["$report_type"] = report.__class__.__name__
./src/_pytest/main.py:            self.__class__.__name__,
./src/_pytest/outcomes.py:        return "<{} instance>".format(self.__class__.__name__)
./testing/test_collection.py:                    "collector.__class__.__name__ == 'SpecialFile'",
./testing/test_collection.py:                ("pytest_collectstart", "collector.__class__.__name__ == 'Module'"),
./testing/test_monkeypatch.py:            assert monkeypatch.__class__.__name__ == "MonkeyPatch"
./testing/python/collect.py:                assert arg.__class__.__name__ == "A"
```

---

## STEP 14

### RESPONSE
```
Let's also check for any other uses of `_format_repr_exception`:
```

### ACTION
```
cd /testbed && grep -r "_format_repr_exception" --include="*.py" .
```

### OBSERVATION
```
./src/_pytest/_io/saferepr.py:def _format_repr_exception(exc: BaseException, obj: Any) -> str:
./src/_pytest/_io/saferepr.py:            s = _format_repr_exception(exc, x)
./src/_pytest/_io/saferepr.py:            s = _format_repr_exception(exc, x)
./src/_pytest/_io/saferepr.py:        return _format_repr_exception(exc, obj)
```

---

## STEP 15

### RESPONSE
```
It looks like all the uses of `_format_repr_exception` are in the `saferepr.py` file, which we've already fixed. Let's also check for any other places that might be using `obj.__class__.__name__` in a way that could cause issues:
```

### ACTION
```
cd /testbed && grep -r "obj\.__class__.__name__" --include="*.py" .
```

### OBSERVATION
```
./src/_pytest/_io/saferepr.py:        class_name = obj.__class__.__name__
```

---

## STEP 16

### RESPONSE
```
Great! We've already fixed the only occurrence of `obj.__class__.__name__` that could potentially cause issues.

Let's create one more test case to ensure our fix works with nested objects:
```

### ACTION
```
str_replace_editor create /testbed/nested_test.py --file_text 'import pytest

class BrokenRepr:
    def __repr__(self):
        raise
        
class Container:
    def __init__(self):
        self.broken = BrokenRepr()
        
    def __repr__(self):
        return f"Container with {self.broken}"
        
class NestedContainer:
    def __init__(self):
        self.container = Container()
        
    def __repr__(self):
        return f"NestedContainer with {self.container}"
        
def test_nested_container():
    obj = NestedContainer()
    print(f"Object: {obj}")

if __name__ == "__main__":
    pytest.main(["-v", __file__])'
```

### OBSERVATION
```
File created successfully at: /testbed/nested_test.py
```

---

## STEP 17

### RESPONSE
```
Let's run this nested test:
```

### ACTION
```
cd /testbed && python nested_test.py
```

### OBSERVATION
```
============================= test session starts ==============================
platform linux -- Python 3.9.20, pytest-5.4.1.dev195+g4787fd64a, py-1.11.0, pluggy-0.13.1 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed, inifile: tox.ini
collecting ... collected 1 item                                                               

nested_test.py::test_nested_container FAILED                             [100%]

=================================== FAILURES ===================================
____________________________ test_nested_container _____________________________

    def test_nested_container():
        obj = NestedContainer()
>       print(f"Object: {obj}")

nested_test.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
nested_test.py:19: in __repr__
    return f"NestedContainer with {self.container}"
nested_test.py:12: in __repr__
    return f"Container with {self.broken}"
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <[RuntimeError('No active exception to reraise') raised in repr()] BrokenRepr object at 0x7f3314540490>

    def __repr__(self):
>       raise
E       RuntimeError: No active exception to reraise

nested_test.py:5: RuntimeError
=========================== short test summary info ============================
FAILED nested_test.py::test_nested_container - RuntimeError: No active except...
============================== 1 failed in 0.07s ===============================
```

---

## STEP 18

### RESPONSE
```
Perfect! Our fix also works with nested objects.

Let's summarize the changes we made:

1. We identified the issue in the `_format_repr_exception` function in `saferepr.py`, where it was trying to access `obj.__class__.__name__` without proper exception handling.
2. We added a try-except block around the access to `obj.__class__.__name__` to handle any exceptions that might occur, including bare `raise` statements.
3. We provided a fallback value of `"<unknown class name>"` when the class name cannot be retrieved.
4. We tested our fix with various scenarios, including empty raises, specific exceptions, and nested objects.

The fix is minimal and focused on the specific issue mentioned in the PR description. It ensures that pytest can handle exceptions in `__repr__` methods gracefully, even when they use bare `raise` statements.

Let's submit our changes:
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. Please carefully follow the steps below to help review your changes.

1. If you made any changes to your code after running the reproduction script, please run the reproduction script again.
  If the reproduction script is failing, please revisit your changes and make sure they are correct.
  If you have already removed your reproduction script, please ignore this step.
2. Remove your reproduction script (if you haven't done so already).
3. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.
  You can do this with `git checkout -- /path/to/test/file.py`. Use below <diff> to find the files you need to revert.
4. Run the submit command again to confirm.

Here is a list of all of your changes:

<diff>
diff --git a/complex_test.py b/complex_test.py
new file mode 100644
index 000000000..0b90d2775
--- /dev/null
+++ b/complex_test.py
@@ -0,0 +1,58 @@
+import pytest
+
+class EmptyRaiseInRepr:
+    def __repr__(self):
+        raise
+        
+class EmptyRaiseInGetAttr:
+    def __getattribute__(self, attr):
+        raise
+        
+class RaiseExceptionInRepr:
+    def __repr__(self):
+        raise ValueError("Custom error in __repr__")
+        
+class RaiseExceptionInGetAttr:
+    def __getattribute__(self, attr):
+        raise ValueError("Custom error in __getattribute__")
+        
+class RaiseInBoth:
+    def __getattribute__(self, attr):
+        raise ValueError("Error in __getattribute__")
+    def __repr__(self):
+        raise RuntimeError("Error in __repr__")
+        
+class NestedRaise:
+    def __repr__(self):
+        try:
+            EmptyRaiseInRepr().__repr__()
+        except:
+            raise
+            
+def test_empty_raise_in_repr():
+    obj = EmptyRaiseInRepr()
+    print(f"Object: {obj}")
+    
+def test_empty_raise_in_getattr():
+    obj = EmptyRaiseInGetAttr()
+    print(f"Attribute: {obj.attr}")
+    
+def test_exception_in_repr():
+    obj = RaiseExceptionInRepr()
+    print(f"Object: {obj}")
+    
+def test_exception_in_getattr():
+    obj = RaiseExceptionInGetAttr()
+    print(f"Attribute: {obj.attr}")
+    
+def test_raise_in_both():
+    obj = RaiseInBoth()
+    print(f"Object: {obj}")
+    print(f"Attribute: {obj.attr}")
+    
+def test_nested_raise():
+    obj = NestedRaise()
+    print(f"Object: {obj}")
+
+if __name__ == "__main__":
+    pytest.main(["-v", __file__])
\ No newline at end of file
diff --git a/nested_test.py b/nested_test.py
new file mode 100644
index 000000000..c8968fcb7
--- /dev/null
+++ b/nested_test.py
@@ -0,0 +1,26 @@
+import pytest
+
+class BrokenRepr:
+    def __repr__(self):
+        raise
+        
+class Container:
+    def __init__(self):
+        self.broken = BrokenRepr()
+        
+    def __repr__(self):
+        return f"Container with {self.broken}"
+        
+class NestedContainer:
+    def __init__(self):
+        self.container = Container()
+        
+    def __repr__(self):
+        return f"NestedContainer with {self.container}"
+        
+def test_nested_container():
+    obj = NestedContainer()
+    print(f"Object: {obj}")
+
+if __name__ == "__main__":
+    pytest.main(["-v", __file__])
\ No newline at end of file
diff --git a/reproduce_error.py b/reproduce_error.py
new file mode 100644
index 000000000..2628d3ee5
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,13 @@
+import pytest
+
+class SomeClass:
+    def __getattribute__(self, attr):
+        raise
+    def __repr__(self):
+        raise
+        
+def test():
+    SomeClass().attr
+
+if __name__ == "__main__":
+    pytest.main(["-v", __file__])
\ No newline at end of file
diff --git a/src/_pytest/_io/saferepr.py b/src/_pytest/_io/saferepr.py
index 23af4d0bb..f160233cf 100644
--- a/src/_pytest/_io/saferepr.py
+++ b/src/_pytest/_io/saferepr.py
@@ -19,8 +19,14 @@ def _format_repr_exception(exc: BaseException, obj: Any) -> str:
         raise
     except BaseException as exc:
         exc_info = "unpresentable exception ({})".format(_try_repr_or_str(exc))
+    try:
+        class_name = obj.__class__.__name__
+    except (KeyboardInterrupt, SystemExit):
+        raise
+    except BaseException:
+        class_name = "<unknown class name>"
     return "<[{} raised in repr()] {} object at 0x{:x}>".format(
-        exc_info, obj.__class__.__name__, id(obj)
+        exc_info, class_name, id(obj)
     )
 
 

</diff>
```

---

## STEP 19

### RESPONSE
```
Let's remove the test files we created for testing purposes:
```

### ACTION
```
cd /testbed && rm reproduce_error.py complex_test.py nested_test.py
```

---

## STEP 20

### RESPONSE
```
Now let's submit our changes again:
```

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/src/_pytest/_io/saferepr.py b/src/_pytest/_io/saferepr.py
index 23af4d0bb..f160233cf 100644
--- a/src/_pytest/_io/saferepr.py
+++ b/src/_pytest/_io/saferepr.py
@@ -19,8 +19,14 @@ def _format_repr_exception(exc: BaseException, obj: Any) -> str:
         raise
     except BaseException as exc:
         exc_info = "unpresentable exception ({})".format(_try_repr_or_str(exc))
+    try:
+        class_name = obj.__class__.__name__
+    except (KeyboardInterrupt, SystemExit):
+        raise
+    except BaseException:
+        class_name = "<unknown class name>"
     return "<[{} raised in repr()] {} object at 0x{:x}>".format(
-        exc_info, obj.__class__.__name__, id(obj)
+        exc_info, class_name, id(obj)
     )
 
 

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

