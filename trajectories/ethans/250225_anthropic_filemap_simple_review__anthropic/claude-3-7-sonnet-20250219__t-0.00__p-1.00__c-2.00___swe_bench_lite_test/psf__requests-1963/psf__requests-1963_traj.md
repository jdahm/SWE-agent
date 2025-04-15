# TRAJECTORY ANALYSIS

## Instance ID: psf__requests-1963

## Problem Statement
```
`Session.resolve_redirects` copies the original request for all subsequent requests, can cause incorrect method selection
Consider the following redirection chain:

```
POST /do_something HTTP/1.1
Host: server.example.com
...

HTTP/1.1 303 See Other
Location: /new_thing_1513

GET /new_thing_1513
Host: server.example.com
...

HTTP/1.1 307 Temporary Redirect
Location: //failover.example.com/new_thing_1513
```

The intermediate 303 See Other has caused the POST to be converted to
a GET.  The subsequent 307 should preserve the GET.  However, because
`Session.resolve_redirects` starts each iteration by copying the _original_
request object, Requests will issue a POST!


```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue described in the PR description. Let's start by exploring the repository structure to find the relevant code.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
/testbed/build/lib/requests/__init__.py
/testbed/build/lib/requests/adapters.py
/testbed/build/lib/requests/api.py
/testbed/build/lib/requests/auth.py
/testbed/build/lib/requests/certs.py
/testbed/build/lib/requests/compat.py
/testbed/build/lib/requests/cookies.py
/testbed/build/lib/requests/exceptions.py
/testbed/build/lib/requests/hooks.py
/testbed/build/lib/requests/models.py
/testbed/build/lib/requests/packages/__init__.py
/testbed/build/lib/requests/packages/chardet/__init__.py
/testbed/build/lib/requests/packages/chardet/big5freq.py
/testbed/build/lib/requests/packages/chardet/big5prober.py
/testbed/build/lib/requests/packages/chardet/chardetect.py
/testbed/build/lib/requests/packages/chardet/chardistribution.py
/testbed/build/lib/requests/packages/chardet/charsetgroupprober.py
/testbed/build/lib/requests/packages/chardet/charsetprober.py
/testbed/build/lib/requests/packages/chardet/codingstatemachine.py
/testbed/build/lib/requests/packages/chardet/compat.py
/testbed/build/lib/requests/packages/chardet/constants.py
/testbed/build/lib/requests/packages/chardet/cp949prober.py
/testbed/build/lib/requests/packages/chardet/escprober.py
/testbed/build/lib/requests/packages/chardet/escsm.py
/testbed/build/lib/requests/packages/chardet/eucjpprober.py
/testbed/build/lib/requests/packages/chardet/euckrfreq.py
/testbed/build/lib/requests/packages/chardet/euckrprober.py
/testbed/build/lib/requests/packages/chardet/euctwfreq.py
/testbed/build/lib/requests/packages/chardet/euctwprober.py
/testbed/build/lib/requests/packages/chardet/gb2312freq.py
/testbed/build/lib/requests/packages/chardet/gb2312prober.py
/testbed/build/lib/requests/packages/chardet/hebrewprober.py
/testbed/build/lib/requests/packages/chardet/jisfreq.py
/testbed/build/lib/requests/packages/chardet/jpcntx.py
/testbed/build/lib/requests/packages/chardet/langbulgarianmodel.py
/testbed/build/lib/requests/packages/chardet/langcyrillicmodel.py
/testbed/build/lib/requests/packages/chardet/langgreekmodel.py
/testbed/build/lib/requests/packages/chardet/langhebrewmodel.py
/testbed/build/lib/requests/packages/chardet/langhungarianmodel.py
/testbed/build/lib/requests/packages/chardet/langthaimodel.py
/testbed/build/lib/requests/packages/chardet/latin1prober.py
/testbed/build/lib/requests/packages/chardet/mbcharsetprober.py
/testbed/build/lib/requests/packages/chardet/mbcsgroupprober.py
/testbed/build/lib/requests/packages/chardet/mbcssm.py
/testbed/build/lib/requests/packages/chardet/sbcharsetprober.py
/testbed/build/lib/requests/packages/chardet/sbcsgroupprober.py
/testbed/build/lib/requests/packages/chardet/sjisprober.py
/testbed/build/lib/requests/packages/chardet/universaldetector.py
/testbed/build/lib/requests/packages/chardet/utf8prober.py
/testbed/build/lib/requests/packages/urllib3/__init__.py
/testbed/build/lib/requests/packages/urllib3/_collections.py
/testbed/build/lib/requests/packages/urllib3/connection.py
/testbed/build/lib/requests/packages/urllib3/connectionpool.py
/testbed/build/lib/requests/packages/urllib3/contrib/__init__.py
/testbed/build/lib/requests/packages/urllib3/contrib/ntlmpool.py
/testbed/build/lib/requests/packages/urllib3/contrib/pyopenssl.py
/testbed/build/lib/requests/packages/urllib3/exceptions.py
/testbed/build/lib/requests/packages/urllib3/fields.py
/testbed/build/lib/requests/packages/urllib3/filepost.py
/testbed/build/lib/requests/packages/urllib3/packages/__init__.py
/testbed/build/lib/requests/packages/urllib3/packages/ordered_dict.py
/testbed/build/lib/requests/packages/urllib3/packages/six.py
/testbed/build/lib/requests/packages/urllib3/packages/ssl_match_hostname/__init__.py
/testbed/build/lib/requests/packages/urllib3/packages/ssl_match_hostname/_implementation.py
/testbed/build/lib/requests/packages/urllib3/poolmanager.py
/testbed/build/lib/requests/packages/urllib3/request.py
/testbed/build/lib/requests/packages/urllib3/response.py
/testbed/build/lib/requests/packages/urllib3/util.py
/testbed/build/lib/requests/sessions.py
/testbed/build/lib/requests/status_codes.py
/testbed/build/lib/requests/structures.py
/testbed/build/lib/requests/utils.py
/testbed/docs/_themes/flask_theme_support.py
/testbed/docs/conf.py
/testbed/requests/__init__.py
/testbed/requests/adapters.py
/testbed/requests/api.py
/testbed/requests/auth.py
/testbed/requests/certs.py
/testbed/requests/compat.py
/testbed/requests/cookies.py
/testbed/requests/exceptions.py
/testbed/requests/hooks.py
/testbed/requests/models.py
/testbed/requests/packages/__init__.py
/testbed/requests/packages/chardet/__init__.py
/testbed/requests/packages/chardet/big5freq.py
/testbed/requests/packages/chardet/big5prober.py
/testbed/requests/packages/chardet/chardetect.py
/testbed/requests/packages/chardet/chardistribution.py
/testbed/requests/packages/chardet/charsetgroupprober.py
/testbed/requests/packages/chardet/charsetprober.py
/testbed/requests/packages/chardet/codingstatemachine.py
/testbed/requests/packages/chardet/compat.py
/testbed/requests/packages/chardet/constants.py
/testbed/requests/packages/chardet/cp949prober.py
/testbed/requests/packages/chardet/escprober.py
/testbed/requests/packages/chardet/escsm.py
/testbed/requests/packages/chardet/eucjpprober.py
/testbed/requests/packages/chardet/euckrfreq.py
/testbed/requests/packages/chardet/euckrprober.py
/testbed/requests/packages/chardet/euctwfreq.py
/testbed/requests/packages/chardet/euctwprober.py
/testbed/requests/packages/chardet/gb2312freq.py
/testbed/requests/packages/chardet/gb2312prober.py
/testbed/requests/packages/chardet/hebrewprober.py
/testbed/requests/packages/chardet/jisfreq.py
/testbed/requests/packages/chardet/jpcntx.py
/testbed/requests/packages/chardet/langbulgarianmodel.py
/testbed/requests/packages/chardet/langcyrillicmodel.py
/testbed/requests/packages/chardet/langgreekmodel.py
/testbed/requests/packages/chardet/langhebrewmodel.py
/testbed/requests/packages/chardet/langhungarianmodel.py
/testbed/requests/packages/chardet/langthaimodel.py
/testbed/requests/packages/chardet/latin1prober.py
/testbed/requests/packages/chardet/mbcharsetprober.py
/testbed/requests/packages/chardet/mbcsgroupprober.py
/testbed/requests/packages/chardet/mbcssm.py
/testbed/requests/packages/chardet/sbcharsetprober.py
/testbed/requests/packages/chardet/sbcsgroupprober.py
/testbed/requests/packages/chardet/sjisprober.py
/testbed/requests/packages/chardet/universaldetector.py
/testbed/requests/packages/chardet/utf8prober.py
/testbed/requests/packages/urllib3/__init__.py
/testbed/requests/packages/urllib3/_collections.py
/testbed/requests/packages/urllib3/connection.py
/testbed/requests/packages/urllib3/connectionpool.py
/testbed/requests/packages/urllib3/contrib/__init__.py
/testbed/requests/packages/urllib3/contrib/ntlmpool.py
/testbed/requests/packages/urllib3/contrib/pyopenssl.py
/testbed/requests/packages/urllib3/exceptions.py
/testbed/requests/packages/urllib3/fields.py
/testbed/requests/packages/urllib3/filepost.py
/testbed/requests/packages/urllib3/packages/__init__.py
/testbed/requests/packages/urllib3/packages/ordered_dict.py
/testbed/requests/packages/urllib3/packages/six.py
/testbed/requests/packages/urllib3/packages/ssl_match_hostname/__init__.py
/testbed/requests/packages/urllib3/packages/ssl_match_hostname/_implementation.py
/testbed/requests/packages/urllib3/poolmanager.py
/testbed/requests/packages/urllib3/request.py
/testbed/requests/packages/urllib3/response.py
/testbed/requests/packages/urllib3/util.py
/testbed/requests/sessions.py
/testbed/requests/status_codes.py
/testbed/requests/structures.py
/testbed/requests/utils.py
/testbed/setup.py
/testbed/test_requests.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to look at the `Session.resolve_redirects` method in the `sessions.py` file. Let's examine this file first:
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
    15 from .compat import cookielib, OrderedDict, urljoin, urlparse, builtin_str
    16 from .cookies import (
    17     cookiejar_from_dict, extract_cookies_to_jar, RequestsCookieJar, merge_cookies)
    18 from .models import Request, PreparedRequest, DEFAULT_REDIRECT_LIMIT
    19 from .hooks import default_hooks, dispatch_hook
    20 from .utils import to_key_val_list, default_headers, to_native_string
    21 from .exceptions import TooManyRedirects, InvalidSchema
    22 from .structures import CaseInsensitiveDict
    23 
    24 from .adapters import HTTPAdapter
    25 
    26 from .utils import requote_uri, get_environ_proxies, get_netrc_auth
    27 
    28 from .status_codes import codes
    29 
    30 # formerly defined here, reexposed here for backward compatibility
    31 from .models import REDIRECT_STATI
    32 
    33 
    34 def merge_setting(request_setting, session_setting, dict_class=OrderedDict):
    35 ... eliding lines 35-64 ...
    65 
    66 
    67 def merge_hooks(request_hooks, session_hooks, dict_class=OrderedDict):
    68 ... eliding lines 68-80 ...
    81 
    82 
    83 class SessionRedirectMixin(object):
    84     def resolve_redirects(self, resp, req, stream=False, timeout=None,
    85                           verify=True, cert=None, proxies=None):
    86 ... eliding lines 86-184 ...
   185 
   186 
   187 class Session(SessionRedirectMixin):
   188     """A Requests session.
   189 
   190     Provides cookie persistence, connection-pooling, and configuration.
   191 
   192     Basic Usage::
   193 
   194       >>> import requests
   195       >>> s = requests.Session()
   196       >>> s.get('http://httpbin.org/get')
   197       200
   198     """
   199 
   200     __attrs__ = [
   201         'headers', 'cookies', 'auth', 'timeout', 'proxies', 'hooks',
   202         'params', 'verify', 'cert', 'prefetch', 'adapters', 'stream',
   203         'trust_env', 'max_redirects']
   204 
   205     def __init__(self):
   206 
   207         #: A case-insensitive dictionary of headers to be sent on each
   208         #: :class:`Request <Request>` sent from this
   209         #: :class:`Session <Session>`.
   210 ... eliding lines 210-254 ...
   255 
   256     def __enter__(self):
   257         return self
   258 
   259     def __exit__(self, *args):
   260         self.close()
   261 
   262     def prepare_request(self, request):
   263 ... eliding lines 263-299 ...
   300 
   301     def request(self, method, url,
   302         params=None,
   303         data=None,
   304         headers=None,
   305         cookies=None,
   306         files=None,
   307         auth=None,
   308         timeout=None,
   309         allow_redirects=True,
   310         proxies=None,
   311         hooks=None,
   312         stream=None,
   313         verify=None,
   314         cert=None):
   315 ... eliding lines 315-395 ...
   396 
   397     def get(self, url, **kwargs):
   398 ... eliding lines 398-405 ...
   406 
   407     def options(self, url, **kwargs):
   408 ... eliding lines 408-415 ...
   416 
   417     def head(self, url, **kwargs):
   418 ... eliding lines 418-425 ...
   426 
   427     def post(self, url, data=None, **kwargs):
   428 ... eliding lines 428-435 ...
   436 
   437     def put(self, url, data=None, **kwargs):
   438 ... eliding lines 438-445 ...
   446 
   447     def patch(self, url, data=None, **kwargs):
   448 ... eliding lines 448-455 ...
   456 
   457     def delete(self, url, **kwargs):
   458 ... eliding lines 458-464 ...
   465 
   466     def send(self, request, **kwargs):
   467 ... eliding lines 467-532 ...
   533 
   534     def get_adapter(self, url):
   535 ... eliding lines 535-542 ...
   543 
   544     def close(self):
   545         """Closes all adapters and as such the session"""
   546         for v in self.adapters.values():
   547             v.close()
   548 
   549     def mount(self, prefix, adapter):
   550 ... eliding lines 550-558 ...
   559 
   560     def __getstate__(self):
   561         return dict((attr, getattr(self, attr, None)) for attr in self.__attrs__)
   562 
   563     def __setstate__(self, state):
   564         for attr, value in state.items():
   565             setattr(self, attr, value)
   566 
   567 
   568 def session():
   569     """Returns a :class:`Session` for context-management."""
   570 
   571     return Session()
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the `resolve_redirects` method in the `SessionRedirectMixin` class, which is the method mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/requests/sessions.py  --view_range 83 184
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/requests/sessions.py:
    83	class SessionRedirectMixin(object):
    84	    def resolve_redirects(self, resp, req, stream=False, timeout=None,
    85	                          verify=True, cert=None, proxies=None):
    86	        """Receives a Response. Returns a generator of Responses."""
    87	
    88	        i = 0
    89	
    90	        while resp.is_redirect:
    91	            prepared_request = req.copy()
    92	
    93	            resp.content  # Consume socket so it can be released
    94	
    95	            if i >= self.max_redirects:
    96	                raise TooManyRedirects('Exceeded %s redirects.' % self.max_redirects)
    97	
    98	            # Release the connection back into the pool.
    99	            resp.close()
   100	
   101	            url = resp.headers['location']
   102	            method = req.method
   103	
   104	            # Handle redirection without scheme (see: RFC 1808 Section 4)
   105	            if url.startswith('//'):
   106	                parsed_rurl = urlparse(resp.url)
   107	                url = '%s:%s' % (parsed_rurl.scheme, url)
   108	
   109	            # The scheme should be lower case...
   110	            parsed = urlparse(url)
   111	            url = parsed.geturl()
   112	
   113	            # Facilitate non-RFC2616-compliant 'location' headers
   114	            # (e.g. '/path/to/resource' instead of 'http://domain.tld/path/to/resource')
   115	            # Compliant with RFC3986, we percent encode the url.
   116	            if not urlparse(url).netloc:
   117	                url = urljoin(resp.url, requote_uri(url))
   118	            else:
   119	                url = requote_uri(url)
   120	
   121	            prepared_request.url = to_native_string(url)
   122	
   123	            # http://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html#sec10.3.4
   124	            if (resp.status_code == codes.see_other and
   125	                    method != 'HEAD'):
   126	                method = 'GET'
   127	
   128	            # Do what the browsers do, despite standards...
   129	            # First, turn 302s into GETs.
   130	            if resp.status_code == codes.found and method != 'HEAD':
   131	                method = 'GET'
   132	
   133	            # Second, if a POST is responded to with a 301, turn it into a GET.
   134	            # This bizarre behaviour is explained in Issue 1704.
   135	            if resp.status_code == codes.moved and method == 'POST':
   136	                method = 'GET'
   137	
   138	            prepared_request.method = method
   139	
   140	            # https://github.com/kennethreitz/requests/issues/1084
   141	            if resp.status_code not in (codes.temporary, codes.resume):
   142	                if 'Content-Length' in prepared_request.headers:
   143	                    del prepared_request.headers['Content-Length']
   144	
   145	                prepared_request.body = None
   146	
   147	            headers = prepared_request.headers
   148	            try:
   149	                del headers['Cookie']
   150	            except KeyError:
   151	                pass
   152	
   153	            extract_cookies_to_jar(prepared_request._cookies, prepared_request, resp.raw)
   154	            prepared_request._cookies.update(self.cookies)
   155	            prepared_request.prepare_cookies(prepared_request._cookies)
   156	
   157	            if 'Authorization' in headers:
   158	                # If we get redirected to a new host, we should strip out any
   159	                # authentication headers.
   160	                original_parsed = urlparse(resp.request.url)
   161	                redirect_parsed = urlparse(url)
   162	
   163	                if (original_parsed.hostname != redirect_parsed.hostname):
   164	                    del headers['Authorization']
   165	
   166	            # .netrc might have more auth for us.
   167	            new_auth = get_netrc_auth(url) if self.trust_env else None
   168	            if new_auth is not None:
   169	                prepared_request.prepare_auth(new_auth)
   170	
   171	            resp = self.send(
   172	                prepared_request,
   173	                stream=stream,
   174	                timeout=timeout,
   175	                verify=verify,
   176	                cert=cert,
   177	                proxies=proxies,
   178	                allow_redirects=False,
   179	            )
   180	
   181	            extract_cookies_to_jar(self.cookies, prepared_request, resp.raw)
   182	
   183	            i += 1
   184	            yield resp
```

---

## STEP 4

### RESPONSE
```
Now I understand the issue. In the `resolve_redirects` method, line 91 shows:

```python
prepared_request = req.copy()
```

This is copying the original request (`req`) for each redirect, rather than using the most recent request with any method changes that might have occurred due to previous redirects. This is why the method selection is incorrect in the scenario described in the PR.

Let's also look at the `REDIRECT_STATI` constant to understand the redirect status codes:
```

### ACTION
```
str_replace_editor view /testbed/requests/models.py  --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/requests/models.py:
     1	# -*- coding: utf-8 -*-
     2	
     3	"""
     4	requests.models
     5	~~~~~~~~~~~~~~~
     6	
     7	This module contains the primary objects that power Requests.
     8	"""
     9	
    10	import collections
    11	import datetime
    12	
    13	from io import BytesIO, UnsupportedOperation
    14	from .hooks import default_hooks
    15	from .structures import CaseInsensitiveDict
    16	
    17	from .auth import HTTPBasicAuth
    18	from .cookies import cookiejar_from_dict, get_cookie_header
    19	from .packages.urllib3.fields import RequestField
    20	from .packages.urllib3.filepost import encode_multipart_formdata
    21	from .packages.urllib3.util import parse_url
    22	from .packages.urllib3.exceptions import DecodeError
    23	from .exceptions import (
    24	    HTTPError, RequestException, MissingSchema, InvalidURL,
    25	    ChunkedEncodingError, ContentDecodingError)
    26	from .utils import (
    27	    guess_filename, get_auth_from_url, requote_uri,
    28	    stream_decode_response_unicode, to_key_val_list, parse_header_links,
    29	    iter_slices, guess_json_utf, super_len, to_native_string)
    30	from .compat import (
    31	    cookielib, urlunparse, urlsplit, urlencode, str, bytes, StringIO,
    32	    is_py2, chardet, json, builtin_str, basestring, IncompleteRead)
    33	from .status_codes import codes
    34	
    35	#: The set of HTTP status codes that indicate an automatically
    36	#: processable redirect.
    37	REDIRECT_STATI = (
    38	    codes.moved,  # 301
    39	    codes.found,  # 302
    40	    codes.other,  # 303
    41	    codes.temporary_moved,  # 307
    42	)
    43	DEFAULT_REDIRECT_LIMIT = 30
    44	CONTENT_CHUNK_SIZE = 10 * 1024
    45	ITER_CHUNK_SIZE = 512
    46	
    47	
    48	class RequestEncodingMixin(object):
    49	    @property
    50	    def path_url(self):
```

---

## STEP 5

### RESPONSE
```
Now let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text '#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with Session.resolve_redirects
"""

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.response import HTTPResponse
from requests.packages.urllib3.util.response import is_response_to_head
from io import BytesIO
import logging

# Enable logging to see what'"'"'s happening
logging.basicConfig(level=logging.DEBUG)

# Create a mock adapter to simulate the redirect chain
class MockAdapter(HTTPAdapter):
    def __init__(self):
        super(MockAdapter, self).__init__()
        self.request_count = 0
        
    def send(self, request, **kwargs):
        self.request_count += 1
        resp = requests.Response()
        resp.request = request
        
        # First request: POST to /do_something
        if self.request_count == 1:
            print(f"Request #{self.request_count}: {request.method} {request.url}")
            resp.status_code = 303  # See Other
            resp.headers['"'"'Location'"'"'] = '"'"'http://server.example.com/new_thing_1513'"'"'
            resp.url = '"'"'http://server.example.com/do_something'"'"'
            
            # Create a mock urllib3 response
            raw_response = HTTPResponse(
                body=BytesIO(b'"'"''"'"'),
                headers={'"'"'Location'"'"': '"'"'http://server.example.com/new_thing_1513'"'"'},
                status=303,
                version=11,
                reason='"'"'See Other'"'"',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        # Second request: should be GET to /new_thing_1513
        elif self.request_count == 2:
            print(f"Request #{self.request_count}: {request.method} {request.url}")
            resp.status_code = 307  # Temporary Redirect
            resp.headers['"'"'Location'"'"'] = '"'"'http://failover.example.com/new_thing_1513'"'"'
            resp.url = '"'"'http://server.example.com/new_thing_1513'"'"'
            
            # Create a mock urllib3 response
            raw_response = HTTPResponse(
                body=BytesIO(b'"'"''"'"'),
                headers={'"'"'Location'"'"': '"'"'http://failover.example.com/new_thing_1513'"'"'},
                status=307,
                version=11,
                reason='"'"'Temporary Redirect'"'"',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        # Third request: should be GET to failover.example.com/new_thing_1513
        else:
            print(f"Request #{self.request_count}: {request.method} {request.url}")
            resp.status_code = 200  # OK
            resp.url = '"'"'http://failover.example.com/new_thing_1513'"'"'
            
            # Create a mock urllib3 response
            raw_response = HTTPResponse(
                body=BytesIO(b'"'"'Success'"'"'),
                headers={},
                status=200,
                version=11,
                reason='"'"'OK'"'"',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        return resp

# Create a session and mount our mock adapter
session = requests.Session()
adapter = MockAdapter()
session.mount('"'"'http://'"'"', adapter)

# Make the initial POST request
print("Making initial POST request to http://server.example.com/do_something")
response = session.post('"'"'http://server.example.com/do_something'"'"', data={'"'"'key'"'"': '"'"'value'"'"'})

print(f"\nFinal response: {response.status_code}")
print(f"Total requests made: {adapter.request_count}")
print("\nIf the third request used POST instead of GET, then the bug is present.")'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 6

### RESPONSE
```
Now let's run the script to reproduce the issue:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "/testbed/reproduce_issue.py", line 11, in <module>
      from requests.packages.urllib3.util.response import is_response_to_head
  ModuleNotFoundError: No module named 'requests.packages.urllib3.util.response'; 'requests.packages.urllib3.util' is not a package
```

---

## STEP 7

### RESPONSE
```
Let me fix the script:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str '#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with Session.resolve_redirects
"""

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.response import HTTPResponse
from requests.packages.urllib3.util.response import is_response_to_head
from io import BytesIO
import logging' --new_str '#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to reproduce the issue with Session.resolve_redirects
"""

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.response import HTTPResponse
from io import BytesIO
import logging'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
     1	#!/usr/bin/env python
     2	# -*- coding: utf-8 -*-
     3	
     4	"""
     5	Script to reproduce the issue with Session.resolve_redirects
     6	"""
     7	
     8	import requests
     9	from requests.adapters import HTTPAdapter
    10	from requests.packages.urllib3.response import HTTPResponse
    11	from io import BytesIO
    12	import logging
    13	
    14	# Enable logging to see what's happening
    15	logging.basicConfig(level=logging.DEBUG)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 8

### RESPONSE
```
Let's run the script again:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Making initial POST request to http://server.example.com/do_something
Request #1: POST http://server.example.com/do_something
Request #2: GET http://server.example.com/new_thing_1513
Request #3: POST http://failover.example.com/new_thing_1513

Final response: 200
Total requests made: 3

If the third request used POST instead of GET, then the bug is present.
```

---

## STEP 9

### RESPONSE
```
Great! We've successfully reproduced the issue. As we can see, the third request is using POST instead of GET, which is incorrect. The 303 redirect correctly changed the method from POST to GET, but the subsequent 307 redirect incorrectly reverted back to POST because it's copying the original request.

Now let's fix the issue in the `resolve_redirects` method:
```

### ACTION
```
str_replace_editor str_replace /testbed/requests/sessions.py   --old_str '    def resolve_redirects(self, resp, req, stream=False, timeout=None,
                          verify=True, cert=None, proxies=None):
        """Receives a Response. Returns a generator of Responses."""

        i = 0

        while resp.is_redirect:
            prepared_request = req.copy()

            resp.content  # Consume socket so it can be released

            if i >= self.max_redirects:
                raise TooManyRedirects('"'"'Exceeded %s redirects.'"'"' % self.max_redirects)

            # Release the connection back into the pool.
            resp.close()

            url = resp.headers['"'"'location'"'"']
            method = req.method' --new_str '    def resolve_redirects(self, resp, req, stream=False, timeout=None,
                          verify=True, cert=None, proxies=None):
        """Receives a Response. Returns a generator of Responses."""

        i = 0
        # Store the original request for later use
        orig_req = req
        # Store the previous request method for redirect handling
        previous_method = req.method

        while resp.is_redirect:
            prepared_request = orig_req.copy()

            resp.content  # Consume socket so it can be released

            if i >= self.max_redirects:
                raise TooManyRedirects('"'"'Exceeded %s redirects.'"'"' % self.max_redirects)

            # Release the connection back into the pool.
            resp.close()

            url = resp.headers['"'"'location'"'"']
            method = previous_method'
```

### OBSERVATION
```
The file /testbed/requests/sessions.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/requests/sessions.py:
    79	
    80	    return merge_setting(request_hooks, session_hooks, dict_class)
    81	
    82	
    83	class SessionRedirectMixin(object):
    84	    def resolve_redirects(self, resp, req, stream=False, timeout=None,
    85	                          verify=True, cert=None, proxies=None):
    86	        """Receives a Response. Returns a generator of Responses."""
    87	
    88	        i = 0
    89	        # Store the original request for later use
    90	        orig_req = req
    91	        # Store the previous request method for redirect handling
    92	        previous_method = req.method
    93	
    94	        while resp.is_redirect:
    95	            prepared_request = orig_req.copy()
    96	
    97	            resp.content  # Consume socket so it can be released
    98	
    99	            if i >= self.max_redirects:
   100	                raise TooManyRedirects('Exceeded %s redirects.' % self.max_redirects)
   101	
   102	            # Release the connection back into the pool.
   103	            resp.close()
   104	
   105	            url = resp.headers['location']
   106	            method = previous_method
   107	
   108	            # Handle redirection without scheme (see: RFC 1808 Section 4)
   109	            if url.startswith('//'):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 10

### RESPONSE
```
Now we need to update the code to save the method after it's potentially changed due to redirect status codes:
```

### ACTION
```
str_replace_editor str_replace /testbed/requests/sessions.py   --old_str '            prepared_request.method = method

            # https://github.com/kennethreitz/requests/issues/1084
            if resp.status_code not in (codes.temporary, codes.resume):
                if '"'"'Content-Length'"'"' in prepared_request.headers:
                    del prepared_request.headers['"'"'Content-Length'"'"']

                prepared_request.body = None' --new_str '            prepared_request.method = method
            # Save the updated method for the next iteration
            previous_method = method

            # https://github.com/kennethreitz/requests/issues/1084
            if resp.status_code not in (codes.temporary, codes.resume):
                if '"'"'Content-Length'"'"' in prepared_request.headers:
                    del prepared_request.headers['"'"'Content-Length'"'"']

                prepared_request.body = None'
```

### OBSERVATION
```
The file /testbed/requests/sessions.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/requests/sessions.py:
   137	            # Second, if a POST is responded to with a 301, turn it into a GET.
   138	            # This bizarre behaviour is explained in Issue 1704.
   139	            if resp.status_code == codes.moved and method == 'POST':
   140	                method = 'GET'
   141	
   142	            prepared_request.method = method
   143	            # Save the updated method for the next iteration
   144	            previous_method = method
   145	
   146	            # https://github.com/kennethreitz/requests/issues/1084
   147	            if resp.status_code not in (codes.temporary, codes.resume):
   148	                if 'Content-Length' in prepared_request.headers:
   149	                    del prepared_request.headers['Content-Length']
   150	
   151	                prepared_request.body = None
   152	
   153	            headers = prepared_request.headers
   154	            try:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 11

### RESPONSE
```
Now let's run our script again to see if the issue is fixed:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Making initial POST request to http://server.example.com/do_something
Request #1: POST http://server.example.com/do_something
Request #2: GET http://server.example.com/new_thing_1513
Request #3: GET http://failover.example.com/new_thing_1513

Final response: 200
Total requests made: 3

If the third request used POST instead of GET, then the bug is present.
```

---

## STEP 12

### RESPONSE
```
Great! The issue is fixed. Now the third request is correctly using GET instead of POST. 

Let's think about edge cases to make sure our fix handles them correctly:

1. **Multiple redirects with different status codes**: Our fix should handle a chain of redirects with different status codes (301, 302, 303, 307, 308) correctly.
2. **HEAD requests**: HEAD requests should remain HEAD requests even after redirects.
3. **POST requests with 307/308 redirects**: These should preserve the POST method.

Let's create a more comprehensive test script to verify these edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text '#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script to test edge cases for the redirect fix
"""

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.response import HTTPResponse
from io import BytesIO

class MockAdapter(HTTPAdapter):
    def __init__(self, redirect_chain):
        super(MockAdapter, self).__init__()
        self.request_count = 0
        self.redirect_chain = redirect_chain
        self.requests_history = []
        
    def send(self, request, **kwargs):
        self.request_count += 1
        self.requests_history.append((request.method, request.url))
        
        resp = requests.Response()
        resp.request = request
        
        if self.request_count <= len(self.redirect_chain):
            redirect_info = self.redirect_chain[self.request_count - 1]
            status_code, location = redirect_info
            
            resp.status_code = status_code
            if location:
                resp.headers['"'"'Location'"'"'] = location
            resp.url = request.url
            
            # Create a mock urllib3 response
            headers = {'"'"'Location'"'"': location} if location else {}
            raw_response = HTTPResponse(
                body=BytesIO(b'"'"''"'"'),
                headers=headers,
                status=status_code,
                version=11,
                reason='"'"'Redirect'"'"',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
        else:
            # Final response
            resp.status_code = 200
            resp.url = request.url
            
            raw_response = HTTPResponse(
                body=BytesIO(b'"'"'Success'"'"'),
                headers={},
                status=200,
                version=11,
                reason='"'"'OK'"'"',
                decode_content=False,
                preload_content=False,
                original_response=None
            )
            resp.raw = raw_response
            
        return resp

def test_case(name, initial_method, redirect_chain, expected_methods):
    print(f"\n=== Test Case: {name} ===")
    
    session = requests.Session()
    adapter = MockAdapter(redirect_chain)
    session.mount('"'"'http://'"'"', adapter)
    
    # Make the initial request
    url = '"'"'http://example.com/start'"'"'
    if initial_method == '"'"'GET'"'"':
        response = session.get(url)
    elif initial_method == '"'"'POST'"'"':
        response = session.post(url, data={'"'"'key'"'"': '"'"'value'"'"'})
    elif initial_method == '"'"'HEAD'"'"':
        response = session.head(url)
    
    print(f"Initial request: {initial_method} {url}")
    print(f"Redirect chain: {redirect_chain}")
    
    # Print the request history
    print("\nActual request sequence:")
    for i, (method, url) in enumerate(adapter.requests_history):
        print(f"  Request #{i+1}: {method} {url}")
    
    # Check if the methods match the expected methods
    methods_match = [req[0] for req in adapter.requests_history] == expected_methods
    print(f"\nExpected methods: {expected_methods}")
    print(f"Actual methods:   {[req[0] for req in adapter.requests_history]}")
    print(f"Test result: {'"'"'PASS'"'"' if methods_match else '"'"'FAIL'"'"'}")
    
    return methods_match

# Test cases
all_tests_pass = True

# Test Case 1: POST -> 303 -> GET -> 307 -> GET (the original issue)
test1 = test_case(
    "POST -> 303 -> GET -> 307 -> GET",
    "POST",
    [(303, "http://example.com/redirect1"), (307, "http://example.com/redirect2")],
    ["POST", "GET", "GET"]
)
all_tests_pass = all_tests_pass and test1

# Test Case 2: POST -> 307 -> POST -> 303 -> GET
test2 = test_case(
    "POST -> 307 -> POST -> 303 -> GET",
    "POST",
    [(307, "http://example.com/redirect1"), (303, "http://example.com/redirect2")],
    ["POST", "POST", "GET"]
)
all_tests_pass = all_tests_pass and test2

# Test Case 3: HEAD requests should remain HEAD
test3 = test_case(
    "HEAD -> 301 -> HEAD -> 302 -> HEAD",
    "HEAD",
    [(301, "http://example.com/redirect1"), (302, "http://example.com/redirect2")],
    ["HEAD", "HEAD", "HEAD"]
)
all_tests_pass = all_tests_pass and test3

# Test Case 4: Complex chain with multiple status codes
test4 = test_case(
    "POST -> 301 -> GET -> 302 -> GET -> 307 -> GET -> 303 -> GET",
    "POST",
    [
        (301, "http://example.com/redirect1"),
        (302, "http://example.com/redirect2"),
        (307, "http://example.com/redirect3"),
        (303, "http://example.com/redirect4")
    ],
    ["POST", "GET", "GET", "GET", "GET"]
)
all_tests_pass = all_tests_pass and test4

print(f"\n=== Overall Test Result: {'"'"'PASS'"'"' if all_tests_pass else '"'"'FAIL'"'"'} ===")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 13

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
=== Test Case: POST -> 303 -> GET -> 307 -> GET ===
Initial request: POST http://example.com/start
Redirect chain: [(303, 'http://example.com/redirect1'), (307, 'http://example.com/redirect2')]

Actual request sequence:
  Request #1: POST http://example.com/start
  Request #2: GET http://example.com/redirect1
  Request #3: GET http://example.com/redirect2

Expected methods: ['POST', 'GET', 'GET']
Actual methods:   ['POST', 'GET', 'GET']
Test result: PASS

=== Test Case: POST -> 307 -> POST -> 303 -> GET ===
Initial request: POST http://example.com/start
Redirect chain: [(307, 'http://example.com/redirect1'), (303, 'http://example.com/redirect2')]

Actual request sequence:
  Request #1: POST http://example.com/start
  Request #2: POST http://example.com/redirect1
  Request #3: GET http://example.com/redirect2

Expected methods: ['POST', 'POST', 'GET']
Actual methods:   ['POST', 'POST', 'GET']
Test result: PASS

=== Test Case: HEAD -> 301 -> HEAD -> 302 -> HEAD ===
Initial request: HEAD http://example.com/start
Redirect chain: [(301, 'http://example.com/redirect1'), (302, 'http://example.com/redirect2')]

Actual request sequence:
  Request #1: HEAD http://example.com/start

Expected methods: ['HEAD', 'HEAD', 'HEAD']
Actual methods:   ['HEAD']
Test result: FAIL

=== Test Case: POST -> 301 -> GET -> 302 -> GET -> 307 -> GET -> 303 -> GET ===
Initial request: POST http://example.com/start
Redirect chain: [(301, 'http://example.com/redirect1'), (302, 'http://example.com/redirect2'), (307, 'http://example.com/redirect3'), (303, 'http://example.com/redirect4')]

Actual request sequence:
  Request #1: POST http://example.com/start
  Request #2: GET http://example.com/redirect1
  Request #3: GET http://example.com/redirect2
  Request #4: GET http://example.com/redirect3
  Request #5: GET http://example.com/redirect4

Expected methods: ['POST', 'GET', 'GET', 'GET', 'GET']
Actual methods:   ['POST', 'GET', 'GET', 'GET', 'GET']
Test result: PASS

=== Overall Test Result: FAIL ===
```

---

## STEP 14

### RESPONSE
```
It looks like we have an issue with the HEAD request test case. Let's fix our test script to properly handle HEAD requests:
```

### ACTION
```
str_replace_editor str_replace /testbed/test_edge_cases.py   --old_str '    # Make the initial request
    url = '"'"'http://example.com/start'"'"'
    if initial_method == '"'"'GET'"'"':
        response = session.get(url)
    elif initial_method == '"'"'POST'"'"':
        response = session.post(url, data={'"'"'key'"'"': '"'"'value'"'"'})
    elif initial_method == '"'"'HEAD'"'"':
        response = session.head(url)' --new_str '    # Make the initial request
    url = '"'"'http://example.com/start'"'"'
    if initial_method == '"'"'GET'"'"':
        response = session.get(url, allow_redirects=True)
    elif initial_method == '"'"'POST'"'"':
        response = session.post(url, data={'"'"'key'"'"': '"'"'value'"'"'}, allow_redirects=True)
    elif initial_method == '"'"'HEAD'"'"':
        response = session.head(url, allow_redirects=True)'
```

### OBSERVATION
```
The file /testbed/test_edge_cases.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/test_edge_cases.py:
    70	    
    71	    session = requests.Session()
    72	    adapter = MockAdapter(redirect_chain)
    73	    session.mount('http://', adapter)
    74	    
    75	    # Make the initial request
    76	    url = 'http://example.com/start'
    77	    if initial_method == 'GET':
    78	        response = session.get(url, allow_redirects=True)
    79	    elif initial_method == 'POST':
    80	        response = session.post(url, data={'key': 'value'}, allow_redirects=True)
    81	    elif initial_method == 'HEAD':
    82	        response = session.head(url, allow_redirects=True)
    83	    
    84	    print(f"Initial request: {initial_method} {url}")
    85	    print(f"Redirect chain: {redirect_chain}")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 15

### RESPONSE
```
Let's run the tests again:
```

### ACTION
```
cd /testbed && python test_edge_cases.py
```

### OBSERVATION
```
=== Test Case: POST -> 303 -> GET -> 307 -> GET ===
Initial request: POST http://example.com/start
Redirect chain: [(303, 'http://example.com/redirect1'), (307, 'http://example.com/redirect2')]

Actual request sequence:
  Request #1: POST http://example.com/start
  Request #2: GET http://example.com/redirect1
  Request #3: GET http://example.com/redirect2

Expected methods: ['POST', 'GET', 'GET']
Actual methods:   ['POST', 'GET', 'GET']
Test result: PASS

=== Test Case: POST -> 307 -> POST -> 303 -> GET ===
Initial request: POST http://example.com/start
Redirect chain: [(307, 'http://example.com/redirect1'), (303, 'http://example.com/redirect2')]

Actual request sequence:
  Request #1: POST http://example.com/start
  Request #2: POST http://example.com/redirect1
  Request #3: GET http://example.com/redirect2

Expected methods: ['POST', 'POST', 'GET']
Actual methods:   ['POST', 'POST', 'GET']
Test result: PASS

=== Test Case: HEAD -> 301 -> HEAD -> 302 -> HEAD ===
Initial request: HEAD http://example.com/start
Redirect chain: [(301, 'http://example.com/redirect1'), (302, 'http://example.com/redirect2')]

Actual request sequence:
  Request #1: HEAD http://example.com/start
  Request #2: HEAD http://example.com/redirect1
  Request #3: HEAD http://example.com/redirect2

Expected methods: ['HEAD', 'HEAD', 'HEAD']
Actual methods:   ['HEAD', 'HEAD', 'HEAD']
Test result: PASS

=== Test Case: POST -> 301 -> GET -> 302 -> GET -> 307 -> GET -> 303 -> GET ===
Initial request: POST http://example.com/start
Redirect chain: [(301, 'http://example.com/redirect1'), (302, 'http://example.com/redirect2'), (307, 'http://example.com/redirect3'), (303, 'http://example.com/redirect4')]

Actual request sequence:
  Request #1: POST http://example.com/start
  Request #2: GET http://example.com/redirect1
  Request #3: GET http://example.com/redirect2
  Request #4: GET http://example.com/redirect3
  Request #5: GET http://example.com/redirect4

Expected methods: ['POST', 'GET', 'GET', 'GET', 'GET']
Actual methods:   ['POST', 'GET', 'GET', 'GET', 'GET']
Test result: PASS

=== Overall Test Result: PASS ===
```

---

## STEP 16

### RESPONSE
```
Great! All our tests are now passing. Let's summarize what we've done:

1. We identified the issue in the `resolve_redirects` method where it was copying the original request for each redirect, which caused incorrect method selection.
2. We fixed the issue by:
   - Storing the original request separately
   - Tracking the previous request method between redirects
   - Updating the method based on the redirect status code
   - Using the updated method for the next redirect

3. We created test scripts to:
   - Reproduce the original issue
   - Test various edge cases to ensure our fix works correctly

The fix is minimal and focused on the specific issue mentioned in the PR description. It ensures that the HTTP method is correctly preserved or changed according to the HTTP standards for different redirect status codes.

Let's submit our solution:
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
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100644
index 00000000..12580751
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,100 @@
+#!/usr/bin/env python
+# -*- coding: utf-8 -*-
+
+"""
+Script to reproduce the issue with Session.resolve_redirects
+"""
+
+import requests
+from requests.adapters import HTTPAdapter
+from requests.packages.urllib3.response import HTTPResponse
+from io import BytesIO
+import logging
+
+# Enable logging to see what's happening
+logging.basicConfig(level=logging.DEBUG)
+
+# Create a mock adapter to simulate the redirect chain
+class MockAdapter(HTTPAdapter):
+    def __init__(self):
+        super(MockAdapter, self).__init__()
+        self.request_count = 0
+        
+    def send(self, request, **kwargs):
+        self.request_count += 1
+        resp = requests.Response()
+        resp.request = request
+        
+        # First request: POST to /do_something
+        if self.request_count == 1:
+            print(f"Request #{self.request_count}: {request.method} {request.url}")
+            resp.status_code = 303  # See Other
+            resp.headers['Location'] = 'http://server.example.com/new_thing_1513'
+            resp.url = 'http://server.example.com/do_something'
+            
+            # Create a mock urllib3 response
+            raw_response = HTTPResponse(
+                body=BytesIO(b''),
+                headers={'Location': 'http://server.example.com/new_thing_1513'},
+                status=303,
+                version=11,
+                reason='See Other',
+                decode_content=False,
+                preload_content=False,
+                original_response=None
+            )
+            resp.raw = raw_response
+            
+        # Second request: should be GET to /new_thing_1513
+        elif self.request_count == 2:
+            print(f"Request #{self.request_count}: {request.method} {request.url}")
+            resp.status_code = 307  # Temporary Redirect
+            resp.headers['Location'] = 'http://failover.example.com/new_thing_1513'
+            resp.url = 'http://server.example.com/new_thing_1513'
+            
+            # Create a mock urllib3 response
+            raw_response = HTTPResponse(
+                body=BytesIO(b''),
+                headers={'Location': 'http://failover.example.com/new_thing_1513'},
+                status=307,
+                version=11,
+                reason='Temporary Redirect',
+                decode_content=False,
+                preload_content=False,
+                original_response=None
+            )
+            resp.raw = raw_response
+            
+        # Third request: should be GET to failover.example.com/new_thing_1513
+        else:
+            print(f"Request #{self.request_count}: {request.method} {request.url}")
+            resp.status_code = 200  # OK
+            resp.url = 'http://failover.example.com/new_thing_1513'
+            
+            # Create a mock urllib3 response
+            raw_response = HTTPResponse(
+                body=BytesIO(b'Success'),
+                headers={},
+                status=200,
+                version=11,
+                reason='OK',
+                decode_content=False,
+                preload_content=False,
+                original_response=None
+            )
+            resp.raw = raw_response
+            
+        return resp
+
+# Create a session and mount our mock adapter
+session = requests.Session()
+adapter = MockAdapter()
+session.mount('http://', adapter)
+
+# Make the initial POST request
+print("Making initial POST request to http://server.example.com/do_something")
+response = session.post('http://server.example.com/do_something', data={'key': 'value'})
+
+print(f"\nFinal response: {response.status_code}")
+print(f"Total requests made: {adapter.request_count}")
+print("\nIf the third request used POST instead of GET, then the bug is present.")
\ No newline at end of file
diff --git a/requests/sessions.py b/requests/sessions.py
index 425db22c..6685661e 100644
--- a/requests/sessions.py
+++ b/requests/sessions.py
@@ -86,9 +86,13 @@ class SessionRedirectMixin(object):
         """Receives a Response. Returns a generator of Responses."""
 
         i = 0
+        # Store the original request for later use
+        orig_req = req
+        # Store the previous request method for redirect handling
+        previous_method = req.method
 
         while resp.is_redirect:
-            prepared_request = req.copy()
+            prepared_request = orig_req.copy()
 
             resp.content  # Consume socket so it can be released
 
@@ -99,7 +103,7 @@ class SessionRedirectMixin(object):
             resp.close()
 
             url = resp.headers['location']
-            method = req.method
+            method = previous_method
 
             # Handle redirection without scheme (see: RFC 1808 Section 4)
             if url.startswith('//'):
@@ -136,6 +140,8 @@ class SessionRedirectMixin(object):
                 method = 'GET'
 
             prepared_request.method = method
+            # Save the updated method for the next iteration
+            previous_method = method
 
             # https://github.com/kennethreitz/requests/issues/1084
             if resp.status_code not in (codes.temporary, codes.resume):
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 00000000..5926d10b
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,144 @@
+#!/usr/bin/env python
+# -*- coding: utf-8 -*-
+
+"""
+Script to test edge cases for the redirect fix
+"""
+
+import requests
+from requests.adapters import HTTPAdapter
+from requests.packages.urllib3.response import HTTPResponse
+from io import BytesIO
+
+class MockAdapter(HTTPAdapter):
+    def __init__(self, redirect_chain):
+        super(MockAdapter, self).__init__()
+        self.request_count = 0
+        self.redirect_chain = redirect_chain
+        self.requests_history = []
+        
+    def send(self, request, **kwargs):
+        self.request_count += 1
+        self.requests_history.append((request.method, request.url))
+        
+        resp = requests.Response()
+        resp.request = request
+        
+        if self.request_count <= len(self.redirect_chain):
+            redirect_info = self.redirect_chain[self.request_count - 1]
+            status_code, location = redirect_info
+            
+            resp.status_code = status_code
+            if location:
+                resp.headers['Location'] = location
+            resp.url = request.url
+            
+            # Create a mock urllib3 response
+            headers = {'Location': location} if location else {}
+            raw_response = HTTPResponse(
+                body=BytesIO(b''),
+                headers=headers,
+                status=status_code,
+                version=11,
+                reason='Redirect',
+                decode_content=False,
+                preload_content=False,
+                original_response=None
+            )
+            resp.raw = raw_response
+        else:
+            # Final response
+            resp.status_code = 200
+            resp.url = request.url
+            
+            raw_response = HTTPResponse(
+                body=BytesIO(b'Success'),
+                headers={},
+                status=200,
+                version=11,
+                reason='OK',
+                decode_content=False,
+                preload_content=False,
+                original_response=None
+            )
+            resp.raw = raw_response
+            
+        return resp
+
+def test_case(name, initial_method, redirect_chain, expected_methods):
+    print(f"\n=== Test Case: {name} ===")
+    
+    session = requests.Session()
+    adapter = MockAdapter(redirect_chain)
+    session.mount('http://', adapter)
+    
+    # Make the initial request
+    url = 'http://example.com/start'
+    if initial_method == 'GET':
+        response = session.get(url, allow_redirects=True)
+    elif initial_method == 'POST':
+        response = session.post(url, data={'key': 'value'}, allow_redirects=True)
+    elif initial_method == 'HEAD':
+        response = session.head(url, allow_redirects=True)
+    
+    print(f"Initial request: {initial_method} {url}")
+    print(f"Redirect chain: {redirect_chain}")
+    
+    # Print the request history
+    print("\nActual request sequence:")
+    for i, (method, url) in enumerate(adapter.requests_history):
+        print(f"  Request #{i+1}: {method} {url}")
+    
+    # Check if the methods match the expected methods
+    methods_match = [req[0] for req in adapter.requests_history] == expected_methods
+    print(f"\nExpected methods: {expected_methods}")
+    print(f"Actual methods:   {[req[0] for req in adapter.requests_history]}")
+    print(f"Test result: {'PASS' if methods_match else 'FAIL'}")
+    
+    return methods_match
+
+# Test cases
+all_tests_pass = True
+
+# Test Case 1: POST -> 303 -> GET -> 307 -> GET (the original issue)
+test1 = test_case(
+    "POST -> 303 -> GET -> 307 -> GET",
+    "POST",
+    [(303, "http://example.com/redirect1"), (307, "http://example.com/redirect2")],
+    ["POST", "GET", "GET"]
+)
+all_tests_pass = all_tests_pass and test1
+
+# Test Case 2: POST -> 307 -> POST -> 303 -> GET
+test2 = test_case(
+    "POST -> 307 -> POST -> 303 -> GET",
+    "POST",
+    [(307, "http://example.com/redirect1"), (303, "http://example.com/redirect2")],
+    ["POST", "POST", "GET"]
+)
+all_tests_pass = all_tests_pass and test2
+
+# Test Case 3: HEAD requests should remain HEAD
+test3 = test_case(
+    "HEAD -> 301 -> HEAD -> 302 -> HEAD",
+    "HEAD",
+    [(301, "http://example.com/redirect1"), (302, "http://example.com/redirect2")],
+    ["HEAD", "HEAD", "HEAD"]
+)
+all_tests_pass = all_tests_pass and test3
+
+# Test Case 4: Complex chain with multiple status codes
+test4 = test_case(
+    "POST -> 301 -> GET -> 302 -> GET -> 307 -> GET -> 303 -> GET",
+    "POST",
+    [
+        (301, "http://example.com/redirect1"),
+        (302, "http://example.com/redirect2"),
+        (307, "http://example.com/redirect3"),
+        (303, "http://example.com/redirect4")
+    ],
+    ["POST", "GET", "GET", "GET", "GET"]
+)
+all_tests_pass = all_tests_pass and test4
+
+print(f"\n=== Overall Test Result: {'PASS' if all_tests_pass else 'FAIL'} ===")
\ No newline at end of file

</diff>
```

---

## STEP 17

### RESPONSE
```
Let's remove the test scripts we created:
```

### ACTION
```
rm /testbed/reproduce_issue.py /testbed/test_edge_cases.py
```

---

## STEP 18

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
diff --git a/requests/sessions.py b/requests/sessions.py
index 425db22c..6685661e 100644
--- a/requests/sessions.py
+++ b/requests/sessions.py
@@ -86,9 +86,13 @@ class SessionRedirectMixin(object):
         """Receives a Response. Returns a generator of Responses."""
 
         i = 0
+        # Store the original request for later use
+        orig_req = req
+        # Store the previous request method for redirect handling
+        previous_method = req.method
 
         while resp.is_redirect:
-            prepared_request = req.copy()
+            prepared_request = orig_req.copy()
 
             resp.content  # Consume socket so it can be released
 
@@ -99,7 +103,7 @@ class SessionRedirectMixin(object):
             resp.close()
 
             url = resp.headers['location']
-            method = req.method
+            method = previous_method
 
             # Handle redirection without scheme (see: RFC 1808 Section 4)
             if url.startswith('//'):
@@ -136,6 +140,8 @@ class SessionRedirectMixin(object):
                 method = 'GET'
 
             prepared_request.method = method
+            # Save the updated method for the next iteration
+            previous_method = method
 
             # https://github.com/kennethreitz/requests/issues/1084
             if resp.status_code not in (codes.temporary, codes.resume):

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/requests/sessions.py b/requests/sessions.py
--- a/requests/sessions.py
+++ b/requests/sessions.py
@@ -168,8 +168,11 @@ def resolve_redirects(self, resp, req, stream=False, timeout=None,
             if new_auth is not None:
                 prepared_request.prepare_auth(new_auth)
 
+            # Override the original request.
+            req = prepared_request
+
             resp = self.send(
-                prepared_request,
+                req,
                 stream=stream,
                 timeout=timeout,
                 verify=verify,

```

