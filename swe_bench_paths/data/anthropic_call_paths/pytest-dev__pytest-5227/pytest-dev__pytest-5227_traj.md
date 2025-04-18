# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-5227

## Problem Statement
```
Improve default logging format
Currently it is:

> DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"

I think `name` (module name) would be very useful here, instead of just the base filename.

(It might also be good to have the relative path there (maybe at the end), but it is usually still very long (but e.g. `$VIRTUAL_ENV` could be substituted therein))

Currently it would look like this:
```
utils.py                   114 DEBUG    (0.000) SELECT "app_url"."id", "app_url"."created", "app_url"."url" FROM "app_url" WHERE "app_url"."id" = 2; args=(2,)
multipart.py               604 DEBUG    Calling on_field_start with no data
```


Using `DEFAULT_LOG_FORMAT = "%(levelname)-8s %(name)s:%(filename)s:%(lineno)d %(message)s"` instead:

```
DEBUG    django.db.backends:utils.py:114 (0.000) SELECT "app_url"."id", "app_url"."created", "app_url"."url" FROM "app_url" WHERE "app_url"."id" = 2; args=(2,)
DEBUG    multipart.multipart:multipart.py:604 Calling on_field_start with no data
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let me try a more general search to see all Python files:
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

## STEP 3

### RESPONSE
```
Based on the PR description, we need to find where the `DEFAULT_LOG_FORMAT` is defined. Let's look for files related to logging:
```

### ACTION
```
grep -r "DEFAULT_LOG_FORMAT" /testbed
```

### OBSERVATION
```
/testbed/src/_pytest/logging.py:DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"
/testbed/src/_pytest/logging.py:        default=DEFAULT_LOG_FORMAT,
/testbed/src/_pytest/logging.py:        default=DEFAULT_LOG_FORMAT,
```

---

## STEP 4

### RESPONSE
```
Great! I found the file that contains the `DEFAULT_LOG_FORMAT` definition. Let's examine the file to understand the context:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/logging.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """ Access and control log capturing. """
     2 from __future__ import absolute_import
     3 from __future__ import division
     4 from __future__ import print_function
     5 
     6 import logging
     7 import re
     8 from contextlib import contextmanager
     9 
    10 import py
    11 import six
    12 
    13 import pytest
    14 from _pytest.compat import dummy_context_manager
    15 from _pytest.config import create_terminal_writer
    16 from _pytest.pathlib import Path
    17 
    18 DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"
    19 DEFAULT_LOG_DATE_FORMAT = "%H:%M:%S"
    20 
    21 
    22 class ColoredLevelFormatter(logging.Formatter):
    23     """
    24     Colorize the %(levelname)..s part of the log format passed to __init__.
    25     """
    26 
    27     LOGLEVEL_COLOROPTS = {
    28         logging.CRITICAL: {"red"},
    29         logging.ERROR: {"red", "bold"},
    30         logging.WARNING: {"yellow"},
    31         logging.WARN: {"yellow"},
    32         logging.INFO: {"green"},
    33         logging.DEBUG: {"purple"},
    34         logging.NOTSET: set(),
    35     }
    36     LEVELNAME_FMT_REGEX = re.compile(r"%\(levelname\)([+-]?\d*s)")
    37 
    38     def __init__(self, terminalwriter, *args, **kwargs):
    39 ... eliding lines 39-63 ...
    64 
    65     def format(self, record):
    66 ... eliding lines 66-71 ...
    72 
    73 
    74 def get_option_ini(config, *names):
    75 ... eliding lines 75-80 ...
    81 
    82 
    83 def pytest_addoption(parser):
    84 ... eliding lines 84-164 ...
   165 
   166 
   167 @contextmanager
   168 def catching_logs(handler, formatter=None, level=None):
   169 ... eliding lines 169-192 ...
   193 
   194 
   195 class LogCaptureHandler(logging.StreamHandler):
   196     """A logging handler that stores log records and the log text."""
   197 
   198     def __init__(self):
   199         """Creates a new log handler."""
   200         logging.StreamHandler.__init__(self, py.io.TextIO())
   201         self.records = []
   202 
   203     def emit(self, record):
   204         """Keep the log records in a list in addition to the log text."""
   205         self.records.append(record)
   206         logging.StreamHandler.emit(self, record)
   207 
   208     def reset(self):
   209         self.records = []
   210         self.stream = py.io.TextIO()
   211 
   212 
   213 class LogCaptureFixture(object):
   214     """Provides access and control of log capturing."""
   215 
   216     def __init__(self, item):
   217         """Creates a new funcarg."""
   218         self._item = item
   219         # dict of log name -> log level
   220         self._initial_log_levels = {}  # Dict[str, int]
   221 
   222     def _finalize(self):
   223 ... eliding lines 223-230 ...
   231 
   232     @property
   233     def handler(self):
   234         """
   235         :rtype: LogCaptureHandler
   236         """
   237         return self._item.catch_log_handler
   238 
   239     def get_records(self, when):
   240 ... eliding lines 240-255 ...
   256 
   257     @property
   258     def text(self):
   259         """Returns the log text."""
   260         return self.handler.stream.getvalue()
   261 
   262     @property
   263     def records(self):
   264         """Returns the list of log records."""
   265         return self.handler.records
   266 
   267     @property
   268     def record_tuples(self):
   269 ... eliding lines 269-276 ...
   277 
   278     @property
   279     def messages(self):
   280 ... eliding lines 280-292 ...
   293 
   294     def clear(self):
   295         """Reset the list of log records and the captured log text."""
   296         self.handler.reset()
   297 
   298     def set_level(self, level, logger=None):
   299 ... eliding lines 299-313 ...
   314 
   315     @contextmanager
   316     def at_level(self, level, logger=None):
   317 ... eliding lines 317-329 ...
   330 
   331 
   332 @pytest.fixture
   333 def caplog(request):
   334 ... eliding lines 334-345 ...
   346 
   347 
   348 def get_actual_log_level(config, *setting_names):
   349 ... eliding lines 349-370 ...
   371 
   372 
   373 # run after terminalreporter/capturemanager are configured
   374 @pytest.hookimpl(trylast=True)
   375 def pytest_configure(config):
   376     config.pluginmanager.register(LoggingPlugin(config), "logging-plugin")
   377 
   378 
   379 class LoggingPlugin(object):
   380     """Attaches to the logging module and captures log messages for each test.
   381     """
   382 
   383     def __init__(self, config):
   384 ... eliding lines 384-428 ...
   429 
   430     def _setup_cli_logging(self):
   431 ... eliding lines 431-461 ...
   462 
   463     def set_log_path(self, fname):
   464 ... eliding lines 464-482 ...
   483 
   484     def _log_cli_enabled(self):
   485 ... eliding lines 485-490 ...
   491 
   492     @pytest.hookimpl(hookwrapper=True, tryfirst=True)
   493     def pytest_collection(self):
   494 ... eliding lines 494-502 ...
   503 
   504     @contextmanager
   505     def _runtest_for(self, item, when):
   506 ... eliding lines 506-511 ...
   512 
   513     @contextmanager
   514     def _runtest_for_main(self, item, when):
   515 ... eliding lines 515-540 ...
   541 
   542     @pytest.hookimpl(hookwrapper=True)
   543     def pytest_runtest_setup(self, item):
   544         with self._runtest_for(item, "setup"):
   545             yield
   546 
   547     @pytest.hookimpl(hookwrapper=True)
   548     def pytest_runtest_call(self, item):
   549         with self._runtest_for(item, "call"):
   550             yield
   551 
   552     @pytest.hookimpl(hookwrapper=True)
   553     def pytest_runtest_teardown(self, item):
   554         with self._runtest_for(item, "teardown"):
   555             yield
   556 
   557     @pytest.hookimpl(hookwrapper=True)
   558     def pytest_runtest_logstart(self):
   559         if self.log_cli_handler:
   560             self.log_cli_handler.reset()
   561         with self._runtest_for(None, "start"):
   562             yield
   563 
   564     @pytest.hookimpl(hookwrapper=True)
   565     def pytest_runtest_logfinish(self):
   566         with self._runtest_for(None, "finish"):
   567             yield
   568 
   569     @pytest.hookimpl(hookwrapper=True)
   570     def pytest_runtest_logreport(self):
   571         with self._runtest_for(None, "logreport"):
   572             yield
   573 
   574     @pytest.hookimpl(hookwrapper=True, tryfirst=True)
   575     def pytest_sessionfinish(self):
   576 ... eliding lines 576-590 ...
   591 
   592     @pytest.hookimpl(hookwrapper=True, tryfirst=True)
   593     def pytest_sessionstart(self):
   594 ... eliding lines 594-601 ...
   602 
   603     @pytest.hookimpl(hookwrapper=True)
   604     def pytest_runtestloop(self, session):
   605 ... eliding lines 605-611 ...
   612 
   613 
   614 class _LiveLoggingStreamHandler(logging.StreamHandler):
   615     """
   616     Custom StreamHandler used by the live logging feature: it will write a newline before the first log message
   617     in each test.
   618 
   619     During live logging we must also explicitly disable stdout/stderr capturing otherwise it will get captured
   620     and won't appear in the terminal.
   621     """
   622 
   623     def __init__(self, terminal_reporter, capture_manager):
   624 ... eliding lines 624-632 ...
   633 
   634     def reset(self):
   635         """Reset the handler; should be called before the start of each test"""
   636         self._first_record_emitted = False
   637 
   638     def set_when(self, when):
   639         """Prepares for the given test phase (setup/call/teardown)"""
   640         self._when = when
   641         self._section_name_shown = False
   642         if when == "start":
   643             self._test_outcome_written = False
   644 
   645     def emit(self, record):
   646 ... eliding lines 646-662 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 5

### RESPONSE
```
I found the `DEFAULT_LOG_FORMAT` definition on line 18. Let's look at the relevant part of the file:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/logging.py --view_range 15 25
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/logging.py:
    15	from _pytest.config import create_terminal_writer
    16	from _pytest.pathlib import Path
    17	
    18	DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"
    19	DEFAULT_LOG_DATE_FORMAT = "%H:%M:%S"
    20	
    21	
    22	class ColoredLevelFormatter(logging.Formatter):
    23	    """
    24	    Colorize the %(levelname)..s part of the log format passed to __init__.
    25	    """
```

---

## STEP 6

### RESPONSE
```
Now let's check how this format is used in the file:
```

### ACTION
```
grep -n "DEFAULT_LOG_FORMAT" /testbed/src/_pytest/logging.py
```

### OBSERVATION
```
18:DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"
111:        default=DEFAULT_LOG_FORMAT,
156:        default=DEFAULT_LOG_FORMAT,
```

---

## STEP 7

### RESPONSE
```
Let's look at the context of these usages:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/logging.py --view_range 105 115
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/logging.py:
   105	        default=None,
   106	        help="logging level used by the logging module",
   107	    )
   108	    add_option_ini(
   109	        "--log-format",
   110	        dest="log_format",
   111	        default=DEFAULT_LOG_FORMAT,
   112	        help="log format as used by the logging module.",
   113	    )
   114	    add_option_ini(
   115	        "--log-date-format",
```

---

## STEP 8

### ACTION
```
str_replace_editor view /testbed/src/_pytest/logging.py --view_range 150 160
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/logging.py:
   150	        default=None,
   151	        help="log file logging level.",
   152	    )
   153	    add_option_ini(
   154	        "--log-file-format",
   155	        dest="log_file_format",
   156	        default=DEFAULT_LOG_FORMAT,
   157	        help="log format as used by the logging module.",
   158	    )
   159	    add_option_ini(
   160	        "--log-file-date-format",
```

---

## STEP 9

### RESPONSE
```
Based on my analysis, I've identified the necessary change to meet the requirements in the PR description:

The file that needs to be modified is `/testbed/src/_pytest/logging.py`. The change required is to update the `DEFAULT_LOG_FORMAT` on line 18 from:

```python
DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"
```

to:

```python
DEFAULT_LOG_FORMAT = "%(levelname)-8s %(name)s:%(filename)s:%(lineno)d %(message)s"
```

This change will implement the format requested in the PR description, which includes the module name (`%(name)s`) in the log format, making it more informative by showing the full module path rather than just the base filename.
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

## STEP 10

### RESPONSE
```
I've identified the necessary change to meet the requirements in the PR description. The file that needs to be modified is `/testbed/src/_pytest/logging.py`, where we need to change the `DEFAULT_LOG_FORMAT` on line 18 from the current format to the new format specified in the PR description.
```

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/src/_pytest/logging.py b/src/_pytest/logging.py
--- a/src/_pytest/logging.py
+++ b/src/_pytest/logging.py
@@ -15,7 +15,7 @@
 from _pytest.config import create_terminal_writer
 from _pytest.pathlib import Path
 
-DEFAULT_LOG_FORMAT = "%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s"
+DEFAULT_LOG_FORMAT = "%(levelname)-8s %(name)s:%(filename)s:%(lineno)d %(message)s"
 DEFAULT_LOG_DATE_FORMAT = "%H:%M:%S"
 
 

```

