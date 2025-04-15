# TRAJECTORY ANALYSIS

## Instance ID: pallets__flask-4992

## Problem Statement
```
Add a file mode parameter to flask.Config.from_file()
Python 3.11 introduced native TOML support with the `tomllib` package. This could work nicely with the `flask.Config.from_file()` method as an easy way to load TOML config files:

```python
app.config.from_file("config.toml", tomllib.load)
```

However, `tomllib.load()` takes an object readable in binary mode, while `flask.Config.from_file()` opens a file in text mode, resulting in this error:

```
TypeError: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
```

We can get around this with a more verbose expression, like loading from a file opened with the built-in `open()` function and passing the `dict` to `app.Config.from_mapping()`:

```python
# We have to repeat the path joining that from_file() does
with open(os.path.join(app.config.root_path, "config.toml"), "rb") as file:
    app.config.from_mapping(tomllib.load(file))
```

But adding a file mode parameter to `flask.Config.from_file()` would enable the use of a simpler expression. E.g.:

```python
app.config.from_file("config.toml", tomllib.load, mode="b")
```


```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to find the relevant code.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
/testbed/docs/conf.py
/testbed/examples/celery/make_celery.py
/testbed/examples/celery/src/task_app/__init__.py
/testbed/examples/celery/src/task_app/tasks.py
/testbed/examples/celery/src/task_app/views.py
/testbed/examples/javascript/js_example/__init__.py
/testbed/examples/javascript/js_example/views.py
/testbed/examples/javascript/tests/conftest.py
/testbed/examples/javascript/tests/test_js_example.py
/testbed/examples/tutorial/flaskr/__init__.py
/testbed/examples/tutorial/flaskr/auth.py
/testbed/examples/tutorial/flaskr/blog.py
/testbed/examples/tutorial/flaskr/db.py
/testbed/examples/tutorial/tests/conftest.py
/testbed/examples/tutorial/tests/test_auth.py
/testbed/examples/tutorial/tests/test_blog.py
/testbed/examples/tutorial/tests/test_db.py
/testbed/examples/tutorial/tests/test_factory.py
/testbed/src/flask/__init__.py
/testbed/src/flask/__main__.py
/testbed/src/flask/app.py
/testbed/src/flask/blueprints.py
/testbed/src/flask/cli.py
/testbed/src/flask/config.py
/testbed/src/flask/ctx.py
/testbed/src/flask/debughelpers.py
/testbed/src/flask/globals.py
/testbed/src/flask/helpers.py
/testbed/src/flask/json/__init__.py
/testbed/src/flask/json/provider.py
/testbed/src/flask/json/tag.py
/testbed/src/flask/logging.py
/testbed/src/flask/scaffold.py
/testbed/src/flask/sessions.py
/testbed/src/flask/signals.py
/testbed/src/flask/templating.py
/testbed/src/flask/testing.py
/testbed/src/flask/typing.py
/testbed/src/flask/views.py
/testbed/src/flask/wrappers.py
/testbed/tests/conftest.py
/testbed/tests/test_appctx.py
/testbed/tests/test_apps/blueprintapp/__init__.py
/testbed/tests/test_apps/blueprintapp/apps/__init__.py
/testbed/tests/test_apps/blueprintapp/apps/admin/__init__.py
/testbed/tests/test_apps/blueprintapp/apps/frontend/__init__.py
/testbed/tests/test_apps/cliapp/__init__.py
/testbed/tests/test_apps/cliapp/app.py
/testbed/tests/test_apps/cliapp/factory.py
/testbed/tests/test_apps/cliapp/importerrorapp.py
/testbed/tests/test_apps/cliapp/inner1/__init__.py
/testbed/tests/test_apps/cliapp/inner1/inner2/__init__.py
/testbed/tests/test_apps/cliapp/inner1/inner2/flask.py
/testbed/tests/test_apps/cliapp/multiapp.py
/testbed/tests/test_apps/helloworld/hello.py
/testbed/tests/test_apps/helloworld/wsgi.py
/testbed/tests/test_apps/subdomaintestmodule/__init__.py
/testbed/tests/test_async.py
/testbed/tests/test_basic.py
/testbed/tests/test_blueprints.py
/testbed/tests/test_cli.py
/testbed/tests/test_config.py
/testbed/tests/test_converters.py
/testbed/tests/test_helpers.py
/testbed/tests/test_instance_config.py
/testbed/tests/test_json.py
/testbed/tests/test_json_tag.py
/testbed/tests/test_logging.py
/testbed/tests/test_regression.py
/testbed/tests/test_reqctx.py
/testbed/tests/test_session_interface.py
/testbed/tests/test_signals.py
/testbed/tests/test_subclassing.py
/testbed/tests/test_templating.py
/testbed/tests/test_testing.py
/testbed/tests/test_user_error_handler.py
/testbed/tests/test_views.py
/testbed/tests/typing/typing_app_decorators.py
/testbed/tests/typing/typing_error_handler.py
/testbed/tests/typing/typing_route.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to look at the `flask.Config.from_file()` method. Let's examine the `config.py` file:
```

### ACTION
```
str_replace_editor view /testbed/src/flask/config.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/src/flask/config.py:
     1	import errno
     2	import json
     3	import os
     4	import types
     5	import typing as t
     6	
     7	from werkzeug.utils import import_string
     8	
     9	
    10	class ConfigAttribute:
    11	    """Makes an attribute forward to the config"""
    12	
    13	    def __init__(self, name: str, get_converter: t.Optional[t.Callable] = None) -> None:
    14	        self.__name__ = name
    15	        self.get_converter = get_converter
    16	
    17	    def __get__(self, obj: t.Any, owner: t.Any = None) -> t.Any:
    18	        if obj is None:
    19	            return self
    20	        rv = obj.config[self.__name__]
    21	        if self.get_converter is not None:
    22	            rv = self.get_converter(rv)
    23	        return rv
    24	
    25	    def __set__(self, obj: t.Any, value: t.Any) -> None:
    26	        obj.config[self.__name__] = value
    27	
    28	
    29	class Config(dict):
    30	    """Works exactly like a dict but provides ways to fill it from files
    31	    or special dictionaries.  There are two common patterns to populate the
    32	    config.
    33	
    34	    Either you can fill the config from a config file::
    35	
    36	        app.config.from_pyfile('yourconfig.cfg')
    37	
    38	    Or alternatively you can define the configuration options in the
    39	    module that calls :meth:`from_object` or provide an import path to
    40	    a module that should be loaded.  It is also possible to tell it to
    41	    use the same module and with that provide the configuration values
    42	    just before the call::
    43	
    44	        DEBUG = True
    45	        SECRET_KEY = 'development key'
    46	        app.config.from_object(__name__)
    47	
    48	    In both cases (loading from any Python file or loading from modules),
    49	    only uppercase keys are added to the config.  This makes it possible to use
    50	    lowercase values in the config file for temporary values that are not added
    51	    to the config or to define the config keys in the same file that implements
    52	    the application.
    53	
    54	    Probably the most interesting way to load configurations is from an
    55	    environment variable pointing to a file::
    56	
    57	        app.config.from_envvar('YOURAPPLICATION_SETTINGS')
    58	
    59	    In this case before launching the application you have to set this
    60	    environment variable to the file you want to use.  On Linux and OS X
    61	    use the export statement::
    62	
    63	        export YOURAPPLICATION_SETTINGS='/path/to/config/file'
    64	
    65	    On windows use `set` instead.
    66	
    67	    :param root_path: path to which files are read relative from.  When the
    68	                      config object is created by the application, this is
    69	                      the application's :attr:`~flask.Flask.root_path`.
    70	    :param defaults: an optional dictionary of default values
    71	    """
    72	
    73	    def __init__(self, root_path: str, defaults: t.Optional[dict] = None) -> None:
    74	        super().__init__(defaults or {})
    75	        self.root_path = root_path
    76	
    77	    def from_envvar(self, variable_name: str, silent: bool = False) -> bool:
    78	        """Loads a configuration from an environment variable pointing to
    79	        a configuration file.  This is basically just a shortcut with nicer
    80	        error messages for this line of code::
    81	
    82	            app.config.from_pyfile(os.environ['YOURAPPLICATION_SETTINGS'])
    83	
    84	        :param variable_name: name of the environment variable
    85	        :param silent: set to ``True`` if you want silent failure for missing
    86	                       files.
    87	        :return: ``True`` if the file was loaded successfully.
    88	        """
    89	        rv = os.environ.get(variable_name)
    90	        if not rv:
    91	            if silent:
    92	                return False
    93	            raise RuntimeError(
    94	                f"The environment variable {variable_name!r} is not set"
    95	                " and as such configuration could not be loaded. Set"
    96	                " this variable and make it point to a configuration"
    97	                " file"
    98	            )
    99	        return self.from_pyfile(rv, silent=silent)
   100	
   101	    def from_prefixed_env(
   102	        self, prefix: str = "FLASK", *, loads: t.Callable[[str], t.Any] = json.loads
   103	    ) -> bool:
   104	        """Load any environment variables that start with ``FLASK_``,
   105	        dropping the prefix from the env key for the config key. Values
   106	        are passed through a loading function to attempt to convert them
   107	        to more specific types than strings.
   108	
   109	        Keys are loaded in :func:`sorted` order.
   110	
   111	        The default loading function attempts to parse values as any
   112	        valid JSON type, including dicts and lists.
   113	
   114	        Specific items in nested dicts can be set by separating the
   115	        keys with double underscores (``__``). If an intermediate key
   116	        doesn't exist, it will be initialized to an empty dict.
   117	
   118	        :param prefix: Load env vars that start with this prefix,
   119	            separated with an underscore (``_``).
   120	        :param loads: Pass each string value to this function and use
   121	            the returned value as the config value. If any error is
   122	            raised it is ignored and the value remains a string. The
   123	            default is :func:`json.loads`.
   124	
   125	        .. versionadded:: 2.1
   126	        """
   127	        prefix = f"{prefix}_"
   128	        len_prefix = len(prefix)
   129	
   130	        for key in sorted(os.environ):
   131	            if not key.startswith(prefix):
   132	                continue
   133	
   134	            value = os.environ[key]
   135	
   136	            try:
   137	                value = loads(value)
   138	            except Exception:
   139	                # Keep the value as a string if loading failed.
   140	                pass
   141	
   142	            # Change to key.removeprefix(prefix) on Python >= 3.9.
   143	            key = key[len_prefix:]
   144	
   145	            if "__" not in key:
   146	                # A non-nested key, set directly.
   147	                self[key] = value
   148	                continue
   149	
   150	            # Traverse nested dictionaries with keys separated by "__".
   151	            current = self
   152	            *parts, tail = key.split("__")
   153	
   154	            for part in parts:
   155	                # If an intermediate dict does not exist, create it.
   156	                if part not in current:
   157	                    current[part] = {}
   158	
   159	                current = current[part]
   160	
   161	            current[tail] = value
   162	
   163	        return True
   164	
   165	    def from_pyfile(self, filename: str, silent: bool = False) -> bool:
   166	        """Updates the values in the config from a Python file.  This function
   167	        behaves as if the file was imported as module with the
   168	        :meth:`from_object` function.
   169	
   170	        :param filename: the filename of the config.  This can either be an
   171	                         absolute filename or a filename relative to the
   172	                         root path.
   173	        :param silent: set to ``True`` if you want silent failure for missing
   174	                       files.
   175	        :return: ``True`` if the file was loaded successfully.
   176	
   177	        .. versionadded:: 0.7
   178	           `silent` parameter.
   179	        """
   180	        filename = os.path.join(self.root_path, filename)
   181	        d = types.ModuleType("config")
   182	        d.__file__ = filename
   183	        try:
   184	            with open(filename, mode="rb") as config_file:
   185	                exec(compile(config_file.read(), filename, "exec"), d.__dict__)
   186	        except OSError as e:
   187	            if silent and e.errno in (errno.ENOENT, errno.EISDIR, errno.ENOTDIR):
   188	                return False
   189	            e.strerror = f"Unable to load configuration file ({e.strerror})"
   190	            raise
   191	        self.from_object(d)
   192	        return True
   193	
   194	    def from_object(self, obj: t.Union[object, str]) -> None:
   195	        """Updates the values from the given object.  An object can be of one
   196	        of the following two types:
   197	
   198	        -   a string: in this case the object with that name will be imported
   199	        -   an actual object reference: that object is used directly
   200	
   201	        Objects are usually either modules or classes. :meth:`from_object`
   202	        loads only the uppercase attributes of the module/class. A ``dict``
   203	        object will not work with :meth:`from_object` because the keys of a
   204	        ``dict`` are not attributes of the ``dict`` class.
   205	
   206	        Example of module-based configuration::
   207	
   208	            app.config.from_object('yourapplication.default_config')
   209	            from yourapplication import default_config
   210	            app.config.from_object(default_config)
   211	
   212	        Nothing is done to the object before loading. If the object is a
   213	        class and has ``@property`` attributes, it needs to be
   214	        instantiated before being passed to this method.
   215	
   216	        You should not use this function to load the actual configuration but
   217	        rather configuration defaults.  The actual config should be loaded
   218	        with :meth:`from_pyfile` and ideally from a location not within the
   219	        package because the package might be installed system wide.
   220	
   221	        See :ref:`config-dev-prod` for an example of class-based configuration
   222	        using :meth:`from_object`.
   223	
   224	        :param obj: an import name or object
   225	        """
   226	        if isinstance(obj, str):
   227	            obj = import_string(obj)
   228	        for key in dir(obj):
   229	            if key.isupper():
   230	                self[key] = getattr(obj, key)
   231	
   232	    def from_file(
   233	        self,
   234	        filename: str,
   235	        load: t.Callable[[t.IO[t.Any]], t.Mapping],
   236	        silent: bool = False,
   237	    ) -> bool:
   238	        """Update the values in the config from a file that is loaded
   239	        using the ``load`` parameter. The loaded data is passed to the
   240	        :meth:`from_mapping` method.
   241	
   242	        .. code-block:: python
   243	
   244	            import json
   245	            app.config.from_file("config.json", load=json.load)
   246	
   247	            import toml
   248	            app.config.from_file("config.toml", load=toml.load)
   249	
   250	        :param filename: The path to the data file. This can be an
   251	            absolute path or relative to the config root path.
   252	        :param load: A callable that takes a file handle and returns a
   253	            mapping of loaded data from the file.
   254	        :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
   255	            implements a ``read`` method.
   256	        :param silent: Ignore the file if it doesn't exist.
   257	        :return: ``True`` if the file was loaded successfully.
   258	
   259	        .. versionadded:: 2.0
   260	        """
   261	        filename = os.path.join(self.root_path, filename)
   262	
   263	        try:
   264	            with open(filename) as f:
   265	                obj = load(f)
   266	        except OSError as e:
   267	            if silent and e.errno in (errno.ENOENT, errno.EISDIR):
   268	                return False
   269	
   270	            e.strerror = f"Unable to load configuration file ({e.strerror})"
   271	            raise
   272	
   273	        return self.from_mapping(obj)
   274	
   275	    def from_mapping(
   276	        self, mapping: t.Optional[t.Mapping[str, t.Any]] = None, **kwargs: t.Any
   277	    ) -> bool:
   278	        """Updates the config like :meth:`update` ignoring items with
   279	        non-upper keys.
   280	
   281	        :return: Always returns ``True``.
   282	
   283	        .. versionadded:: 0.11
   284	        """
   285	        mappings: t.Dict[str, t.Any] = {}
   286	        if mapping is not None:
   287	            mappings.update(mapping)
   288	        mappings.update(kwargs)
   289	        for key, value in mappings.items():
   290	            if key.isupper():
   291	                self[key] = value
   292	        return True
   293	
   294	    def get_namespace(
   295	        self, namespace: str, lowercase: bool = True, trim_namespace: bool = True
   296	    ) -> t.Dict[str, t.Any]:
   297	        """Returns a dictionary containing a subset of configuration options
   298	        that match the specified namespace/prefix. Example usage::
   299	
   300	            app.config['IMAGE_STORE_TYPE'] = 'fs'
   301	            app.config['IMAGE_STORE_PATH'] = '/var/app/images'
   302	            app.config['IMAGE_STORE_BASE_URL'] = 'http://img.website.com'
   303	            image_store_config = app.config.get_namespace('IMAGE_STORE_')
   304	
   305	        The resulting dictionary `image_store_config` would look like::
   306	
   307	            {
   308	                'type': 'fs',
   309	                'path': '/var/app/images',
   310	                'base_url': 'http://img.website.com'
   311	            }
   312	
   313	        This is often useful when configuration options map directly to
   314	        keyword arguments in functions or class constructors.
   315	
   316	        :param namespace: a configuration namespace
   317	        :param lowercase: a flag indicating if the keys of the resulting
   318	                          dictionary should be lowercase
   319	        :param trim_namespace: a flag indicating if the keys of the resulting
   320	                          dictionary should not include the namespace
   321	
   322	        .. versionadded:: 0.11
   323	        """
   324	        rv = {}
   325	        for k, v in self.items():
   326	            if not k.startswith(namespace):
   327	                continue
   328	            if trim_namespace:
   329	                key = k[len(namespace) :]
   330	            else:
   331	                key = k
   332	            if lowercase:
   333	                key = key.lower()
   334	            rv[key] = v
   335	        return rv
   336	
   337	    def __repr__(self) -> str:
   338	        return f"<{type(self).__name__} {dict.__repr__(self)}>"
   339
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the test files to understand how the `from_file` method is being tested:
```

### ACTION
```
str_replace_editor view /testbed/tests/test_config.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/tests/test_config.py:
     1	import json
     2	import os
     3	import textwrap
     4	
     5	import pytest
     6	
     7	import flask
     8	
     9	
    10	# config keys used for the TestConfig
    11	TEST_KEY = "foo"
    12	SECRET_KEY = "config"
    13	
    14	
    15	def common_object_test(app):
    16	    assert app.secret_key == "config"
    17	    assert app.config["TEST_KEY"] == "foo"
    18	    assert "TestConfig" not in app.config
    19	
    20	
    21	def test_config_from_pyfile():
    22	    app = flask.Flask(__name__)
    23	    app.config.from_pyfile(f"{__file__.rsplit('.', 1)[0]}.py")
    24	    common_object_test(app)
    25	
    26	
    27	def test_config_from_object():
    28	    app = flask.Flask(__name__)
    29	    app.config.from_object(__name__)
    30	    common_object_test(app)
    31	
    32	
    33	def test_config_from_file():
    34	    app = flask.Flask(__name__)
    35	    current_dir = os.path.dirname(os.path.abspath(__file__))
    36	    app.config.from_file(os.path.join(current_dir, "static", "config.json"), json.load)
    37	    common_object_test(app)
    38	
    39	
    40	def test_from_prefixed_env(monkeypatch):
    41	    monkeypatch.setenv("FLASK_STRING", "value")
    42	    monkeypatch.setenv("FLASK_BOOL", "true")
    43	    monkeypatch.setenv("FLASK_INT", "1")
    44	    monkeypatch.setenv("FLASK_FLOAT", "1.2")
    45	    monkeypatch.setenv("FLASK_LIST", "[1, 2]")
    46	    monkeypatch.setenv("FLASK_DICT", '{"k": "v"}')
    47	    monkeypatch.setenv("NOT_FLASK_OTHER", "other")
    48	
    49	    app = flask.Flask(__name__)
    50	    app.config.from_prefixed_env()
    51	
    52	    assert app.config["STRING"] == "value"
    53	    assert app.config["BOOL"] is True
    54	    assert app.config["INT"] == 1
    55	    assert app.config["FLOAT"] == 1.2
    56	    assert app.config["LIST"] == [1, 2]
    57	    assert app.config["DICT"] == {"k": "v"}
    58	    assert "OTHER" not in app.config
    59	
    60	
    61	def test_from_prefixed_env_custom_prefix(monkeypatch):
    62	    monkeypatch.setenv("FLASK_A", "a")
    63	    monkeypatch.setenv("NOT_FLASK_A", "b")
    64	
    65	    app = flask.Flask(__name__)
    66	    app.config.from_prefixed_env("NOT_FLASK")
    67	
    68	    assert app.config["A"] == "b"
    69	
    70	
    71	def test_from_prefixed_env_nested(monkeypatch):
    72	    monkeypatch.setenv("FLASK_EXIST__ok", "other")
    73	    monkeypatch.setenv("FLASK_EXIST__inner__ik", "2")
    74	    monkeypatch.setenv("FLASK_EXIST__new__more", '{"k": false}')
    75	    monkeypatch.setenv("FLASK_NEW__K", "v")
    76	
    77	    app = flask.Flask(__name__)
    78	    app.config["EXIST"] = {"ok": "value", "flag": True, "inner": {"ik": 1}}
    79	    app.config.from_prefixed_env()
    80	
    81	    if os.name != "nt":
    82	        assert app.config["EXIST"] == {
    83	            "ok": "other",
    84	            "flag": True,
    85	            "inner": {"ik": 2},
    86	            "new": {"more": {"k": False}},
    87	        }
    88	    else:
    89	        # Windows env var keys are always uppercase.
    90	        assert app.config["EXIST"] == {
    91	            "ok": "value",
    92	            "OK": "other",
    93	            "flag": True,
    94	            "inner": {"ik": 1},
    95	            "INNER": {"IK": 2},
    96	            "NEW": {"MORE": {"k": False}},
    97	        }
    98	
    99	    assert app.config["NEW"] == {"K": "v"}
   100	
   101	
   102	def test_config_from_mapping():
   103	    app = flask.Flask(__name__)
   104	    app.config.from_mapping({"SECRET_KEY": "config", "TEST_KEY": "foo"})
   105	    common_object_test(app)
   106	
   107	    app = flask.Flask(__name__)
   108	    app.config.from_mapping([("SECRET_KEY", "config"), ("TEST_KEY", "foo")])
   109	    common_object_test(app)
   110	
   111	    app = flask.Flask(__name__)
   112	    app.config.from_mapping(SECRET_KEY="config", TEST_KEY="foo")
   113	    common_object_test(app)
   114	
   115	    app = flask.Flask(__name__)
   116	    app.config.from_mapping(SECRET_KEY="config", TEST_KEY="foo", skip_key="skip")
   117	    common_object_test(app)
   118	
   119	    app = flask.Flask(__name__)
   120	    with pytest.raises(TypeError):
   121	        app.config.from_mapping({}, {})
   122	
   123	
   124	def test_config_from_class():
   125	    class Base:
   126	        TEST_KEY = "foo"
   127	
   128	    class Test(Base):
   129	        SECRET_KEY = "config"
   130	
   131	    app = flask.Flask(__name__)
   132	    app.config.from_object(Test)
   133	    common_object_test(app)
   134	
   135	
   136	def test_config_from_envvar(monkeypatch):
   137	    monkeypatch.setattr("os.environ", {})
   138	    app = flask.Flask(__name__)
   139	
   140	    with pytest.raises(RuntimeError) as e:
   141	        app.config.from_envvar("FOO_SETTINGS")
   142	
   143	    assert "'FOO_SETTINGS' is not set" in str(e.value)
   144	    assert not app.config.from_envvar("FOO_SETTINGS", silent=True)
   145	
   146	    monkeypatch.setattr(
   147	        "os.environ", {"FOO_SETTINGS": f"{__file__.rsplit('.', 1)[0]}.py"}
   148	    )
   149	    assert app.config.from_envvar("FOO_SETTINGS")
   150	    common_object_test(app)
   151	
   152	
   153	def test_config_from_envvar_missing(monkeypatch):
   154	    monkeypatch.setattr("os.environ", {"FOO_SETTINGS": "missing.cfg"})
   155	    app = flask.Flask(__name__)
   156	    with pytest.raises(IOError) as e:
   157	        app.config.from_envvar("FOO_SETTINGS")
   158	    msg = str(e.value)
   159	    assert msg.startswith(
   160	        "[Errno 2] Unable to load configuration file (No such file or directory):"
   161	    )
   162	    assert msg.endswith("missing.cfg'")
   163	    assert not app.config.from_envvar("FOO_SETTINGS", silent=True)
   164	
   165	
   166	def test_config_missing():
   167	    app = flask.Flask(__name__)
   168	    with pytest.raises(IOError) as e:
   169	        app.config.from_pyfile("missing.cfg")
   170	    msg = str(e.value)
   171	    assert msg.startswith(
   172	        "[Errno 2] Unable to load configuration file (No such file or directory):"
   173	    )
   174	    assert msg.endswith("missing.cfg'")
   175	    assert not app.config.from_pyfile("missing.cfg", silent=True)
   176	
   177	
   178	def test_config_missing_file():
   179	    app = flask.Flask(__name__)
   180	    with pytest.raises(IOError) as e:
   181	        app.config.from_file("missing.json", load=json.load)
   182	    msg = str(e.value)
   183	    assert msg.startswith(
   184	        "[Errno 2] Unable to load configuration file (No such file or directory):"
   185	    )
   186	    assert msg.endswith("missing.json'")
   187	    assert not app.config.from_file("missing.json", load=json.load, silent=True)
   188	
   189	
   190	def test_custom_config_class():
   191	    class Config(flask.Config):
   192	        pass
   193	
   194	    class Flask(flask.Flask):
   195	        config_class = Config
   196	
   197	    app = Flask(__name__)
   198	    assert isinstance(app.config, Config)
   199	    app.config.from_object(__name__)
   200	    common_object_test(app)
   201	
   202	
   203	def test_session_lifetime():
   204	    app = flask.Flask(__name__)
   205	    app.config["PERMANENT_SESSION_LIFETIME"] = 42
   206	    assert app.permanent_session_lifetime.seconds == 42
   207	
   208	
   209	def test_get_namespace():
   210	    app = flask.Flask(__name__)
   211	    app.config["FOO_OPTION_1"] = "foo option 1"
   212	    app.config["FOO_OPTION_2"] = "foo option 2"
   213	    app.config["BAR_STUFF_1"] = "bar stuff 1"
   214	    app.config["BAR_STUFF_2"] = "bar stuff 2"
   215	    foo_options = app.config.get_namespace("FOO_")
   216	    assert 2 == len(foo_options)
   217	    assert "foo option 1" == foo_options["option_1"]
   218	    assert "foo option 2" == foo_options["option_2"]
   219	    bar_options = app.config.get_namespace("BAR_", lowercase=False)
   220	    assert 2 == len(bar_options)
   221	    assert "bar stuff 1" == bar_options["STUFF_1"]
   222	    assert "bar stuff 2" == bar_options["STUFF_2"]
   223	    foo_options = app.config.get_namespace("FOO_", trim_namespace=False)
   224	    assert 2 == len(foo_options)
   225	    assert "foo option 1" == foo_options["foo_option_1"]
   226	    assert "foo option 2" == foo_options["foo_option_2"]
   227	    bar_options = app.config.get_namespace(
   228	        "BAR_", lowercase=False, trim_namespace=False
   229	    )
   230	    assert 2 == len(bar_options)
   231	    assert "bar stuff 1" == bar_options["BAR_STUFF_1"]
   232	    assert "bar stuff 2" == bar_options["BAR_STUFF_2"]
   233	
   234	
   235	@pytest.mark.parametrize("encoding", ["utf-8", "iso-8859-15", "latin-1"])
   236	def test_from_pyfile_weird_encoding(tmpdir, encoding):
   237	    f = tmpdir.join("my_config.py")
   238	    f.write_binary(
   239	        textwrap.dedent(
   240	            f"""
   241	            # -*- coding: {encoding} -*-
   242	            TEST_VALUE = "föö"
   243	            """
   244	        ).encode(encoding)
   245	    )
   246	    app = flask.Flask(__name__)
   247	    app.config.from_pyfile(str(f))
   248	    value = app.config["TEST_VALUE"]
   249	    assert value == "föö"
   250
```

---

## STEP 4

### RESPONSE
```
Let's also check if there are any static config files used in the tests:
```

### ACTION
```
str_replace_editor view /testbed/tests/static/config.json
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/tests/static/config.json:
     1	{
     2	    "TEST_KEY": "foo",
     3	    "SECRET_KEY": "config"
     4	}
     5
```

---

## STEP 5

### RESPONSE
```
Now, let's create a script to reproduce the error mentioned in the PR description:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'import os
import tomllib
from flask import Flask

# Create a sample TOML config file
with open("config.toml", "w") as f:
    f.write("""
    TEST_KEY = "foo"
    SECRET_KEY = "config"
    """)

# Create a Flask app
app = Flask(__name__)

# Try to load the TOML config file
try:
    app.config.from_file("config.toml", tomllib.load)
    print("Config loaded successfully!")
except Exception as e:
    print(f"Error: {e}")

# Clean up
os.remove("config.toml")'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 6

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
Error: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
```

---

## STEP 7

### RESPONSE
```
Great, we've confirmed the error mentioned in the PR description. Now, let's modify the `from_file` method in `config.py` to add a `mode` parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/src/flask/config.py   --old_str '    def from_file(
        self,
        filename: str,
        load: t.Callable[[t.IO[t.Any]], t.Mapping],
        silent: bool = False,
    ) -> bool:
        """Update the values in the config from a file that is loaded
        using the ``load`` parameter. The loaded data is passed to the
        :meth:`from_mapping` method.

        .. code-block:: python

            import json
            app.config.from_file("config.json", load=json.load)

            import toml
            app.config.from_file("config.toml", load=toml.load)

        :param filename: The path to the data file. This can be an
            absolute path or relative to the config root path.
        :param load: A callable that takes a file handle and returns a
            mapping of loaded data from the file.
        :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
            implements a ``read`` method.
        :param silent: Ignore the file if it doesn'"'"'t exist.
        :return: ``True`` if the file was loaded successfully.

        .. versionadded:: 2.0
        """
        filename = os.path.join(self.root_path, filename)

        try:
            with open(filename) as f:
                obj = load(f)
        except OSError as e:
            if silent and e.errno in (errno.ENOENT, errno.EISDIR):
                return False

            e.strerror = f"Unable to load configuration file ({e.strerror})"
            raise

        return self.from_mapping(obj)' --new_str '    def from_file(
        self,
        filename: str,
        load: t.Callable[[t.IO[t.Any]], t.Mapping],
        silent: bool = False,
        mode: str = "",
    ) -> bool:
        """Update the values in the config from a file that is loaded
        using the ``load`` parameter. The loaded data is passed to the
        :meth:`from_mapping` method.

        .. code-block:: python

            import json
            app.config.from_file("config.json", load=json.load)

            import toml
            app.config.from_file("config.toml", load=toml.load)

            # Python 3.11+
            import tomllib
            app.config.from_file("config.toml", load=tomllib.load, mode="b")

        :param filename: The path to the data file. This can be an
            absolute path or relative to the config root path.
        :param load: A callable that takes a file handle and returns a
            mapping of loaded data from the file.
        :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
            implements a ``read`` method.
        :param silent: Ignore the file if it doesn'"'"'t exist.
        :param mode: The file mode. If not provided, defaults to text mode.
            For binary mode, use "b".
        :return: ``True`` if the file was loaded successfully.

        .. versionadded:: 2.0
        """
        filename = os.path.join(self.root_path, filename)

        try:
            with open(filename, f"r{mode}") as f:
                obj = load(f)
        except OSError as e:
            if silent and e.errno in (errno.ENOENT, errno.EISDIR):
                return False

            e.strerror = f"Unable to load configuration file ({e.strerror})"
            raise

        return self.from_mapping(obj)'
```

### OBSERVATION
```
The file /testbed/src/flask/config.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/src/flask/config.py:
   227	            obj = import_string(obj)
   228	        for key in dir(obj):
   229	            if key.isupper():
   230	                self[key] = getattr(obj, key)
   231	
   232	    def from_file(
   233	        self,
   234	        filename: str,
   235	        load: t.Callable[[t.IO[t.Any]], t.Mapping],
   236	        silent: bool = False,
   237	        mode: str = "",
   238	    ) -> bool:
   239	        """Update the values in the config from a file that is loaded
   240	        using the ``load`` parameter. The loaded data is passed to the
   241	        :meth:`from_mapping` method.
   242	
   243	        .. code-block:: python
   244	
   245	            import json
   246	            app.config.from_file("config.json", load=json.load)
   247	
   248	            import toml
   249	            app.config.from_file("config.toml", load=toml.load)
   250	
   251	            # Python 3.11+
   252	            import tomllib
   253	            app.config.from_file("config.toml", load=tomllib.load, mode="b")
   254	
   255	        :param filename: The path to the data file. This can be an
   256	            absolute path or relative to the config root path.
   257	        :param load: A callable that takes a file handle and returns a
   258	            mapping of loaded data from the file.
   259	        :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
   260	            implements a ``read`` method.
   261	        :param silent: Ignore the file if it doesn't exist.
   262	        :param mode: The file mode. If not provided, defaults to text mode.
   263	            For binary mode, use "b".
   264	        :return: ``True`` if the file was loaded successfully.
   265	
   266	        .. versionadded:: 2.0
   267	        """
   268	        filename = os.path.join(self.root_path, filename)
   269	
   270	        try:
   271	            with open(filename, f"r{mode}") as f:
   272	                obj = load(f)
   273	        except OSError as e:
   274	            if silent and e.errno in (errno.ENOENT, errno.EISDIR):
   275	                return False
   276	
   277	            e.strerror = f"Unable to load configuration file ({e.strerror})"
   278	            raise
   279	
   280	        return self.from_mapping(obj)
   281	
   282	    def from_mapping(
   283	        self, mapping: t.Optional[t.Mapping[str, t.Any]] = None, **kwargs: t.Any
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 8

### RESPONSE
```
Now, let's update our script to test the fix:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_error.py   --old_str 'import os
import tomllib
from flask import Flask

# Create a sample TOML config file
with open("config.toml", "w") as f:
    f.write("""
    TEST_KEY = "foo"
    SECRET_KEY = "config"
    """)

# Create a Flask app
app = Flask(__name__)

# Try to load the TOML config file
try:
    app.config.from_file("config.toml", tomllib.load)
    print("Config loaded successfully!")
except Exception as e:
    print(f"Error: {e}")

# Clean up
os.remove("config.toml")' --new_str 'import os
import tomllib
from flask import Flask

# Create a sample TOML config file
with open("config.toml", "w") as f:
    f.write("""
    TEST_KEY = "foo"
    SECRET_KEY = "config"
    """)

# Create a Flask app
app = Flask(__name__)

# Try to load the TOML config file without mode parameter (should fail)
try:
    app.config.from_file("config.toml", tomllib.load)
    print("Config loaded successfully without mode parameter!")
except Exception as e:
    print(f"Error without mode parameter: {e}")

# Try to load the TOML config file with mode parameter (should succeed)
try:
    app.config.from_file("config.toml", tomllib.load, mode="b")
    print("Config loaded successfully with mode parameter!")
    print(f"Config values: TEST_KEY={app.config.get('"'"'TEST_KEY'"'"')}, SECRET_KEY={app.config.get('"'"'SECRET_KEY'"'"')}")
except Exception as e:
    print(f"Error with mode parameter: {e}")

# Clean up
os.remove("config.toml")'
```

### OBSERVATION
```
The file /testbed/reproduce_error.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_error.py:
     1	import os
     2	import tomllib
     3	from flask import Flask
     4	
     5	# Create a sample TOML config file
     6	with open("config.toml", "w") as f:
     7	    f.write("""
     8	    TEST_KEY = "foo"
     9	    SECRET_KEY = "config"
    10	    """)
    11	
    12	# Create a Flask app
    13	app = Flask(__name__)
    14	
    15	# Try to load the TOML config file without mode parameter (should fail)
    16	try:
    17	    app.config.from_file("config.toml", tomllib.load)
    18	    print("Config loaded successfully without mode parameter!")
    19	except Exception as e:
    20	    print(f"Error without mode parameter: {e}")
    21	
    22	# Try to load the TOML config file with mode parameter (should succeed)
    23	try:
    24	    app.config.from_file("config.toml", tomllib.load, mode="b")
    25	    print("Config loaded successfully with mode parameter!")
    26	    print(f"Config values: TEST_KEY={app.config.get('TEST_KEY')}, SECRET_KEY={app.config.get('SECRET_KEY')}")
    27	except Exception as e:
    28	    print(f"Error with mode parameter: {e}")
    29	
    30	# Clean up
    31	os.remove("config.toml")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 9

### RESPONSE
```
Let's run the updated script to test our fix:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
Error without mode parameter: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
Config loaded successfully with mode parameter!
Config values: TEST_KEY=foo, SECRET_KEY=config
```

---

## STEP 10

### RESPONSE
```
Great! Our fix works as expected. The script shows that:
1. Without the mode parameter, we still get the original error
2. With the mode parameter set to "b", the TOML file loads successfully

Let's also create a more comprehensive test script to check edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text 'import os
import json
import tomllib
from flask import Flask

# Create test files
with open("config.json", "w") as f:
    json.dump({"TEST_KEY": "json_value", "SECRET_KEY": "json_secret"}, f)

with open("config.toml", "w") as f:
    f.write("""
    TEST_KEY = "toml_value"
    SECRET_KEY = "toml_secret"
    """)

# Test cases
def test_json_default_mode():
    """Test JSON with default mode (text mode)"""
    app = Flask(__name__)
    result = app.config.from_file("config.json", json.load)
    print(f"JSON default mode: {result}")
    print(f"  TEST_KEY={app.config.get('"'"'TEST_KEY'"'"')}")
    print(f"  SECRET_KEY={app.config.get('"'"'SECRET_KEY'"'"')}")

def test_json_explicit_text_mode():
    """Test JSON with explicit text mode"""
    app = Flask(__name__)
    result = app.config.from_file("config.json", json.load, mode="")
    print(f"JSON explicit text mode: {result}")
    print(f"  TEST_KEY={app.config.get('"'"'TEST_KEY'"'"')}")
    print(f"  SECRET_KEY={app.config.get('"'"'SECRET_KEY'"'"')}")

def test_json_binary_mode():
    """Test JSON with binary mode (should fail for json.load)"""
    app = Flask(__name__)
    try:
        result = app.config.from_file("config.json", json.load, mode="b")
        print(f"JSON binary mode: {result}")
        print(f"  TEST_KEY={app.config.get('"'"'TEST_KEY'"'"')}")
        print(f"  SECRET_KEY={app.config.get('"'"'SECRET_KEY'"'"')}")
    except Exception as e:
        print(f"JSON binary mode error: {e}")

def test_toml_default_mode():
    """Test TOML with default mode (should fail)"""
    app = Flask(__name__)
    try:
        result = app.config.from_file("config.toml", tomllib.load)
        print(f"TOML default mode: {result}")
        print(f"  TEST_KEY={app.config.get('"'"'TEST_KEY'"'"')}")
        print(f"  SECRET_KEY={app.config.get('"'"'SECRET_KEY'"'"')}")
    except Exception as e:
        print(f"TOML default mode error: {e}")

def test_toml_binary_mode():
    """Test TOML with binary mode"""
    app = Flask(__name__)
    result = app.config.from_file("config.toml", tomllib.load, mode="b")
    print(f"TOML binary mode: {result}")
    print(f"  TEST_KEY={app.config.get('"'"'TEST_KEY'"'"')}")
    print(f"  SECRET_KEY={app.config.get('"'"'SECRET_KEY'"'"')}")

def test_nonexistent_file_silent():
    """Test nonexistent file with silent=True"""
    app = Flask(__name__)
    result = app.config.from_file("nonexistent.toml", tomllib.load, mode="b", silent=True)
    print(f"Nonexistent file silent=True: {result}")

def test_nonexistent_file_not_silent():
    """Test nonexistent file with silent=False"""
    app = Flask(__name__)
    try:
        result = app.config.from_file("nonexistent.toml", tomllib.load, mode="b", silent=False)
        print(f"Nonexistent file silent=False: {result}")
    except Exception as e:
        print(f"Nonexistent file silent=False error: {e}")

# Run tests
print("=== Testing edge cases for from_file with mode parameter ===")
test_json_default_mode()
test_json_explicit_text_mode()
test_json_binary_mode()
test_toml_default_mode()
test_toml_binary_mode()
test_nonexistent_file_silent()
test_nonexistent_file_not_silent()

# Clean up
os.remove("config.json")
os.remove("config.toml")
print("=== Tests completed ===")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 11

### RESPONSE
```
Let's run the edge case tests:
```

### ACTION
```
cd /testbed && python test_edge_cases.py
```

### OBSERVATION
```
=== Testing edge cases for from_file with mode parameter ===
JSON default mode: True
  TEST_KEY=json_value
  SECRET_KEY=json_secret
JSON explicit text mode: True
  TEST_KEY=json_value
  SECRET_KEY=json_secret
JSON binary mode: True
  TEST_KEY=json_value
  SECRET_KEY=json_secret
TOML default mode error: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
TOML binary mode: True
  TEST_KEY=toml_value
  SECRET_KEY=toml_secret
Nonexistent file silent=True: False
Nonexistent file silent=False error: [Errno 2] Unable to load configuration file (No such file or directory): '/testbed/nonexistent.toml'
=== Tests completed ===
```

---

## STEP 12

### RESPONSE
```
The edge case tests show that our implementation works correctly:

1. JSON files work in both text and binary mode
2. TOML files require binary mode
3. The `silent` parameter works as expected for nonexistent files

Let's also check if there are any existing tests for the `from_file` method that we need to update:
```

### ACTION
```
cd /testbed && grep -r "from_file" --include="*.py" tests/
```

### OBSERVATION
```
tests/test_config.py:def test_config_from_file():
tests/test_config.py:    app.config.from_file(os.path.join(current_dir, "static", "config.json"), json.load)
tests/test_config.py:        app.config.from_file("missing.json", load=json.load)
tests/test_config.py:    assert not app.config.from_file("missing.json", load=json.load, silent=True)
```

---

## STEP 13

### RESPONSE
```
The existing tests for `from_file` don't need to be updated since they don't specify a mode parameter, and the default behavior (text mode) still works for JSON files.

Let's create a test specifically for the TOML use case:
```

### ACTION
```
str_replace_editor create /testbed/test_toml_config.py --file_text 'import os
import tomllib
from flask import Flask

# Create a sample TOML config file
with open("config.toml", "w") as f:
    f.write("""
    # This is a TOML config file
    TEST_KEY = "toml_test_value"
    SECRET_KEY = "toml_secret_value"
    
    [SECTION]
    NESTED_VALUE = "nested value"
    
    [DATABASE]
    URI = "sqlite:///test.db"
    POOL_SIZE = 5
    """)

# Create a Flask app
app = Flask(__name__)

# Load the TOML config file with the new mode parameter
app.config.from_file("config.toml", tomllib.load, mode="b")

# Print the loaded configuration
print("=== TOML Configuration Loaded ===")
print(f"TEST_KEY = {app.config['"'"'TEST_KEY'"'"']}")
print(f"SECRET_KEY = {app.config['"'"'SECRET_KEY'"'"']}")
print(f"SECTION = {app.config['"'"'SECTION'"'"']}")
print(f"DATABASE = {app.config['"'"'DATABASE'"'"']}")

# Clean up
os.remove("config.toml")
print("=== Test completed ===")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_toml_config.py
```

---

## STEP 14

### RESPONSE
```
Let's run the TOML-specific test:
```

### ACTION
```
cd /testbed && python test_toml_config.py
```

### OBSERVATION
```
=== TOML Configuration Loaded ===
TEST_KEY = toml_test_value
SECRET_KEY = toml_secret_value
SECTION = {'NESTED_VALUE': 'nested value'}
DATABASE = {'URI': 'sqlite:///test.db', 'POOL_SIZE': 5}
=== Test completed ===
```

---

## STEP 15

### RESPONSE
```
Great! Our implementation successfully loads TOML configuration files with nested structures.

Let's summarize the changes we've made:

1. We identified the issue in the `from_file` method in `flask/config.py` where it was opening files in text mode by default, which doesn't work with `tomllib.load()` that requires binary mode.

2. We added a new `mode` parameter to the `from_file` method with a default value of `""` (empty string), which allows users to specify the file mode. For binary mode, users can pass `mode="b"`.

3. We updated the method's docstring to include an example of using `tomllib.load` with the new `mode` parameter.

4. We tested our implementation with various scenarios:
   - Loading JSON files in text mode (default behavior)
   - Loading JSON files in binary mode
   - Loading TOML files in binary mode
   - Testing error handling for nonexistent files
   - Testing with nested TOML structures

The changes we made are minimal and backward compatible:
- Existing code that uses `from_file` without specifying a mode will continue to work as before
- New code can take advantage of the `mode` parameter to load TOML files using `tomllib.load`

This implementation satisfies the requirements specified in the PR description, allowing users to load TOML configuration files with a simple expression:

```python
app.config.from_file("config.toml", tomllib.load, mode="b")
```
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
diff --git a/reproduce_error.py b/reproduce_error.py
new file mode 100644
index 00000000..c3b579fa
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,31 @@
+import os
+import tomllib
+from flask import Flask
+
+# Create a sample TOML config file
+with open("config.toml", "w") as f:
+    f.write("""
+    TEST_KEY = "foo"
+    SECRET_KEY = "config"
+    """)
+
+# Create a Flask app
+app = Flask(__name__)
+
+# Try to load the TOML config file without mode parameter (should fail)
+try:
+    app.config.from_file("config.toml", tomllib.load)
+    print("Config loaded successfully without mode parameter!")
+except Exception as e:
+    print(f"Error without mode parameter: {e}")
+
+# Try to load the TOML config file with mode parameter (should succeed)
+try:
+    app.config.from_file("config.toml", tomllib.load, mode="b")
+    print("Config loaded successfully with mode parameter!")
+    print(f"Config values: TEST_KEY={app.config.get('TEST_KEY')}, SECRET_KEY={app.config.get('SECRET_KEY')}")
+except Exception as e:
+    print(f"Error with mode parameter: {e}")
+
+# Clean up
+os.remove("config.toml")
\ No newline at end of file
diff --git a/src/flask/config.py b/src/flask/config.py
index d4fc310f..b6a8fa5c 100644
--- a/src/flask/config.py
+++ b/src/flask/config.py
@@ -234,6 +234,7 @@ class Config(dict):
         filename: str,
         load: t.Callable[[t.IO[t.Any]], t.Mapping],
         silent: bool = False,
+        mode: str = "",
     ) -> bool:
         """Update the values in the config from a file that is loaded
         using the ``load`` parameter. The loaded data is passed to the
@@ -247,6 +248,10 @@ class Config(dict):
             import toml
             app.config.from_file("config.toml", load=toml.load)
 
+            # Python 3.11+
+            import tomllib
+            app.config.from_file("config.toml", load=tomllib.load, mode="b")
+
         :param filename: The path to the data file. This can be an
             absolute path or relative to the config root path.
         :param load: A callable that takes a file handle and returns a
@@ -254,6 +259,8 @@ class Config(dict):
         :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
             implements a ``read`` method.
         :param silent: Ignore the file if it doesn't exist.
+        :param mode: The file mode. If not provided, defaults to text mode.
+            For binary mode, use "b".
         :return: ``True`` if the file was loaded successfully.
 
         .. versionadded:: 2.0
@@ -261,7 +268,7 @@ class Config(dict):
         filename = os.path.join(self.root_path, filename)
 
         try:
-            with open(filename) as f:
+            with open(filename, f"r{mode}") as f:
                 obj = load(f)
         except OSError as e:
             if silent and e.errno in (errno.ENOENT, errno.EISDIR):
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 00000000..814b36ef
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,91 @@
+import os
+import json
+import tomllib
+from flask import Flask
+
+# Create test files
+with open("config.json", "w") as f:
+    json.dump({"TEST_KEY": "json_value", "SECRET_KEY": "json_secret"}, f)
+
+with open("config.toml", "w") as f:
+    f.write("""
+    TEST_KEY = "toml_value"
+    SECRET_KEY = "toml_secret"
+    """)
+
+# Test cases
+def test_json_default_mode():
+    """Test JSON with default mode (text mode)"""
+    app = Flask(__name__)
+    result = app.config.from_file("config.json", json.load)
+    print(f"JSON default mode: {result}")
+    print(f"  TEST_KEY={app.config.get('TEST_KEY')}")
+    print(f"  SECRET_KEY={app.config.get('SECRET_KEY')}")
+
+def test_json_explicit_text_mode():
+    """Test JSON with explicit text mode"""
+    app = Flask(__name__)
+    result = app.config.from_file("config.json", json.load, mode="")
+    print(f"JSON explicit text mode: {result}")
+    print(f"  TEST_KEY={app.config.get('TEST_KEY')}")
+    print(f"  SECRET_KEY={app.config.get('SECRET_KEY')}")
+
+def test_json_binary_mode():
+    """Test JSON with binary mode (should fail for json.load)"""
+    app = Flask(__name__)
+    try:
+        result = app.config.from_file("config.json", json.load, mode="b")
+        print(f"JSON binary mode: {result}")
+        print(f"  TEST_KEY={app.config.get('TEST_KEY')}")
+        print(f"  SECRET_KEY={app.config.get('SECRET_KEY')}")
+    except Exception as e:
+        print(f"JSON binary mode error: {e}")
+
+def test_toml_default_mode():
+    """Test TOML with default mode (should fail)"""
+    app = Flask(__name__)
+    try:
+        result = app.config.from_file("config.toml", tomllib.load)
+        print(f"TOML default mode: {result}")
+        print(f"  TEST_KEY={app.config.get('TEST_KEY')}")
+        print(f"  SECRET_KEY={app.config.get('SECRET_KEY')}")
+    except Exception as e:
+        print(f"TOML default mode error: {e}")
+
+def test_toml_binary_mode():
+    """Test TOML with binary mode"""
+    app = Flask(__name__)
+    result = app.config.from_file("config.toml", tomllib.load, mode="b")
+    print(f"TOML binary mode: {result}")
+    print(f"  TEST_KEY={app.config.get('TEST_KEY')}")
+    print(f"  SECRET_KEY={app.config.get('SECRET_KEY')}")
+
+def test_nonexistent_file_silent():
+    """Test nonexistent file with silent=True"""
+    app = Flask(__name__)
+    result = app.config.from_file("nonexistent.toml", tomllib.load, mode="b", silent=True)
+    print(f"Nonexistent file silent=True: {result}")
+
+def test_nonexistent_file_not_silent():
+    """Test nonexistent file with silent=False"""
+    app = Flask(__name__)
+    try:
+        result = app.config.from_file("nonexistent.toml", tomllib.load, mode="b", silent=False)
+        print(f"Nonexistent file silent=False: {result}")
+    except Exception as e:
+        print(f"Nonexistent file silent=False error: {e}")
+
+# Run tests
+print("=== Testing edge cases for from_file with mode parameter ===")
+test_json_default_mode()
+test_json_explicit_text_mode()
+test_json_binary_mode()
+test_toml_default_mode()
+test_toml_binary_mode()
+test_nonexistent_file_silent()
+test_nonexistent_file_not_silent()
+
+# Clean up
+os.remove("config.json")
+os.remove("config.toml")
+print("=== Tests completed ===")
\ No newline at end of file
diff --git a/test_toml_config.py b/test_toml_config.py
new file mode 100644
index 00000000..3285c08d
--- /dev/null
+++ b/test_toml_config.py
@@ -0,0 +1,35 @@
+import os
+import tomllib
+from flask import Flask
+
+# Create a sample TOML config file
+with open("config.toml", "w") as f:
+    f.write("""
+    # This is a TOML config file
+    TEST_KEY = "toml_test_value"
+    SECRET_KEY = "toml_secret_value"
+    
+    [SECTION]
+    NESTED_VALUE = "nested value"
+    
+    [DATABASE]
+    URI = "sqlite:///test.db"
+    POOL_SIZE = 5
+    """)
+
+# Create a Flask app
+app = Flask(__name__)
+
+# Load the TOML config file with the new mode parameter
+app.config.from_file("config.toml", tomllib.load, mode="b")
+
+# Print the loaded configuration
+print("=== TOML Configuration Loaded ===")
+print(f"TEST_KEY = {app.config['TEST_KEY']}")
+print(f"SECRET_KEY = {app.config['SECRET_KEY']}")
+print(f"SECTION = {app.config['SECTION']}")
+print(f"DATABASE = {app.config['DATABASE']}")
+
+# Clean up
+os.remove("config.toml")
+print("=== Test completed ===")
\ No newline at end of file

</diff>
```

---

## STEP 16

### RESPONSE
```
Let me clean up the test files I created:
```

### ACTION
```
cd /testbed && rm -f reproduce_error.py test_edge_cases.py test_toml_config.py
```

---

## STEP 17

### RESPONSE
```
Now let's submit again:
```

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/src/flask/config.py b/src/flask/config.py
index d4fc310f..b6a8fa5c 100644
--- a/src/flask/config.py
+++ b/src/flask/config.py
@@ -234,6 +234,7 @@ class Config(dict):
         filename: str,
         load: t.Callable[[t.IO[t.Any]], t.Mapping],
         silent: bool = False,
+        mode: str = "",
     ) -> bool:
         """Update the values in the config from a file that is loaded
         using the ``load`` parameter. The loaded data is passed to the
@@ -247,6 +248,10 @@ class Config(dict):
             import toml
             app.config.from_file("config.toml", load=toml.load)
 
+            # Python 3.11+
+            import tomllib
+            app.config.from_file("config.toml", load=tomllib.load, mode="b")
+
         :param filename: The path to the data file. This can be an
             absolute path or relative to the config root path.
         :param load: A callable that takes a file handle and returns a
@@ -254,6 +259,8 @@ class Config(dict):
         :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
             implements a ``read`` method.
         :param silent: Ignore the file if it doesn't exist.
+        :param mode: The file mode. If not provided, defaults to text mode.
+            For binary mode, use "b".
         :return: ``True`` if the file was loaded successfully.
 
         .. versionadded:: 2.0
@@ -261,7 +268,7 @@ class Config(dict):
         filename = os.path.join(self.root_path, filename)
 
         try:
-            with open(filename) as f:
+            with open(filename, f"r{mode}") as f:
                 obj = load(f)
         except OSError as e:
             if silent and e.errno in (errno.ENOENT, errno.EISDIR):

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/src/flask/config.py b/src/flask/config.py
--- a/src/flask/config.py
+++ b/src/flask/config.py
@@ -234,6 +234,7 @@ def from_file(
         filename: str,
         load: t.Callable[[t.IO[t.Any]], t.Mapping],
         silent: bool = False,
+        text: bool = True,
     ) -> bool:
         """Update the values in the config from a file that is loaded
         using the ``load`` parameter. The loaded data is passed to the
@@ -244,8 +245,8 @@ def from_file(
             import json
             app.config.from_file("config.json", load=json.load)
 
-            import toml
-            app.config.from_file("config.toml", load=toml.load)
+            import tomllib
+            app.config.from_file("config.toml", load=tomllib.load, text=False)
 
         :param filename: The path to the data file. This can be an
             absolute path or relative to the config root path.
@@ -254,14 +255,18 @@ def from_file(
         :type load: ``Callable[[Reader], Mapping]`` where ``Reader``
             implements a ``read`` method.
         :param silent: Ignore the file if it doesn't exist.
+        :param text: Open the file in text or binary mode.
         :return: ``True`` if the file was loaded successfully.
 
+        .. versionchanged:: 2.3
+            The ``text`` parameter was added.
+
         .. versionadded:: 2.0
         """
         filename = os.path.join(self.root_path, filename)
 
         try:
-            with open(filename) as f:
+            with open(filename, "r" if text else "rb") as f:
                 obj = load(f)
         except OSError as e:
             if silent and e.errno in (errno.ENOENT, errno.EISDIR):

```

