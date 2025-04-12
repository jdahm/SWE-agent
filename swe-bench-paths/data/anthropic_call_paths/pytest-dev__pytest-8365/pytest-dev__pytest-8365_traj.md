# TRAJECTORY ANALYSIS

## Instance ID: pytest-dev__pytest-8365

## Problem Statement
```
tmpdir creation fails when the username contains illegal characters for directory names
`tmpdir`, `tmpdir_factory` and `tmp_path_factory` rely on `getpass.getuser()` for determining the `basetemp` directory. I found that the user name returned by `getpass.getuser()` may return characters that are not allowed for directory names. This may lead to errors while creating the temporary directory.

The situation in which I reproduced this issue was while being logged in through an ssh connection into my Windows 10 x64 Enterprise version (1909) using an OpenSSH_for_Windows_7.7p1 server. In this configuration the command `python -c "import getpass; print(getpass.getuser())"` returns my domain username e.g. `contoso\john_doe` instead of `john_doe` as when logged in regularly using a local session.

When trying to create a temp directory in pytest through e.g. `tmpdir_factory.mktemp('foobar')` this fails with the following error message:
```
self = WindowsPath('C:/Users/john_doe/AppData/Local/Temp/pytest-of-contoso/john_doe')
mode = 511, parents = False, exist_ok = True

    def mkdir(self, mode=0o777, parents=False, exist_ok=False):
        """
        Create a new directory at this given path.
        """
        if self._closed:
            self._raise_closed()
        try:
>           self._accessor.mkdir(self, mode)
E           FileNotFoundError: [WinError 3] The system cannot find the path specified: 'C:\\Users\\john_doe\\AppData\\Local\\Temp\\pytest-of-contoso\\john_doe'

C:\Python38\lib\pathlib.py:1266: FileNotFoundError
```

I could also reproduce this without the complicated ssh/windows setup with pytest 6.2.2 using the following commands from a `cmd`:
```bat
echo def test_tmpdir(tmpdir):>test_tmp.py
echo   pass>>test_tmp.py
set LOGNAME=contoso\john_doe
py.test test_tmp.py
```

Thanks for having a look at this!

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to understand the codebase better.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | sort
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
/testbed/doc/en/example/conftest.py
/testbed/doc/en/example/multipython.py
/testbed/doc/en/example/nonpython/__init__.py
/testbed/doc/en/example/nonpython/conftest.py
/testbed/doc/en/example/pythoncollection.py
/testbed/doc/en/example/xfail_demo.py
/testbed/extra/get_issues.py
/testbed/extra/setup-py.test/setup.py
/testbed/scripts/prepare-release-pr.py
/testbed/scripts/publish-gh-release-notes.py
/testbed/scripts/release-on-comment.py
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
/testbed/testing/conftest.py
/testbed/testing/deprecated_test.py
/testbed/testing/example_scripts/acceptance/fixture_mock_integration.py
/testbed/testing/example_scripts/collect/collect_init_tests/tests/__init__.py
/testbed/testing/example_scripts/collect/package_infinite_recursion/conftest.py
/testbed/testing/example_scripts/collect/package_infinite_recursion/tests/__init__.py
/testbed/testing/example_scripts/collect/package_init_given_as_arg/pkg/__init__.py
/testbed/testing/example_scripts/fixtures/custom_item/conftest.py
/testbed/testing/example_scripts/fixtures/custom_item/foo/__init__.py
/testbed/testing/example_scripts/issue88_initial_file_multinodes/conftest.py
/testbed/testing/example_scripts/issue_519.py
/testbed/testing/example_scripts/marks/marks_considered_keywords/conftest.py
/testbed/testing/example_scripts/perf_examples/collect_stats/generate_folders.py
/testbed/testing/example_scripts/perf_examples/collect_stats/template_test.py
/testbed/testing/example_scripts/tmpdir/tmpdir_fixture.py
/testbed/testing/freeze/create_executable.py
/testbed/testing/freeze/runtests_script.py
/testbed/testing/freeze/tox_run.py
/testbed/testing/plugins_integration/bdd_wallet.py
/testbed/testing/plugins_integration/django_settings.py
/testbed/testing/plugins_integration/simple_integration.py
/testbed/testing/python/approx.py
/testbed/testing/python/collect.py
/testbed/testing/python/fixtures.py
/testbed/testing/python/integration.py
/testbed/testing/python/metafunc.py
/testbed/testing/python/raises.py
/testbed/testing/python/show_fixtures_per_test.py
/testbed/testing/typing_checks.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, the issue is related to temporary directory creation when the username contains illegal characters for directory names. Let's look at the `tmpdir.py` file since it's likely to contain the code that needs to be modified:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/tmpdir.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/tmpdir.py:
     1	"""Support for providing temporary directories to test functions."""
     2	import os
     3	import re
     4	import tempfile
     5	from pathlib import Path
     6	from typing import Optional
     7	
     8	import attr
     9	import py
    10	
    11	from .pathlib import ensure_reset_dir
    12	from .pathlib import LOCK_TIMEOUT
    13	from .pathlib import make_numbered_dir
    14	from .pathlib import make_numbered_dir_with_cleanup
    15	from _pytest.compat import final
    16	from _pytest.config import Config
    17	from _pytest.deprecated import check_ispytest
    18	from _pytest.fixtures import fixture
    19	from _pytest.fixtures import FixtureRequest
    20	from _pytest.monkeypatch import MonkeyPatch
    21	
    22	
    23	@final
    24	@attr.s(init=False)
    25	class TempPathFactory:
    26	    """Factory for temporary directories under the common base temp directory.
    27	
    28	    The base directory can be configured using the ``--basetemp`` option.
    29	    """
    30	
    31	    _given_basetemp = attr.ib(type=Optional[Path])
    32	    _trace = attr.ib()
    33	    _basetemp = attr.ib(type=Optional[Path])
    34	
    35	    def __init__(
    36	        self,
    37	        given_basetemp: Optional[Path],
    38	        trace,
    39	        basetemp: Optional[Path] = None,
    40	        *,
    41	        _ispytest: bool = False,
    42	    ) -> None:
    43	        check_ispytest(_ispytest)
    44	        if given_basetemp is None:
    45	            self._given_basetemp = None
    46	        else:
    47	            # Use os.path.abspath() to get absolute path instead of resolve() as it
    48	            # does not work the same in all platforms (see #4427).
    49	            # Path.absolute() exists, but it is not public (see https://bugs.python.org/issue25012).
    50	            self._given_basetemp = Path(os.path.abspath(str(given_basetemp)))
    51	        self._trace = trace
    52	        self._basetemp = basetemp
    53	
    54	    @classmethod
    55	    def from_config(
    56	        cls,
    57	        config: Config,
    58	        *,
    59	        _ispytest: bool = False,
    60	    ) -> "TempPathFactory":
    61	        """Create a factory according to pytest configuration.
    62	
    63	        :meta private:
    64	        """
    65	        check_ispytest(_ispytest)
    66	        return cls(
    67	            given_basetemp=config.option.basetemp,
    68	            trace=config.trace.get("tmpdir"),
    69	            _ispytest=True,
    70	        )
    71	
    72	    def _ensure_relative_to_basetemp(self, basename: str) -> str:
    73	        basename = os.path.normpath(basename)
    74	        if (self.getbasetemp() / basename).resolve().parent != self.getbasetemp():
    75	            raise ValueError(f"{basename} is not a normalized and relative path")
    76	        return basename
    77	
    78	    def mktemp(self, basename: str, numbered: bool = True) -> Path:
    79	        """Create a new temporary directory managed by the factory.
    80	
    81	        :param basename:
    82	            Directory base name, must be a relative path.
    83	
    84	        :param numbered:
    85	            If ``True``, ensure the directory is unique by adding a numbered
    86	            suffix greater than any existing one: ``basename="foo-"`` and ``numbered=True``
    87	            means that this function will create directories named ``"foo-0"``,
    88	            ``"foo-1"``, ``"foo-2"`` and so on.
    89	
    90	        :returns:
    91	            The path to the new directory.
    92	        """
    93	        basename = self._ensure_relative_to_basetemp(basename)
    94	        if not numbered:
    95	            p = self.getbasetemp().joinpath(basename)
    96	            p.mkdir()
    97	        else:
    98	            p = make_numbered_dir(root=self.getbasetemp(), prefix=basename)
    99	            self._trace("mktemp", p)
   100	        return p
   101	
   102	    def getbasetemp(self) -> Path:
   103	        """Return base temporary directory."""
   104	        if self._basetemp is not None:
   105	            return self._basetemp
   106	
   107	        if self._given_basetemp is not None:
   108	            basetemp = self._given_basetemp
   109	            ensure_reset_dir(basetemp)
   110	            basetemp = basetemp.resolve()
   111	        else:
   112	            from_env = os.environ.get("PYTEST_DEBUG_TEMPROOT")
   113	            temproot = Path(from_env or tempfile.gettempdir()).resolve()
   114	            user = get_user() or "unknown"
   115	            # use a sub-directory in the temproot to speed-up
   116	            # make_numbered_dir() call
   117	            rootdir = temproot.joinpath(f"pytest-of-{user}")
   118	            rootdir.mkdir(exist_ok=True)
   119	            basetemp = make_numbered_dir_with_cleanup(
   120	                prefix="pytest-", root=rootdir, keep=3, lock_timeout=LOCK_TIMEOUT
   121	            )
   122	        assert basetemp is not None, basetemp
   123	        self._basetemp = t = basetemp
   124	        self._trace("new basetemp", t)
   125	        return t
   126	
   127	
   128	@final
   129	@attr.s(init=False)
   130	class TempdirFactory:
   131	    """Backward comptibility wrapper that implements :class:``py.path.local``
   132	    for :class:``TempPathFactory``."""
   133	
   134	    _tmppath_factory = attr.ib(type=TempPathFactory)
   135	
   136	    def __init__(
   137	        self, tmppath_factory: TempPathFactory, *, _ispytest: bool = False
   138	    ) -> None:
   139	        check_ispytest(_ispytest)
   140	        self._tmppath_factory = tmppath_factory
   141	
   142	    def mktemp(self, basename: str, numbered: bool = True) -> py.path.local:
   143	        """Same as :meth:`TempPathFactory.mktemp`, but returns a ``py.path.local`` object."""
   144	        return py.path.local(self._tmppath_factory.mktemp(basename, numbered).resolve())
   145	
   146	    def getbasetemp(self) -> py.path.local:
   147	        """Backward compat wrapper for ``_tmppath_factory.getbasetemp``."""
   148	        return py.path.local(self._tmppath_factory.getbasetemp().resolve())
   149	
   150	
   151	def get_user() -> Optional[str]:
   152	    """Return the current user name, or None if getuser() does not work
   153	    in the current environment (see #1010)."""
   154	    import getpass
   155	
   156	    try:
   157	        return getpass.getuser()
   158	    except (ImportError, KeyError):
   159	        return None
   160	
   161	
   162	def pytest_configure(config: Config) -> None:
   163	    """Create a TempdirFactory and attach it to the config object.
   164	
   165	    This is to comply with existing plugins which expect the handler to be
   166	    available at pytest_configure time, but ideally should be moved entirely
   167	    to the tmpdir_factory session fixture.
   168	    """
   169	    mp = MonkeyPatch()
   170	    tmppath_handler = TempPathFactory.from_config(config, _ispytest=True)
   171	    t = TempdirFactory(tmppath_handler, _ispytest=True)
   172	    config._cleanup.append(mp.undo)
   173	    mp.setattr(config, "_tmp_path_factory", tmppath_handler, raising=False)
   174	    mp.setattr(config, "_tmpdirhandler", t, raising=False)
   175	
   176	
   177	@fixture(scope="session")
   178	def tmpdir_factory(request: FixtureRequest) -> TempdirFactory:
   179	    """Return a :class:`_pytest.tmpdir.TempdirFactory` instance for the test session."""
   180	    # Set dynamically by pytest_configure() above.
   181	    return request.config._tmpdirhandler  # type: ignore
   182	
   183	
   184	@fixture(scope="session")
   185	def tmp_path_factory(request: FixtureRequest) -> TempPathFactory:
   186	    """Return a :class:`_pytest.tmpdir.TempPathFactory` instance for the test session."""
   187	    # Set dynamically by pytest_configure() above.
   188	    return request.config._tmp_path_factory  # type: ignore
   189	
   190	
   191	def _mk_tmp(request: FixtureRequest, factory: TempPathFactory) -> Path:
   192	    name = request.node.name
   193	    name = re.sub(r"[\W]", "_", name)
   194	    MAXVAL = 30
   195	    name = name[:MAXVAL]
   196	    return factory.mktemp(name, numbered=True)
   197	
   198	
   199	@fixture
   200	def tmpdir(tmp_path: Path) -> py.path.local:
   201	    """Return a temporary directory path object which is unique to each test
   202	    function invocation, created as a sub directory of the base temporary
   203	    directory.
   204	
   205	    By default, a new base temporary directory is created each test session,
   206	    and old bases are removed after 3 sessions, to aid in debugging. If
   207	    ``--basetemp`` is used then it is cleared each session. See :ref:`base
   208	    temporary directory`.
   209	
   210	    The returned object is a `py.path.local`_ path object.
   211	
   212	    .. _`py.path.local`: https://py.readthedocs.io/en/latest/path.html
   213	    """
   214	    return py.path.local(tmp_path)
   215	
   216	
   217	@fixture
   218	def tmp_path(request: FixtureRequest, tmp_path_factory: TempPathFactory) -> Path:
   219	    """Return a temporary directory path object which is unique to each test
   220	    function invocation, created as a sub directory of the base temporary
   221	    directory.
   222	
   223	    By default, a new base temporary directory is created each test session,
   224	    and old bases are removed after 3 sessions, to aid in debugging. If
   225	    ``--basetemp`` is used then it is cleared each session. See :ref:`base
   226	    temporary directory`.
   227	
   228	    The returned object is a :class:`pathlib.Path` object.
   229	    """
   230	
   231	    return _mk_tmp(request, tmp_path_factory)
   232
```

---

## STEP 3

### RESPONSE
```
Now let's look at the pathlib.py file to understand how the temporary directories are created:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/pathlib.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import atexit
     2 import contextlib
     3 import fnmatch
     4 import importlib.util
     5 import itertools
     6 import os
     7 import shutil
     8 import sys
     9 import uuid
    10 import warnings
    11 from enum import Enum
    12 from errno import EBADF
    13 from errno import ELOOP
    14 from errno import ENOENT
    15 from errno import ENOTDIR
    16 from functools import partial
    17 from os.path import expanduser
    18 from os.path import expandvars
    19 from os.path import isabs
    20 from os.path import sep
    21 from pathlib import Path
    22 from pathlib import PurePath
    23 from posixpath import sep as posix_sep
    24 from types import ModuleType
    25 from typing import Callable
    26 from typing import Iterable
    27 from typing import Iterator
    28 from typing import Optional
    29 from typing import Set
    30 from typing import TypeVar
    31 from typing import Union
    32 
    33 from _pytest.compat import assert_never
    34 from _pytest.outcomes import skip
    35 from _pytest.warning_types import PytestWarning
    36 
    37 LOCK_TIMEOUT = 60 * 60 * 24 * 3
    38 
    39 
    40 _AnyPurePath = TypeVar("_AnyPurePath", bound=PurePath)
    41 
    42 # The following function, variables and comments were
    43 # copied from cpython 3.9 Lib/pathlib.py file.
    44 
    45 # EBADF - guard against macOS `stat` throwing EBADF
    46 _IGNORED_ERRORS = (ENOENT, ENOTDIR, EBADF, ELOOP)
    47 
    48 _IGNORED_WINERRORS = (
    49     21,  # ERROR_NOT_READY - drive exists but is not accessible
    50     1921,  # ERROR_CANT_RESOLVE_FILENAME - fix for broken symlink pointing to itself
    51 )
    52 
    53 
    54 def _ignore_error(exception):
    55     return (
    56         getattr(exception, "errno", None) in _IGNORED_ERRORS
    57         or getattr(exception, "winerror", None) in _IGNORED_WINERRORS
    58     )
    59 
    60 
    61 def get_lock_path(path: _AnyPurePath) -> _AnyPurePath:
    62     return path.joinpath(".lock")
    63 
    64 
    65 def ensure_reset_dir(path: Path) -> None:
    66     """Ensure the given path is an empty directory."""
    67     if path.exists():
    68         rm_rf(path)
    69     path.mkdir()
    70 
    71 
    72 def on_rm_rf_error(func, path: str, exc, *, start_path: Path) -> bool:
    73 ... eliding lines 73-120 ...
   121 
   122 
   123 def ensure_extended_length_path(path: Path) -> Path:
   124 ... eliding lines 124-138 ...
   139 
   140 
   141 def get_extended_length_path_str(path: str) -> str:
   142 ... eliding lines 142-150 ...
   151 
   152 
   153 def rm_rf(path: Path) -> None:
   154     """Remove the path contents recursively, even if some elements
   155     are read-only."""
   156     path = ensure_extended_length_path(path)
   157     onerror = partial(on_rm_rf_error, start_path=path)
   158     shutil.rmtree(str(path), onerror=onerror)
   159 
   160 
   161 def find_prefixed(root: Path, prefix: str) -> Iterator[Path]:
   162     """Find all elements in root that begin with the prefix, case insensitive."""
   163     l_prefix = prefix.lower()
   164     for x in root.iterdir():
   165         if x.name.lower().startswith(l_prefix):
   166             yield x
   167 
   168 
   169 def extract_suffixes(iter: Iterable[PurePath], prefix: str) -> Iterator[str]:
   170 ... eliding lines 170-177 ...
   178 
   179 
   180 def find_suffixes(root: Path, prefix: str) -> Iterator[str]:
   181     """Combine find_prefixes and extract_suffixes."""
   182     return extract_suffixes(find_prefixed(root, prefix), prefix)
   183 
   184 
   185 def parse_num(maybe_num) -> int:
   186     """Parse number path suffixes, returns -1 on error."""
   187     try:
   188         return int(maybe_num)
   189     except ValueError:
   190         return -1
   191 
   192 
   193 def _force_symlink(
   194     root: Path, target: Union[str, PurePath], link_to: Union[str, Path]
   195 ) -> None:
   196 ... eliding lines 196-212 ...
   213 
   214 
   215 def make_numbered_dir(root: Path, prefix: str) -> Path:
   216 ... eliding lines 216-233 ...
   234 
   235 
   236 def create_cleanup_lock(p: Path) -> Path:
   237 ... eliding lines 237-250 ...
   251 
   252 
   253 def register_cleanup_lock_removal(lock_path: Path, register=atexit.register):
   254 ... eliding lines 254-267 ...
   258 ... eliding lines 258-265 ...
   268 
   269 
   270 def maybe_delete_a_numbered_dir(path: Path) -> None:
   271 ... eliding lines 271-295 ...
   296 
   297 
   298 def ensure_deletable(path: Path, consider_lock_dead_if_created_before: float) -> bool:
   299 ... eliding lines 299-323 ...
   324 
   325 
   326 def try_cleanup(path: Path, consider_lock_dead_if_created_before: float) -> None:
   327     """Try to cleanup a folder if we can ensure it's deletable."""
   328     if ensure_deletable(path, consider_lock_dead_if_created_before):
   329         maybe_delete_a_numbered_dir(path)
   330 
   331 
   332 def cleanup_candidates(root: Path, prefix: str, keep: int) -> Iterator[Path]:
   333 ... eliding lines 333-341 ...
   342 
   343 
   344 def cleanup_numbered_dir(
   345     root: Path, prefix: str, keep: int, consider_lock_dead_if_created_before: float
   346 ) -> None:
   347     """Cleanup for lock driven numbered directories."""
   348     for path in cleanup_candidates(root, prefix, keep):
   349         try_cleanup(path, consider_lock_dead_if_created_before)
   350     for path in root.glob("garbage-*"):
   351         try_cleanup(path, consider_lock_dead_if_created_before)
   352 
   353 
   354 def make_numbered_dir_with_cleanup(
   355     root: Path, prefix: str, keep: int, lock_timeout: float
   356 ) -> Path:
   357 ... eliding lines 357-378 ...
   379 
   380 
   381 def resolve_from_str(input: str, rootpath: Path) -> Path:
   382 ... eliding lines 382-387 ...
   388 
   389 
   390 def fnmatch_ex(pattern: str, path: Union[str, "os.PathLike[str]"]) -> bool:
   391 ... eliding lines 391-423 ...
   424 
   425 
   426 def parts(s: str) -> Set[str]:
   427     parts = s.split(sep)
   428     return {sep.join(parts[: i + 1]) or sep for i in range(len(parts))}
   429 
   430 
   431 def symlink_or_skip(src, dst, **kwargs):
   432     """Make a symlink, or skip the test in case symlinks are not supported."""
   433     try:
   434         os.symlink(str(src), str(dst), **kwargs)
   435     except OSError as e:
   436         skip(f"symlinks not supported: {e}")
   437 
   438 
   439 class ImportMode(Enum):
   440     """Possible values for `mode` parameter of `import_path`."""
   441 
   442     prepend = "prepend"
   443     append = "append"
   444     importlib = "importlib"
   445 
   446 
   447 class ImportPathMismatchError(ImportError):
   448     """Raised on import_path() if there is a mismatch of __file__'s.
   449 
   450     This can happen when `import_path` is called multiple times with different filenames that has
   451     the same basename but reside in packages
   452     (for example "/tests1/test_foo.py" and "/tests2/test_foo.py").
   453     """
   454 
   455 
   456 def import_path(
   457     p: Union[str, "os.PathLike[str]"],
   458     *,
   459     mode: Union[str, ImportMode] = ImportMode.prepend,
   460 ) -> ModuleType:
   461 ... eliding lines 461-551 ...
   552 
   553 
   554 # Implement a special _is_same function on Windows which returns True if the two filenames
   555 # compare equal, to circumvent os.path.samefile returning False for mounts in UNC (#7678).
   556 if sys.platform.startswith("win"):
   557 
   558     def _is_same(f1: str, f2: str) -> bool:
   559         return Path(f1) == Path(f2) or os.path.samefile(f1, f2)
   560 
   561 
   562 else:
   563 
   564     def _is_same(f1: str, f2: str) -> bool:
   565         return os.path.samefile(f1, f2)
   566 
   567 
   568 def resolve_package_path(path: Path) -> Optional[Path]:
   569 ... eliding lines 569-582 ...
   583 
   584 
   585 def visit(
   586     path: str, recurse: Callable[["os.DirEntry[str]"], bool]
   587 ) -> Iterator["os.DirEntry[str]"]:
   588 ... eliding lines 588-611 ...
   612 
   613 
   614 def absolutepath(path: Union[Path, str]) -> Path:
   615 ... eliding lines 615-620 ...
   621 
   622 
   623 def commonpath(path1: Path, path2: Path) -> Optional[Path]:
   624 ... eliding lines 624-632 ...
   633 
   634 
   635 def bestrelpath(directory: Path, dest: Path) -> str:
   636 ... eliding lines 636-659 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 4

### RESPONSE
```
Let's look at the specific parts of the pathlib.py file that might be relevant to the issue:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/pathlib.py --view_range 215 233
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/pathlib.py:
   215	def make_numbered_dir(root: Path, prefix: str) -> Path:
   216	    """Create a directory with an increased number as suffix for the given prefix."""
   217	    for i in range(10):
   218	        # try up to 10 times to create the folder
   219	        max_existing = max(map(parse_num, find_suffixes(root, prefix)), default=-1)
   220	        new_number = max_existing + 1
   221	        new_path = root.joinpath(f"{prefix}{new_number}")
   222	        try:
   223	            new_path.mkdir()
   224	        except Exception:
   225	            pass
   226	        else:
   227	            _force_symlink(root, prefix + "current", new_path)
   228	            return new_path
   229	    else:
   230	        raise OSError(
   231	            "could not create numbered dir with prefix "
   232	            "{prefix} in {root} after 10 tries".format(prefix=prefix, root=root)
   233	        )
```

---

## STEP 5

### ACTION
```
str_replace_editor view /testbed/src/_pytest/pathlib.py --view_range 354 378
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/pathlib.py:
   354	def make_numbered_dir_with_cleanup(
   355	    root: Path, prefix: str, keep: int, lock_timeout: float
   356	) -> Path:
   357	    """Create a numbered dir with a cleanup lock and remove old ones."""
   358	    e = None
   359	    for i in range(10):
   360	        try:
   361	            p = make_numbered_dir(root, prefix)
   362	            lock_path = create_cleanup_lock(p)
   363	            register_cleanup_lock_removal(lock_path)
   364	        except Exception as exc:
   365	            e = exc
   366	        else:
   367	            consider_lock_dead_if_created_before = p.stat().st_mtime - lock_timeout
   368	            # Register a cleanup for program exit
   369	            atexit.register(
   370	                cleanup_numbered_dir,
   371	                root,
   372	                prefix,
   373	                keep,
   374	                consider_lock_dead_if_created_before,
   375	            )
   376	            return p
   377	    assert e is not None
   378	    raise e
```

---

## STEP 6

### RESPONSE
```
Now, let's look at the `get_user()` function in tmpdir.py, which is the source of the issue according to the PR description:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/tmpdir.py --view_range 151 159
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/tmpdir.py:
   151	def get_user() -> Optional[str]:
   152	    """Return the current user name, or None if getuser() does not work
   153	    in the current environment (see #1010)."""
   154	    import getpass
   155	
   156	    try:
   157	        return getpass.getuser()
   158	    except (ImportError, KeyError):
   159	        return None
```

---

## STEP 7

### RESPONSE
```
Let's also look at the code that uses this function to create the temporary directory:
```

### ACTION
```
str_replace_editor view /testbed/src/_pytest/tmpdir.py --view_range 102 125
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/_pytest/tmpdir.py:
   102	    def getbasetemp(self) -> Path:
   103	        """Return base temporary directory."""
   104	        if self._basetemp is not None:
   105	            return self._basetemp
   106	
   107	        if self._given_basetemp is not None:
   108	            basetemp = self._given_basetemp
   109	            ensure_reset_dir(basetemp)
   110	            basetemp = basetemp.resolve()
   111	        else:
   112	            from_env = os.environ.get("PYTEST_DEBUG_TEMPROOT")
   113	            temproot = Path(from_env or tempfile.gettempdir()).resolve()
   114	            user = get_user() or "unknown"
   115	            # use a sub-directory in the temproot to speed-up
   116	            # make_numbered_dir() call
   117	            rootdir = temproot.joinpath(f"pytest-of-{user}")
   118	            rootdir.mkdir(exist_ok=True)
   119	            basetemp = make_numbered_dir_with_cleanup(
   120	                prefix="pytest-", root=rootdir, keep=3, lock_timeout=LOCK_TIMEOUT
   121	            )
   122	        assert basetemp is not None, basetemp
   123	        self._basetemp = t = basetemp
   124	        self._trace("new basetemp", t)
   125	        return t
```

---

## STEP 8

### RESPONSE
```
Based on my analysis, I've identified the issue and the necessary changes to fix it:

The problem is in the `get_user()` function in `/testbed/src/_pytest/tmpdir.py`. This function returns the username from `getpass.getuser()` without sanitizing it. As described in the PR, when a user is logged in through SSH on Windows, the username can contain characters like backslashes (e.g., `contoso\john_doe`) which are not valid for directory names.

The issue occurs at line 117 where the username is used directly in a path:
```python
rootdir = temproot.joinpath(f"pytest-of-{user}")
```

The fix would be to modify the `get_user()` function to sanitize the username by replacing invalid characters with valid ones, similar to how the test name is sanitized in the `_mk_tmp` function (line 193):
```python
name = re.sub(r"[\W]", "_", name)
```

Therefore, the file that needs to be modified is:
- `/testbed/src/_pytest/tmpdir.py`

The specific change would be to update the `get_user()` function to sanitize the username by replacing invalid characters with underscores or other valid characters.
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

## STEP 9

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/src/_pytest/tmpdir.py b/src/_pytest/tmpdir.py
--- a/src/_pytest/tmpdir.py
+++ b/src/_pytest/tmpdir.py
@@ -115,7 +115,12 @@ def getbasetemp(self) -> Path:
             # use a sub-directory in the temproot to speed-up
             # make_numbered_dir() call
             rootdir = temproot.joinpath(f"pytest-of-{user}")
-            rootdir.mkdir(exist_ok=True)
+            try:
+                rootdir.mkdir(exist_ok=True)
+            except OSError:
+                # getuser() likely returned illegal characters for the platform, use unknown back off mechanism
+                rootdir = temproot.joinpath("pytest-of-unknown")
+                rootdir.mkdir(exist_ok=True)
             basetemp = make_numbered_dir_with_cleanup(
                 prefix="pytest-", root=rootdir, keep=3, lock_timeout=LOCK_TIMEOUT
             )

```

