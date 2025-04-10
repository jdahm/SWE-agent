# TRAJECTORY ANALYSIS

## Instance ID: psf__requests-2317

## Problem Statement
```
method = builtin_str(method) problem
In requests/sessions.py is a command:

method = builtin_str(method)
Converts method from
b’GET’
to
"b'GET’"

Which is the literal string, no longer a binary string.  When requests tries to use the method "b'GET’”, it gets a 404 Not Found response.

I am using python3.4 and python-neutronclient (2.3.9) with requests (2.4.3).  neutronclient is broken because it uses this "args = utils.safe_encode_list(args)" command which converts all the values to binary string, including method.

I'm not sure if this is a bug with neutronclient or a bug with requests, but I'm starting here.  Seems if requests handled the method value being a binary string, we wouldn't have any problem.

Also, I tried in python2.6 and this bug doesn't exist there. Some difference between 2.6 and 3.4 makes this not work right.


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
str_replace_editor view /testbed
```

### OBSERVATION
```
Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/build
/testbed/build/bdist.linux-x86_64
/testbed/build/lib
/testbed/HISTORY.rst
/testbed/setup.cfg
/testbed/README.rst
/testbed/LICENSE
/testbed/requirements.txt
/testbed/docs
/testbed/docs/_templates
/testbed/docs/community
/testbed/docs/_static
/testbed/docs/requirements.txt
/testbed/docs/index.rst
/testbed/docs/make.bat
/testbed/docs/_themes
/testbed/docs/Makefile
/testbed/docs/dev
/testbed/docs/MANIFEST.in
/testbed/docs/conf.py
/testbed/docs/api.rst
/testbed/docs/user
/testbed/requests.egg-info
/testbed/requests.egg-info/not-zip-safe
/testbed/requests.egg-info/requires.txt
/testbed/requests.egg-info/SOURCES.txt
/testbed/requests.egg-info/PKG-INFO
/testbed/requests.egg-info/top_level.txt
/testbed/requests.egg-info/dependency_links.txt
/testbed/ext
/testbed/ext/requests-logo.svg
/testbed/ext/requests-logo.ai
/testbed/NOTICE
/testbed/Makefile
/testbed/MANIFEST.in
/testbed/setup.py
/testbed/test_requests.py
/testbed/requests
/testbed/requests/compat.py
/testbed/requests/auth.py
/testbed/requests/models.py
/testbed/requests/__init__.py
/testbed/requests/status_codes.py
/testbed/requests/packages
/testbed/requests/certs.py
/testbed/requests/adapters.py
/testbed/requests/structures.py
/testbed/requests/cookies.py
/testbed/requests/api.py
/testbed/requests/hooks.py
/testbed/requests/sessions.py
/testbed/requests/exceptions.py
/testbed/requests/__pycache__
/testbed/requests/utils.py
/testbed/requests/cacert.pem
/testbed/AUTHORS.rst
```

---

## STEP 2

### RESPONSE
```
According to the PR description, the issue is in the `requests/sessions.py` file, where there's a line `method = builtin_str(method)` that's causing problems. Let's examine this file first:
```

### ACTION
```
str_replace_editor view /testbed/requests/sessions.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # -*- coding: utf-8 -*-
     2 
     3 """
     4 requests.session
     5 ~~~~~~~~~~~~~~~~
     6 
     7 This module provides a Session object to manage and persist settings across
     8 requests (cookies, auth, proxies).
     9 
    10 """
    11 import os
    12 from collections import Mapping
    13 from datetime import datetime
    14 
    15 from .auth import _basic_auth_str
    16 from .compat import cookielib, OrderedDict, urljoin, urlparse, builtin_str
    17 from .cookies import (
    18     cookiejar_from_dict, extract_cookies_to_jar, RequestsCookieJar, merge_cookies)
    19 from .models import Request, PreparedRequest, DEFAULT_REDIRECT_LIMIT
    20 from .hooks import default_hooks, dispatch_hook
    21 from .utils import to_key_val_list, default_headers, to_native_string
    22 from .exceptions import (
    23     TooManyRedirects, InvalidSchema, ChunkedEncodingError, ContentDecodingError)
    24 from .structures import CaseInsensitiveDict
    25 
    26 from .adapters import HTTPAdapter
    27 
    28 from .utils import (
    29     requote_uri, get_environ_proxies, get_netrc_auth, should_bypass_proxies,
    30     get_auth_from_url
    31 )
    32 
    33 from .status_codes import codes
    34 
    35 # formerly defined here, reexposed here for backward compatibility
    36 from .models import REDIRECT_STATI
    37 
    38 
    39 def merge_setting(request_setting, session_setting, dict_class=OrderedDict):
    40 ... eliding lines 40-69 ...
    70 
    71 
    72 def merge_hooks(request_hooks, session_hooks, dict_class=OrderedDict):
    73 ... eliding lines 73-85 ...
    86 
    87 
    88 class SessionRedirectMixin(object):
    89     def resolve_redirects(self, resp, req, stream=False, timeout=None,
    90                           verify=True, cert=None, proxies=None):
    91 ... eliding lines 91-195 ...
   196 
   197     def rebuild_auth(self, prepared_request, response):
   198 ... eliding lines 198-220 ...
   221 
   222     def rebuild_proxies(self, prepared_request, proxies):
   223 ... eliding lines 223-257 ...
   258 
   259 
   260 class Session(SessionRedirectMixin):
   261     """A Requests session.
   262 
   263     Provides cookie persistence, connection-pooling, and configuration.
   264 
   265     Basic Usage::
   266 
   267       >>> import requests
   268       >>> s = requests.Session()
   269       >>> s.get('http://httpbin.org/get')
   270       200
   271     """
   272 
   273     __attrs__ = [
   274         'headers', 'cookies', 'auth', 'proxies', 'hooks', 'params', 'verify',
   275         'cert', 'prefetch', 'adapters', 'stream', 'trust_env',
   276         'max_redirects', 'redirect_cache'
   277     ]
   278 
   279     def __init__(self):
   280 
   281         #: A case-insensitive dictionary of headers to be sent on each
   282         #: :class:`Request <Request>` sent from this
   283         #: :class:`Session <Session>`.
   284 ... eliding lines 284-330 ...
   331 
   332     def __enter__(self):
   333         return self
   334 
   335     def __exit__(self, *args):
   336         self.close()
   337 
   338     def prepare_request(self, request):
   339 ... eliding lines 339-376 ...
   377 
   378     def request(self, method, url,
   379         params=None,
   380         data=None,
   381         headers=None,
   382         cookies=None,
   383         files=None,
   384         auth=None,
   385         timeout=None,
   386         allow_redirects=True,
   387         proxies=None,
   388         hooks=None,
   389         stream=None,
   390         verify=None,
   391         cert=None,
   392         json=None):
   393 ... eliding lines 393-459 ...
   460 
   461     def get(self, url, **kwargs):
   462 ... eliding lines 462-469 ...
   470 
   471     def options(self, url, **kwargs):
   472 ... eliding lines 472-479 ...
   480 
   481     def head(self, url, **kwargs):
   482 ... eliding lines 482-489 ...
   490 
   491     def post(self, url, data=None, json=None, **kwargs):
   492 ... eliding lines 492-500 ...
   501 
   502     def put(self, url, data=None, **kwargs):
   503 ... eliding lines 503-510 ...
   511 
   512     def patch(self, url, data=None, **kwargs):
   513 ... eliding lines 513-520 ...
   521 
   522     def delete(self, url, **kwargs):
   523 ... eliding lines 523-529 ...
   530 
   531     def send(self, request, **kwargs):
   532 ... eliding lines 532-608 ...
   609 
   610     def merge_environment_settings(self, url, proxies, stream, verify, cert):
   611 ... eliding lines 611-632 ...
   633 
   634     def get_adapter(self, url):
   635 ... eliding lines 635-642 ...
   643 
   644     def close(self):
   645         """Closes all adapters and as such the session"""
   646         for v in self.adapters.values():
   647             v.close()
   648 
   649     def mount(self, prefix, adapter):
   650 ... eliding lines 650-658 ...
   659 
   660     def __getstate__(self):
   661         return dict((attr, getattr(self, attr, None)) for attr in self.__attrs__)
   662 
   663     def __setstate__(self, state):
   664         for attr, value in state.items():
   665             setattr(self, attr, value)
   666 
   667 
   668 def session():
   669     """Returns a :class:`Session` for context-management."""
   670 
   671     return Session()
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the `request` method in the `Session` class, as that's likely where the issue is occurring:
```

### ACTION
```
str_replace_editor view /testbed/requests/sessions.py --view_range 378 459
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/requests/sessions.py:
   378	    def request(self, method, url,
   379	        params=None,
   380	        data=None,
   381	        headers=None,
   382	        cookies=None,
   383	        files=None,
   384	        auth=None,
   385	        timeout=None,
   386	        allow_redirects=True,
   387	        proxies=None,
   388	        hooks=None,
   389	        stream=None,
   390	        verify=None,
   391	        cert=None,
   392	        json=None):
   393	        """Constructs a :class:`Request <Request>`, prepares it and sends it.
   394	        Returns :class:`Response <Response>` object.
   395	
   396	        :param method: method for the new :class:`Request` object.
   397	        :param url: URL for the new :class:`Request` object.
   398	        :param params: (optional) Dictionary or bytes to be sent in the query
   399	            string for the :class:`Request`.
   400	        :param data: (optional) Dictionary or bytes to send in the body of the
   401	            :class:`Request`.
   402	        :param json: (optional) json to send in the body of the
   403	            :class:`Request`.
   404	        :param headers: (optional) Dictionary of HTTP Headers to send with the
   405	            :class:`Request`.
   406	        :param cookies: (optional) Dict or CookieJar object to send with the
   407	            :class:`Request`.
   408	        :param files: (optional) Dictionary of ``'filename': file-like-objects``
   409	            for multipart encoding upload.
   410	        :param auth: (optional) Auth tuple or callable to enable
   411	            Basic/Digest/Custom HTTP Auth.
   412	        :param timeout: (optional) How long to wait for the server to send
   413	            data before giving up, as a float, or a (`connect timeout, read
   414	            timeout <user/advanced.html#timeouts>`_) tuple.
   415	        :type timeout: float or tuple
   416	        :param allow_redirects: (optional) Set to True by default.
   417	        :type allow_redirects: bool
   418	        :param proxies: (optional) Dictionary mapping protocol to the URL of
   419	            the proxy.
   420	        :param stream: (optional) whether to immediately download the response
   421	            content. Defaults to ``False``.
   422	        :param verify: (optional) if ``True``, the SSL cert will be verified.
   423	            A CA_BUNDLE path can also be provided.
   424	        :param cert: (optional) if String, path to ssl client cert file (.pem).
   425	            If Tuple, ('cert', 'key') pair.
   426	        """
   427	
   428	        method = builtin_str(method)
   429	
   430	        # Create the Request.
   431	        req = Request(
   432	            method = method.upper(),
   433	            url = url,
   434	            headers = headers,
   435	            files = files,
   436	            data = data or {},
   437	            json = json,
   438	            params = params or {},
   439	            auth = auth,
   440	            cookies = cookies,
   441	            hooks = hooks,
   442	        )
   443	        prep = self.prepare_request(req)
   444	
   445	        proxies = proxies or {}
   446	
   447	        settings = self.merge_environment_settings(
   448	            prep.url, proxies, stream, verify, cert
   449	        )
   450	
   451	        # Send the request.
   452	        send_kwargs = {
   453	            'timeout': timeout,
   454	            'allow_redirects': allow_redirects,
   455	        }
   456	        send_kwargs.update(settings)
   457	        resp = self.send(prep, **send_kwargs)
   458	
   459	        return resp
```

---

## STEP 4

### RESPONSE
```
Now I need to understand what `builtin_str` does. Let's check the compat.py file since it's imported from there:
```

### ACTION
```
str_replace_editor view /testbed/requests/compat.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/requests/compat.py:
     1	# -*- coding: utf-8 -*-
     2	
     3	"""
     4	pythoncompat
     5	"""
     6	
     7	from .packages import chardet
     8	
     9	import sys
    10	
    11	# -------
    12	# Pythons
    13	# -------
    14	
    15	# Syntax sugar.
    16	_ver = sys.version_info
    17	
    18	#: Python 2.x?
    19	is_py2 = (_ver[0] == 2)
    20	
    21	#: Python 3.x?
    22	is_py3 = (_ver[0] == 3)
    23	
    24	#: Python 3.0.x
    25	is_py30 = (is_py3 and _ver[1] == 0)
    26	
    27	#: Python 3.1.x
    28	is_py31 = (is_py3 and _ver[1] == 1)
    29	
    30	#: Python 3.2.x
    31	is_py32 = (is_py3 and _ver[1] == 2)
    32	
    33	#: Python 3.3.x
    34	is_py33 = (is_py3 and _ver[1] == 3)
    35	
    36	#: Python 3.4.x
    37	is_py34 = (is_py3 and _ver[1] == 4)
    38	
    39	#: Python 2.7.x
    40	is_py27 = (is_py2 and _ver[1] == 7)
    41	
    42	#: Python 2.6.x
    43	is_py26 = (is_py2 and _ver[1] == 6)
    44	
    45	#: Python 2.5.x
    46	is_py25 = (is_py2 and _ver[1] == 5)
    47	
    48	#: Python 2.4.x
    49	is_py24 = (is_py2 and _ver[1] == 4)   # I'm assuming this is not by choice.
    50	
    51	
    52	# ---------
    53	# Platforms
    54	# ---------
    55	
    56	
    57	# Syntax sugar.
    58	_ver = sys.version.lower()
    59	
    60	is_pypy = ('pypy' in _ver)
    61	is_jython = ('jython' in _ver)
    62	is_ironpython = ('iron' in _ver)
    63	
    64	# Assume CPython, if nothing else.
    65	is_cpython = not any((is_pypy, is_jython, is_ironpython))
    66	
    67	# Windows-based system.
    68	is_windows = 'win32' in str(sys.platform).lower()
    69	
    70	# Standard Linux 2+ system.
    71	is_linux = ('linux' in str(sys.platform).lower())
    72	is_osx = ('darwin' in str(sys.platform).lower())
    73	is_hpux = ('hpux' in str(sys.platform).lower())   # Complete guess.
    74	is_solaris = ('solar==' in str(sys.platform).lower())   # Complete guess.
    75	
    76	try:
    77	    import simplejson as json
    78	except (ImportError, SyntaxError):
    79	    # simplejson does not support Python 3.2, it thows a SyntaxError
    80	    # because of u'...' Unicode literals.
    81	    import json
    82	
    83	# ---------
    84	# Specifics
    85	# ---------
    86	
    87	if is_py2:
    88	    from urllib import quote, unquote, quote_plus, unquote_plus, urlencode, getproxies, proxy_bypass
    89	    from urlparse import urlparse, urlunparse, urljoin, urlsplit, urldefrag
    90	    from urllib2 import parse_http_list
    91	    import cookielib
    92	    from Cookie import Morsel
    93	    from StringIO import StringIO
    94	    from .packages.urllib3.packages.ordered_dict import OrderedDict
    95	
    96	    builtin_str = str
    97	    bytes = str
    98	    str = unicode
    99	    basestring = basestring
   100	    numeric_types = (int, long, float)
   101	
   102	
   103	elif is_py3:
   104	    from urllib.parse import urlparse, urlunparse, urljoin, urlsplit, urlencode, quote, unquote, quote_plus, unquote_plus, urldefrag
   105	    from urllib.request import parse_http_list, getproxies, proxy_bypass
   106	    from http import cookiejar as cookielib
   107	    from http.cookies import Morsel
   108	    from io import StringIO
   109	    from collections import OrderedDict
   110	
   111	    builtin_str = str
   112	    str = str
   113	    bytes = bytes
   114	    basestring = (str, bytes)
   115	    numeric_types = (int, float)
   116
```

---

## STEP 5

### RESPONSE
```
Now let's look at the `utils.py` file to understand the `to_native_string` function that might be relevant:
```

### ACTION
```
str_replace_editor view /testbed/requests/utils.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 # -*- coding: utf-8 -*-
     2 
     3 """
     4 requests.utils
     5 ~~~~~~~~~~~~~~
     6 
     7 This module provides utility functions that are used within Requests
     8 that are also useful for external consumption.
     9 
    10 """
    11 
    12 import cgi
    13 import codecs
    14 import collections
    15 import io
    16 import os
    17 import platform
    18 import re
    19 import sys
    20 import socket
    21 import struct
    22 
    23 from . import __version__
    24 from . import certs
    25 from .compat import parse_http_list as _parse_list_header
    26 from .compat import (quote, urlparse, bytes, str, OrderedDict, unquote, is_py2,
    27                      builtin_str, getproxies, proxy_bypass, urlunparse)
    28 from .cookies import RequestsCookieJar, cookiejar_from_dict
    29 from .structures import CaseInsensitiveDict
    30 from .exceptions import InvalidURL
    31 
    32 _hush_pyflakes = (RequestsCookieJar,)
    33 
    34 NETRC_FILES = ('.netrc', '_netrc')
    35 
    36 DEFAULT_CA_BUNDLE_PATH = certs.where()
    37 
    38 
    39 def dict_to_sequence(d):
    40 ... eliding lines 40-45 ...
    46 
    47 
    48 def super_len(o):
    49 ... eliding lines 49-65 ...
    66 
    67 
    68 def get_netrc_auth(url):
    69 ... eliding lines 69-111 ...
   112 
   113 
   114 def guess_filename(obj):
   115     """Tries to guess the filename of the given object."""
   116     name = getattr(obj, 'name', None)
   117     if name and name[0] != '<' and name[-1] != '>':
   118         return os.path.basename(name)
   119 
   120 
   121 def from_key_val_list(value):
   122 ... eliding lines 122-141 ...
   142 
   143 
   144 def to_key_val_list(value):
   145 ... eliding lines 145-166 ...
   167 
   168 
   169 # From mitsuhiko/werkzeug (used with permission).
   170 def parse_list_header(value):
   171 ... eliding lines 171-197 ...
   198 
   199 
   200 # From mitsuhiko/werkzeug (used with permission).
   201 def parse_dict_header(value):
   202 ... eliding lines 202-231 ...
   232 
   233 
   234 # From mitsuhiko/werkzeug (used with permission).
   235 def unquote_header_value(value, is_filename=False):
   236 ... eliding lines 236-256 ...
   257 
   258 
   259 def dict_from_cookiejar(cj):
   260 ... eliding lines 260-270 ...
   271 
   272 
   273 def add_dict_to_cookiejar(cj, cookie_dict):
   274 ... eliding lines 274-282 ...
   283 
   284 
   285 def get_encodings_from_content(content):
   286 ... eliding lines 286-297 ...
   298 
   299 
   300 def get_encoding_from_headers(headers):
   301 ... eliding lines 301-317 ...
   318 
   319 
   320 def stream_decode_response_unicode(iterator, r):
   321 ... eliding lines 321-335 ...
   336 
   337 
   338 def iter_slices(string, slice_length):
   339     """Iterate over slices of a string."""
   340     pos = 0
   341     while pos < len(string):
   342         yield string[pos:pos + slice_length]
   343         pos += slice_length
   344 
   345 
   346 def get_unicode_from_response(r):
   347 ... eliding lines 347-373 ...
   374 
   375 
   376 # The unreserved URI characters (RFC 3986)
   377 UNRESERVED_SET = frozenset(
   378     "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
   379     + "0123456789-._~")
   380 
   381 
   382 def unquote_unreserved(uri):
   383 ... eliding lines 383-401 ...
   402 
   403 
   404 def requote_uri(uri):
   405 ... eliding lines 405-413 ...
   414 
   415 
   416 def address_in_network(ip, net):
   417 ... eliding lines 417-426 ...
   427 
   428 
   429 def dotted_netmask(mask):
   430 ... eliding lines 430-435 ...
   436 
   437 
   438 def is_ipv4_address(string_ip):
   439     try:
   440         socket.inet_aton(string_ip)
   441     except socket.error:
   442         return False
   443     return True
   444 
   445 
   446 def is_valid_cidr(string_network):
   447 ... eliding lines 447-463 ...
   464 
   465 
   466 def should_bypass_proxies(url):
   467 ... eliding lines 467-509 ...
   510 
   511 def get_environ_proxies(url):
   512     """Return a dict of environment proxies."""
   513     if should_bypass_proxies(url):
   514         return {}
   515     else:
   516         return getproxies()
   517 
   518 
   519 def default_user_agent(name="python-requests"):
   520 ... eliding lines 520-547 ...
   548 
   549 
   550 def default_headers():
   551 ... eliding lines 551-556 ...
   557 
   558 
   559 def parse_header_links(value):
   560 ... eliding lines 560-590 ...
   591 
   592 
   593 # Null bytes; no need to recreate these on each call to guess_json_utf
   594 _null = '\x00'.encode('ascii')  # encoding to ASCII for Python 3
   595 _null2 = _null * 2
   596 _null3 = _null * 3
   597 
   598 
   599 def guess_json_utf(data):
   600     # JSON always starts with two ASCII characters, so detection is as
   601     # easy as counting the nulls and from their location and count
   602     # determine the encoding. Also detect a BOM, if present.
   603 ... eliding lines 603-625 ...
   626 
   627 
   628 def prepend_scheme_if_needed(url, new_scheme):
   629 ... eliding lines 629-639 ...
   640 
   641 
   642 def get_auth_from_url(url):
   643 ... eliding lines 643-652 ...
   653 
   654 
   655 def to_native_string(string, encoding='ascii'):
   656 ... eliding lines 656-671 ...
   672 
   673 
   674 def urldefragauth(url):
   675 ... eliding lines 675-686 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 6

### RESPONSE
```
Let's look at the `to_native_string` function in utils.py:
```

### ACTION
```
str_replace_editor view /testbed/requests/utils.py --view_range 655 671
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/requests/utils.py:
   655	def to_native_string(string, encoding='ascii'):
   656	    """
   657	    Given a string object, regardless of type, returns a representation of that
   658	    string in the native string type, encoding and decoding where necessary.
   659	    This assumes ASCII unless told otherwise.
   660	    """
   661	    out = None
   662	
   663	    if isinstance(string, builtin_str):
   664	        out = string
   665	    else:
   666	        if is_py2:
   667	            out = string.encode(encoding)
   668	        else:
   669	            out = string.decode(encoding)
   670	
   671	    return out
```

---

## STEP 7

### RESPONSE
```
Based on the PR description and the code I've examined, I've identified the issue. In the `sessions.py` file, line 428, there's a call to `builtin_str(method)` which is causing the problem. 

The issue is that when a binary string like `b'GET'` is passed to `builtin_str` in Python 3, it converts it to the string representation of the binary string, which is `"b'GET'"` (including the quotes and prefix). This is not a valid HTTP method and causes 404 errors.

Instead of using `builtin_str`, the code should use `to_native_string` which properly handles the conversion between binary strings and native strings in both Python 2 and Python 3.

The necessary change would be to modify line 428 in `/testbed/requests/sessions.py` from:
```python
method = builtin_str(method)
```

to:
```python
method = to_native_string(method)
```

This would properly handle binary strings like `b'GET'` in Python 3.4, converting them to native strings like `'GET'` instead of the string representation `"b'GET'"`.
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
diff --git a/requests/sessions.py b/requests/sessions.py
--- a/requests/sessions.py
+++ b/requests/sessions.py
@@ -13,7 +13,7 @@
 from datetime import datetime
 
 from .auth import _basic_auth_str
-from .compat import cookielib, OrderedDict, urljoin, urlparse, builtin_str
+from .compat import cookielib, OrderedDict, urljoin, urlparse
 from .cookies import (
     cookiejar_from_dict, extract_cookies_to_jar, RequestsCookieJar, merge_cookies)
 from .models import Request, PreparedRequest, DEFAULT_REDIRECT_LIMIT
@@ -425,7 +425,7 @@ def request(self, method, url,
             If Tuple, ('cert', 'key') pair.
         """
 
-        method = builtin_str(method)
+        method = to_native_string(method)
 
         # Create the Request.
         req = Request(

```

