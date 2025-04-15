# TRAJECTORY ANALYSIS

## Instance ID: django__django-15789

## Problem Statement
```
Add an encoder parameter to django.utils.html.json_script().
Description
	
I have a use case where I want to customize the JSON encoding of some values to output to the template layer. It looks like django.utils.html.json_script is a good utility for that, however the JSON encoder is hardcoded to DjangoJSONEncoder. I think it would be nice to be able to pass a custom encoder class.
By the way, django.utils.html.json_script is not documented (only its template filter counterpart is), would it be a good thing to add to the docs?

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository to find the relevant code.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | grep -E "html|json" | sort
```

### OBSERVATION
```
/testbed/django/contrib/gis/serializers/geojson.py
/testbed/django/contrib/postgres/fields/jsonb.py
/testbed/django/core/serializers/json.py
/testbed/django/core/serializers/jsonl.py
/testbed/django/db/models/fields/json.py
/testbed/django/test/html.py
/testbed/django/utils/html.py
/testbed/tests/db_functions/comparison/test_json_object.py
/testbed/tests/forms_tests/field_tests/test_jsonfield.py
/testbed/tests/model_fields/test_jsonfield.py
/testbed/tests/serializers/test_json.py
/testbed/tests/serializers/test_jsonl.py
/testbed/tests/template_tests/filter_tests/test_json_script.py
/testbed/tests/template_tests/filter_tests/test_truncatechars_html.py
/testbed/tests/template_tests/filter_tests/test_truncatewords_html.py
/testbed/tests/utils_tests/test_html.py
/testbed/tests/view_tests/tests/test_json.py
```

---

## STEP 2

### RESPONSE
```
Let's first look at the `django.utils.html` module since it's mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/django/utils/html.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/utils/html.py:
     1	"""HTML utilities suitable for global use."""
     2	
     3	import html
     4	import json
     5	import re
     6	from html.parser import HTMLParser
     7	from urllib.parse import parse_qsl, quote, unquote, urlencode, urlsplit, urlunsplit
     8	
     9	from django.utils.encoding import punycode
    10	from django.utils.functional import Promise, keep_lazy, keep_lazy_text
    11	from django.utils.http import RFC3986_GENDELIMS, RFC3986_SUBDELIMS
    12	from django.utils.regex_helper import _lazy_re_compile
    13	from django.utils.safestring import SafeData, SafeString, mark_safe
    14	from django.utils.text import normalize_newlines
    15	
    16	
    17	@keep_lazy(SafeString)
    18	def escape(text):
    19	    """
    20	    Return the given text with ampersands, quotes and angle brackets encoded
    21	    for use in HTML.
    22	
    23	    Always escape input, even if it's already escaped and marked as such.
    24	    This may result in double-escaping. If this is a concern, use
    25	    conditional_escape() instead.
    26	    """
    27	    return SafeString(html.escape(str(text)))
    28	
    29	
    30	_js_escapes = {
    31	    ord("\\"): "\\u005C",
    32	    ord("'"): "\\u0027",
    33	    ord('"'): "\\u0022",
    34	    ord(">"): "\\u003E",
    35	    ord("<"): "\\u003C",
    36	    ord("&"): "\\u0026",
    37	    ord("="): "\\u003D",
    38	    ord("-"): "\\u002D",
    39	    ord(";"): "\\u003B",
    40	    ord("`"): "\\u0060",
    41	    ord("\u2028"): "\\u2028",
    42	    ord("\u2029"): "\\u2029",
    43	}
    44	
    45	# Escape every ASCII character with a value less than 32.
    46	_js_escapes.update((ord("%c" % z), "\\u%04X" % z) for z in range(32))
    47	
    48	
    49	@keep_lazy(SafeString)
    50	def escapejs(value):
    51	    """Hex encode characters for use in JavaScript strings."""
    52	    return mark_safe(str(value).translate(_js_escapes))
    53	
    54	
    55	_json_script_escapes = {
    56	    ord(">"): "\\u003E",
    57	    ord("<"): "\\u003C",
    58	    ord("&"): "\\u0026",
    59	}
    60	
    61	
    62	def json_script(value, element_id=None):
    63	    """
    64	    Escape all the HTML/XML special characters with their unicode escapes, so
    65	    value is safe to be output anywhere except for inside a tag attribute. Wrap
    66	    the escaped JSON in a script tag.
    67	    """
    68	    from django.core.serializers.json import DjangoJSONEncoder
    69	
    70	    json_str = json.dumps(value, cls=DjangoJSONEncoder).translate(_json_script_escapes)
    71	    if element_id:
    72	        template = '<script id="{}" type="application/json">{}</script>'
    73	        args = (element_id, mark_safe(json_str))
    74	    else:
    75	        template = '<script type="application/json">{}</script>'
    76	        args = (mark_safe(json_str),)
    77	    return format_html(template, *args)
    78	
    79	
    80	def conditional_escape(text):
    81	    """
    82	    Similar to escape(), except that it doesn't operate on pre-escaped strings.
    83	
    84	    This function relies on the __html__ convention used both by Django's
    85	    SafeData class and by third-party libraries like markupsafe.
    86	    """
    87	    if isinstance(text, Promise):
    88	        text = str(text)
    89	    if hasattr(text, "__html__"):
    90	        return text.__html__()
    91	    else:
    92	        return escape(text)
    93	
    94	
    95	def format_html(format_string, *args, **kwargs):
    96	    """
    97	    Similar to str.format, but pass all arguments through conditional_escape(),
    98	    and call mark_safe() on the result. This function should be used instead
    99	    of str.format or % interpolation to build up small HTML fragments.
   100	    """
   101	    args_safe = map(conditional_escape, args)
   102	    kwargs_safe = {k: conditional_escape(v) for (k, v) in kwargs.items()}
   103	    return mark_safe(format_string.format(*args_safe, **kwargs_safe))
   104	
   105	
   106	def format_html_join(sep, format_string, args_generator):
   107	    """
   108	    A wrapper of format_html, for the common case of a group of arguments that
   109	    need to be formatted using the same format string, and then joined using
   110	    'sep'. 'sep' is also passed through conditional_escape.
   111	
   112	    'args_generator' should be an iterator that returns the sequence of 'args'
   113	    that will be passed to format_html.
   114	
   115	    Example:
   116	
   117	      format_html_join('\n', "<li>{} {}</li>", ((u.first_name, u.last_name)
   118	                                                  for u in users))
   119	    """
   120	    return mark_safe(
   121	        conditional_escape(sep).join(
   122	            format_html(format_string, *args) for args in args_generator
   123	        )
   124	    )
   125	
   126	
   127	@keep_lazy_text
   128	def linebreaks(value, autoescape=False):
   129	    """Convert newlines into <p> and <br>s."""
   130	    value = normalize_newlines(value)
   131	    paras = re.split("\n{2,}", str(value))
   132	    if autoescape:
   133	        paras = ["<p>%s</p>" % escape(p).replace("\n", "<br>") for p in paras]
   134	    else:
   135	        paras = ["<p>%s</p>" % p.replace("\n", "<br>") for p in paras]
   136	    return "\n\n".join(paras)
   137	
   138	
   139	class MLStripper(HTMLParser):
   140	    def __init__(self):
   141	        super().__init__(convert_charrefs=False)
   142	        self.reset()
   143	        self.fed = []
   144	
   145	    def handle_data(self, d):
   146	        self.fed.append(d)
   147	
   148	    def handle_entityref(self, name):
   149	        self.fed.append("&%s;" % name)
   150	
   151	    def handle_charref(self, name):
   152	        self.fed.append("&#%s;" % name)
   153	
   154	    def get_data(self):
   155	        return "".join(self.fed)
   156	
   157	
   158	def _strip_once(value):
   159	    """
   160	    Internal tag stripping utility used by strip_tags.
   161	    """
   162	    s = MLStripper()
   163	    s.feed(value)
   164	    s.close()
   165	    return s.get_data()
   166	
   167	
   168	@keep_lazy_text
   169	def strip_tags(value):
   170	    """Return the given HTML with all tags stripped."""
   171	    # Note: in typical case this loop executes _strip_once once. Loop condition
   172	    # is redundant, but helps to reduce number of executions of _strip_once.
   173	    value = str(value)
   174	    while "<" in value and ">" in value:
   175	        new_value = _strip_once(value)
   176	        if value.count("<") == new_value.count("<"):
   177	            # _strip_once wasn't able to detect more tags.
   178	            break
   179	        value = new_value
   180	    return value
   181	
   182	
   183	@keep_lazy_text
   184	def strip_spaces_between_tags(value):
   185	    """Return the given HTML with spaces between tags removed."""
   186	    return re.sub(r">\s+<", "><", str(value))
   187	
   188	
   189	def smart_urlquote(url):
   190	    """Quote a URL if it isn't already quoted."""
   191	
   192	    def unquote_quote(segment):
   193	        segment = unquote(segment)
   194	        # Tilde is part of RFC3986 Unreserved Characters
   195	        # https://tools.ietf.org/html/rfc3986#section-2.3
   196	        # See also https://bugs.python.org/issue16285
   197	        return quote(segment, safe=RFC3986_SUBDELIMS + RFC3986_GENDELIMS + "~")
   198	
   199	    # Handle IDN before quoting.
   200	    try:
   201	        scheme, netloc, path, query, fragment = urlsplit(url)
   202	    except ValueError:
   203	        # invalid IPv6 URL (normally square brackets in hostname part).
   204	        return unquote_quote(url)
   205	
   206	    try:
   207	        netloc = punycode(netloc)  # IDN -> ACE
   208	    except UnicodeError:  # invalid domain part
   209	        return unquote_quote(url)
   210	
   211	    if query:
   212	        # Separately unquoting key/value, so as to not mix querystring separators
   213	        # included in query values. See #22267.
   214	        query_parts = [
   215	            (unquote(q[0]), unquote(q[1]))
   216	            for q in parse_qsl(query, keep_blank_values=True)
   217	        ]
   218	        # urlencode will take care of quoting
   219	        query = urlencode(query_parts)
   220	
   221	    path = unquote_quote(path)
   222	    fragment = unquote_quote(fragment)
   223	
   224	    return urlunsplit((scheme, netloc, path, query, fragment))
   225	
   226	
   227	class Urlizer:
   228	    """
   229	    Convert any URLs in text into clickable links.
   230	
   231	    Work on http://, https://, www. links, and also on links ending in one of
   232	    the original seven gTLDs (.com, .edu, .gov, .int, .mil, .net, and .org).
   233	    Links can have trailing punctuation (periods, commas, close-parens) and
   234	    leading punctuation (opening parens) and it'll still do the right thing.
   235	    """
   236	
   237	    trailing_punctuation_chars = ".,:;!"
   238	    wrapping_punctuation = [("(", ")"), ("[", "]")]
   239	
   240	    simple_url_re = _lazy_re_compile(r"^https?://\[?\w", re.IGNORECASE)
   241	    simple_url_2_re = _lazy_re_compile(
   242	        r"^www\.|^(?!http)\w[^@]+\.(com|edu|gov|int|mil|net|org)($|/.*)$", re.IGNORECASE
   243	    )
   244	    word_split_re = _lazy_re_compile(r"""([\s<>"']+)""")
   245	
   246	    mailto_template = "mailto:{local}@{domain}"
   247	    url_template = '<a href="{href}"{attrs}>{url}</a>'
   248	
   249	    def __call__(self, text, trim_url_limit=None, nofollow=False, autoescape=False):
   250	        """
   251	        If trim_url_limit is not None, truncate the URLs in the link text
   252	        longer than this limit to trim_url_limit - 1 characters and append an
   253	        ellipsis.
   254	
   255	        If nofollow is True, give the links a rel="nofollow" attribute.
   256	
   257	        If autoescape is True, autoescape the link text and URLs.
   258	        """
   259	        safe_input = isinstance(text, SafeData)
   260	
   261	        words = self.word_split_re.split(str(text))
   262	        return "".join(
   263	            [
   264	                self.handle_word(
   265	                    word,
   266	                    safe_input=safe_input,
   267	                    trim_url_limit=trim_url_limit,
   268	                    nofollow=nofollow,
   269	                    autoescape=autoescape,
   270	                )
   271	                for word in words
   272	            ]
   273	        )
   274	
   275	    def handle_word(
   276	        self,
   277	        word,
   278	        *,
   279	        safe_input,
   280	        trim_url_limit=None,
   281	        nofollow=False,
   282	        autoescape=False,
   283	    ):
   284	        if "." in word or "@" in word or ":" in word:
   285	            # lead: Punctuation trimmed from the beginning of the word.
   286	            # middle: State of the word.
   287	            # trail: Punctuation trimmed from the end of the word.
   288	            lead, middle, trail = self.trim_punctuation(word)
   289	            # Make URL we want to point to.
   290	            url = None
   291	            nofollow_attr = ' rel="nofollow"' if nofollow else ""
   292	            if self.simple_url_re.match(middle):
   293	                url = smart_urlquote(html.unescape(middle))
   294	            elif self.simple_url_2_re.match(middle):
   295	                url = smart_urlquote("http://%s" % html.unescape(middle))
   296	            elif ":" not in middle and self.is_email_simple(middle):
   297	                local, domain = middle.rsplit("@", 1)
   298	                try:
   299	                    domain = punycode(domain)
   300	                except UnicodeError:
   301	                    return word
   302	                url = self.mailto_template.format(local=local, domain=domain)
   303	                nofollow_attr = ""
   304	            # Make link.
   305	            if url:
   306	                trimmed = self.trim_url(middle, limit=trim_url_limit)
   307	                if autoescape and not safe_input:
   308	                    lead, trail = escape(lead), escape(trail)
   309	                    trimmed = escape(trimmed)
   310	                middle = self.url_template.format(
   311	                    href=escape(url),
   312	                    attrs=nofollow_attr,
   313	                    url=trimmed,
   314	                )
   315	                return mark_safe(f"{lead}{middle}{trail}")
   316	            else:
   317	                if safe_input:
   318	                    return mark_safe(word)
   319	                elif autoescape:
   320	                    return escape(word)
   321	        elif safe_input:
   322	            return mark_safe(word)
   323	        elif autoescape:
   324	            return escape(word)
   325	        return word
   326	
   327	    def trim_url(self, x, *, limit):
   328	        if limit is None or len(x) <= limit:
   329	            return x
   330	        return "%s…" % x[: max(0, limit - 1)]
   331	
   332	    def trim_punctuation(self, word):
   333	        """
   334	        Trim trailing and wrapping punctuation from `word`. Return the items of
   335	        the new state.
   336	        """
   337	        lead, middle, trail = "", word, ""
   338	        # Continue trimming until middle remains unchanged.
   339	        trimmed_something = True
   340	        while trimmed_something:
   341	            trimmed_something = False
   342	            # Trim wrapping punctuation.
   343	            for opening, closing in self.wrapping_punctuation:
   344	                if middle.startswith(opening):
   345	                    middle = middle[len(opening) :]
   346	                    lead += opening
   347	                    trimmed_something = True
   348	                # Keep parentheses at the end only if they're balanced.
   349	                if (
   350	                    middle.endswith(closing)
   351	                    and middle.count(closing) == middle.count(opening) + 1
   352	                ):
   353	                    middle = middle[: -len(closing)]
   354	                    trail = closing + trail
   355	                    trimmed_something = True
   356	            # Trim trailing punctuation (after trimming wrapping punctuation,
   357	            # as encoded entities contain ';'). Unescape entities to avoid
   358	            # breaking them by removing ';'.
   359	            middle_unescaped = html.unescape(middle)
   360	            stripped = middle_unescaped.rstrip(self.trailing_punctuation_chars)
   361	            if middle_unescaped != stripped:
   362	                punctuation_count = len(middle_unescaped) - len(stripped)
   363	                trail = middle[-punctuation_count:] + trail
   364	                middle = middle[:-punctuation_count]
   365	                trimmed_something = True
   366	        return lead, middle, trail
   367	
   368	    @staticmethod
   369	    def is_email_simple(value):
   370	        """Return True if value looks like an email address."""
   371	        # An @ must be in the middle of the value.
   372	        if "@" not in value or value.startswith("@") or value.endswith("@"):
   373	            return False
   374	        try:
   375	            p1, p2 = value.split("@")
   376	        except ValueError:
   377	            # value contains more than one @.
   378	            return False
   379	        # Dot must be in p2 (e.g. example.com)
   380	        if "." not in p2 or p2.startswith("."):
   381	            return False
   382	        return True
   383	
   384	
   385	urlizer = Urlizer()
   386	
   387	
   388	@keep_lazy_text
   389	def urlize(text, trim_url_limit=None, nofollow=False, autoescape=False):
   390	    return urlizer(
   391	        text, trim_url_limit=trim_url_limit, nofollow=nofollow, autoescape=autoescape
   392	    )
   393	
   394	
   395	def avoid_wrapping(value):
   396	    """
   397	    Avoid text wrapping in the middle of a phrase by adding non-breaking
   398	    spaces where there previously were normal spaces.
   399	    """
   400	    return value.replace(" ", "\xa0")
   401	
   402	
   403	def html_safe(klass):
   404	    """
   405	    A decorator that defines the __html__ method. This helps non-Django
   406	    templates to detect classes whose __str__ methods return SafeString.
   407	    """
   408	    if "__html__" in klass.__dict__:
   409	        raise ValueError(
   410	            "can't apply @html_safe to %s because it defines "
   411	            "__html__()." % klass.__name__
   412	        )
   413	    if "__str__" not in klass.__dict__:
   414	        raise ValueError(
   415	            "can't apply @html_safe to %s because it doesn't "
   416	            "define __str__()." % klass.__name__
   417	        )
   418	    klass_str = klass.__str__
   419	    klass.__str__ = lambda self: mark_safe(klass_str(self))
   420	    klass.__html__ = lambda self: str(self)
   421	    return klass
   422
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the test file for the `json_script` function to understand how it's currently being used:
```

### ACTION
```
str_replace_editor view /testbed/tests/utils_tests/test_html.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/tests/utils_tests/test_html.py:
     1	import os
     2	from datetime import datetime
     3	
     4	from django.test import SimpleTestCase
     5	from django.utils.functional import lazystr
     6	from django.utils.html import (
     7	    conditional_escape,
     8	    escape,
     9	    escapejs,
    10	    format_html,
    11	    html_safe,
    12	    json_script,
    13	    linebreaks,
    14	    smart_urlquote,
    15	    strip_spaces_between_tags,
    16	    strip_tags,
    17	    urlize,
    18	)
    19	from django.utils.safestring import mark_safe
    20	
    21	
    22	class TestUtilsHtml(SimpleTestCase):
    23	    def check_output(self, function, value, output=None):
    24	        """
    25	        function(value) equals output. If output is None, function(value)
    26	        equals value.
    27	        """
    28	        if output is None:
    29	            output = value
    30	        self.assertEqual(function(value), output)
    31	
    32	    def test_escape(self):
    33	        items = (
    34	            ("&", "&amp;"),
    35	            ("<", "&lt;"),
    36	            (">", "&gt;"),
    37	            ('"', "&quot;"),
    38	            ("'", "&#x27;"),
    39	        )
    40	        # Substitution patterns for testing the above items.
    41	        patterns = ("%s", "asdf%sfdsa", "%s1", "1%sb")
    42	        for value, output in items:
    43	            with self.subTest(value=value, output=output):
    44	                for pattern in patterns:
    45	                    with self.subTest(value=value, output=output, pattern=pattern):
    46	                        self.check_output(escape, pattern % value, pattern % output)
    47	                        self.check_output(
    48	                            escape, lazystr(pattern % value), pattern % output
    49	                        )
    50	                # Check repeated values.
    51	                self.check_output(escape, value * 2, output * 2)
    52	        # Verify it doesn't double replace &.
    53	        self.check_output(escape, "<&", "&lt;&amp;")
    54	
    55	    def test_format_html(self):
    56	        self.assertEqual(
    57	            format_html(
    58	                "{} {} {third} {fourth}",
    59	                "< Dangerous >",
    60	                mark_safe("<b>safe</b>"),
    61	                third="< dangerous again",
    62	                fourth=mark_safe("<i>safe again</i>"),
    63	            ),
    64	            "&lt; Dangerous &gt; <b>safe</b> &lt; dangerous again <i>safe again</i>",
    65	        )
    66	
    67	    def test_linebreaks(self):
    68	        items = (
    69	            ("para1\n\npara2\r\rpara3", "<p>para1</p>\n\n<p>para2</p>\n\n<p>para3</p>"),
    70	            (
    71	                "para1\nsub1\rsub2\n\npara2",
    72	                "<p>para1<br>sub1<br>sub2</p>\n\n<p>para2</p>",
    73	            ),
    74	            (
    75	                "para1\r\n\r\npara2\rsub1\r\rpara4",
    76	                "<p>para1</p>\n\n<p>para2<br>sub1</p>\n\n<p>para4</p>",
    77	            ),
    78	            ("para1\tmore\n\npara2", "<p>para1\tmore</p>\n\n<p>para2</p>"),
    79	        )
    80	        for value, output in items:
    81	            with self.subTest(value=value, output=output):
    82	                self.check_output(linebreaks, value, output)
    83	                self.check_output(linebreaks, lazystr(value), output)
    84	
    85	    def test_strip_tags(self):
    86	        items = (
    87	            (
    88	                "<p>See: &#39;&eacute; is an apostrophe followed by e acute</p>",
    89	                "See: &#39;&eacute; is an apostrophe followed by e acute",
    90	            ),
    91	            (
    92	                "<p>See: &#x27;&eacute; is an apostrophe followed by e acute</p>",
    93	                "See: &#x27;&eacute; is an apostrophe followed by e acute",
    94	            ),
    95	            ("<adf>a", "a"),
    96	            ("</adf>a", "a"),
    97	            ("<asdf><asdf>e", "e"),
    98	            ("hi, <f x", "hi, <f x"),
    99	            ("234<235, right?", "234<235, right?"),
   100	            ("a4<a5 right?", "a4<a5 right?"),
   101	            ("b7>b2!", "b7>b2!"),
   102	            ("</fe", "</fe"),
   103	            ("<x>b<y>", "b"),
   104	            ("a<p onclick=\"alert('<test>')\">b</p>c", "abc"),
   105	            ("a<p a >b</p>c", "abc"),
   106	            ("d<a:b c:d>e</p>f", "def"),
   107	            ('<strong>foo</strong><a href="http://example.com">bar</a>', "foobar"),
   108	            # caused infinite loop on Pythons not patched with
   109	            # https://bugs.python.org/issue20288
   110	            ("&gotcha&#;<>", "&gotcha&#;<>"),
   111	            ("<sc<!-- -->ript>test<<!-- -->/script>", "ript>test"),
   112	            ("<script>alert()</script>&h", "alert()h"),
   113	            ("><!" + ("&" * 16000) + "D", "><!" + ("&" * 16000) + "D"),
   114	            ("X<<<<br>br>br>br>X", "XX"),
   115	        )
   116	        for value, output in items:
   117	            with self.subTest(value=value, output=output):
   118	                self.check_output(strip_tags, value, output)
   119	                self.check_output(strip_tags, lazystr(value), output)
   120	
   121	    def test_strip_tags_files(self):
   122	        # Test with more lengthy content (also catching performance regressions)
   123	        for filename in ("strip_tags1.html", "strip_tags2.txt"):
   124	            with self.subTest(filename=filename):
   125	                path = os.path.join(os.path.dirname(__file__), "files", filename)
   126	                with open(path) as fp:
   127	                    content = fp.read()
   128	                    start = datetime.now()
   129	                    stripped = strip_tags(content)
   130	                    elapsed = datetime.now() - start
   131	                self.assertEqual(elapsed.seconds, 0)
   132	                self.assertIn("Test string that has not been stripped.", stripped)
   133	                self.assertNotIn("<", stripped)
   134	
   135	    def test_strip_spaces_between_tags(self):
   136	        # Strings that should come out untouched.
   137	        items = (" <adf>", "<adf> ", " </adf> ", " <f> x</f>")
   138	        for value in items:
   139	            with self.subTest(value=value):
   140	                self.check_output(strip_spaces_between_tags, value)
   141	                self.check_output(strip_spaces_between_tags, lazystr(value))
   142	
   143	        # Strings that have spaces to strip.
   144	        items = (
   145	            ("<d> </d>", "<d></d>"),
   146	            ("<p>hello </p>\n<p> world</p>", "<p>hello </p><p> world</p>"),
   147	            ("\n<p>\t</p>\n<p> </p>\n", "\n<p></p><p></p>\n"),
   148	        )
   149	        for value, output in items:
   150	            with self.subTest(value=value, output=output):
   151	                self.check_output(strip_spaces_between_tags, value, output)
   152	                self.check_output(strip_spaces_between_tags, lazystr(value), output)
   153	
   154	    def test_escapejs(self):
   155	        items = (
   156	            (
   157	                "\"double quotes\" and 'single quotes'",
   158	                "\\u0022double quotes\\u0022 and \\u0027single quotes\\u0027",
   159	            ),
   160	            (r"\ : backslashes, too", "\\u005C : backslashes, too"),
   161	            (
   162	                "and lots of whitespace: \r\n\t\v\f\b",
   163	                "and lots of whitespace: \\u000D\\u000A\\u0009\\u000B\\u000C\\u0008",
   164	            ),
   165	            (
   166	                r"<script>and this</script>",
   167	                "\\u003Cscript\\u003Eand this\\u003C/script\\u003E",
   168	            ),
   169	            (
   170	                "paragraph separator:\u2029and line separator:\u2028",
   171	                "paragraph separator:\\u2029and line separator:\\u2028",
   172	            ),
   173	            ("`", "\\u0060"),
   174	        )
   175	        for value, output in items:
   176	            with self.subTest(value=value, output=output):
   177	                self.check_output(escapejs, value, output)
   178	                self.check_output(escapejs, lazystr(value), output)
   179	
   180	    def test_json_script(self):
   181	        tests = (
   182	            # "<", ">" and "&" are quoted inside JSON strings
   183	            (
   184	                (
   185	                    "&<>",
   186	                    '<script id="test_id" type="application/json">'
   187	                    '"\\u0026\\u003C\\u003E"</script>',
   188	                )
   189	            ),
   190	            # "<", ">" and "&" are quoted inside JSON objects
   191	            (
   192	                {"a": "<script>test&ing</script>"},
   193	                '<script id="test_id" type="application/json">'
   194	                '{"a": "\\u003Cscript\\u003Etest\\u0026ing\\u003C/script\\u003E"}'
   195	                "</script>",
   196	            ),
   197	            # Lazy strings are quoted
   198	            (
   199	                lazystr("&<>"),
   200	                '<script id="test_id" type="application/json">"\\u0026\\u003C\\u003E"'
   201	                "</script>",
   202	            ),
   203	            (
   204	                {"a": lazystr("<script>test&ing</script>")},
   205	                '<script id="test_id" type="application/json">'
   206	                '{"a": "\\u003Cscript\\u003Etest\\u0026ing\\u003C/script\\u003E"}'
   207	                "</script>",
   208	            ),
   209	        )
   210	        for arg, expected in tests:
   211	            with self.subTest(arg=arg):
   212	                self.assertEqual(json_script(arg, "test_id"), expected)
   213	
   214	    def test_json_script_without_id(self):
   215	        self.assertHTMLEqual(
   216	            json_script({"key": "value"}),
   217	            '<script type="application/json">{"key": "value"}</script>',
   218	        )
   219	
   220	    def test_smart_urlquote(self):
   221	        items = (
   222	            ("http://öäü.com/", "http://xn--4ca9at.com/"),
   223	            ("http://öäü.com/öäü/", "http://xn--4ca9at.com/%C3%B6%C3%A4%C3%BC/"),
   224	            # Everything unsafe is quoted, !*'();:@&=+$,/?#[]~ is considered
   225	            # safe as per RFC.
   226	            (
   227	                "http://example.com/path/öäü/",
   228	                "http://example.com/path/%C3%B6%C3%A4%C3%BC/",
   229	            ),
   230	            ("http://example.com/%C3%B6/ä/", "http://example.com/%C3%B6/%C3%A4/"),
   231	            ("http://example.com/?x=1&y=2+3&z=", "http://example.com/?x=1&y=2+3&z="),
   232	            ("http://example.com/?x=<>\"'", "http://example.com/?x=%3C%3E%22%27"),
   233	            (
   234	                "http://example.com/?q=http://example.com/?x=1%26q=django",
   235	                "http://example.com/?q=http%3A%2F%2Fexample.com%2F%3Fx%3D1%26q%3D"
   236	                "django",
   237	            ),
   238	            (
   239	                "http://example.com/?q=http%3A%2F%2Fexample.com%2F%3Fx%3D1%26q%3D"
   240	                "django",
   241	                "http://example.com/?q=http%3A%2F%2Fexample.com%2F%3Fx%3D1%26q%3D"
   242	                "django",
   243	            ),
   244	            ("http://.www.f oo.bar/", "http://.www.f%20oo.bar/"),
   245	        )
   246	        # IDNs are properly quoted
   247	        for value, output in items:
   248	            with self.subTest(value=value, output=output):
   249	                self.assertEqual(smart_urlquote(value), output)
   250	
   251	    def test_conditional_escape(self):
   252	        s = "<h1>interop</h1>"
   253	        self.assertEqual(conditional_escape(s), "&lt;h1&gt;interop&lt;/h1&gt;")
   254	        self.assertEqual(conditional_escape(mark_safe(s)), s)
   255	        self.assertEqual(conditional_escape(lazystr(mark_safe(s))), s)
   256	
   257	    def test_html_safe(self):
   258	        @html_safe
   259	        class HtmlClass:
   260	            def __str__(self):
   261	                return "<h1>I'm a html class!</h1>"
   262	
   263	        html_obj = HtmlClass()
   264	        self.assertTrue(hasattr(HtmlClass, "__html__"))
   265	        self.assertTrue(hasattr(html_obj, "__html__"))
   266	        self.assertEqual(str(html_obj), html_obj.__html__())
   267	
   268	    def test_html_safe_subclass(self):
   269	        class BaseClass:
   270	            def __html__(self):
   271	                # defines __html__ on its own
   272	                return "some html content"
   273	
   274	            def __str__(self):
   275	                return "some non html content"
   276	
   277	        @html_safe
   278	        class Subclass(BaseClass):
   279	            def __str__(self):
   280	                # overrides __str__ and is marked as html_safe
   281	                return "some html safe content"
   282	
   283	        subclass_obj = Subclass()
   284	        self.assertEqual(str(subclass_obj), subclass_obj.__html__())
   285	
   286	    def test_html_safe_defines_html_error(self):
   287	        msg = "can't apply @html_safe to HtmlClass because it defines __html__()."
   288	        with self.assertRaisesMessage(ValueError, msg):
   289	
   290	            @html_safe
   291	            class HtmlClass:
   292	                def __html__(self):
   293	                    return "<h1>I'm a html class!</h1>"
   294	
   295	    def test_html_safe_doesnt_define_str(self):
   296	        msg = "can't apply @html_safe to HtmlClass because it doesn't define __str__()."
   297	        with self.assertRaisesMessage(ValueError, msg):
   298	
   299	            @html_safe
   300	            class HtmlClass:
   301	                pass
   302	
   303	    def test_urlize(self):
   304	        tests = (
   305	            (
   306	                "Search for google.com/?q=! and see.",
   307	                'Search for <a href="http://google.com/?q=">google.com/?q=</a>! and '
   308	                "see.",
   309	            ),
   310	            (
   311	                "Search for google.com/?q=1&lt! and see.",
   312	                'Search for <a href="http://google.com/?q=1%3C">google.com/?q=1&lt'
   313	                "</a>! and see.",
   314	            ),
   315	            (
   316	                lazystr("Search for google.com/?q=!"),
   317	                'Search for <a href="http://google.com/?q=">google.com/?q=</a>!',
   318	            ),
   319	            ("foo@example.com", '<a href="mailto:foo@example.com">foo@example.com</a>'),
   320	        )
   321	        for value, output in tests:
   322	            with self.subTest(value=value):
   323	                self.assertEqual(urlize(value), output)
   324	
   325	    def test_urlize_unchanged_inputs(self):
   326	        tests = (
   327	            ("a" + "@a" * 50000) + "a",  # simple_email_re catastrophic test
   328	            ("a" + "." * 1000000) + "a",  # trailing_punctuation catastrophic test
   329	            "foo@",
   330	            "@foo.com",
   331	            "foo@.example.com",
   332	            "foo@localhost",
   333	            "foo@localhost.",
   334	        )
   335	        for value in tests:
   336	            with self.subTest(value=value):
   337	                self.assertEqual(urlize(value), value)
   338
```

---

## STEP 4

### RESPONSE
```
Let's also check the template filter for `json_script` since it was mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/tests/template_tests/filter_tests/test_json_script.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/tests/template_tests/filter_tests/test_json_script.py:
     1	from django.test import SimpleTestCase
     2	
     3	from ..utils import setup
     4	
     5	
     6	class JsonScriptTests(SimpleTestCase):
     7	    @setup({"json-tag01": '{{ value|json_script:"test_id" }}'})
     8	    def test_basic(self):
     9	        output = self.engine.render_to_string(
    10	            "json-tag01", {"value": {"a": "testing\r\njson 'string\" <b>escaping</b>"}}
    11	        )
    12	        self.assertEqual(
    13	            output,
    14	            '<script id="test_id" type="application/json">'
    15	            '{"a": "testing\\r\\njson \'string\\" '
    16	            '\\u003Cb\\u003Eescaping\\u003C/b\\u003E"}'
    17	            "</script>",
    18	        )
    19	
    20	    @setup({"json-tag02": "{{ value|json_script }}"})
    21	    def test_without_id(self):
    22	        output = self.engine.render_to_string("json-tag02", {"value": {}})
    23	        self.assertEqual(output, '<script type="application/json">{}</script>')
    24
```

---

## STEP 5

### RESPONSE
```
Let's also look at the template filter implementation:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "json_script" | grep -v "test"
```

---

## STEP 6

### RESPONSE
```
Let's try a more general search:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "json_script" | sort
```

### OBSERVATION
```
/testbed/django/template/defaultfilters.py
/testbed/django/utils/html.py
/testbed/tests/template_tests/filter_tests/test_json_script.py
/testbed/tests/utils_tests/test_html.py
```

---

## STEP 7

### RESPONSE
```
Let's check the template filter implementation:
```

### ACTION
```
str_replace_editor view /testbed/django/template/defaultfilters.py  --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/template/defaultfilters.py:
     1	"""Default variable filters."""
     2	import random as random_module
     3	import re
     4	import types
     5	from decimal import ROUND_HALF_UP, Context, Decimal, InvalidOperation
     6	from functools import wraps
     7	from inspect import unwrap
     8	from operator import itemgetter
     9	from pprint import pformat
    10	from urllib.parse import quote
    11	
    12	from django.utils import formats
    13	from django.utils.dateformat import format, time_format
    14	from django.utils.encoding import iri_to_uri
    15	from django.utils.html import avoid_wrapping, conditional_escape, escape, escapejs
    16	from django.utils.html import json_script as _json_script
    17	from django.utils.html import linebreaks, strip_tags
    18	from django.utils.html import urlize as _urlize
    19	from django.utils.safestring import SafeData, mark_safe
    20	from django.utils.text import Truncator, normalize_newlines, phone2numeric
    21	from django.utils.text import slugify as _slugify
    22	from django.utils.text import wrap
    23	from django.utils.timesince import timesince, timeuntil
    24	from django.utils.translation import gettext, ngettext
    25	
    26	from .base import VARIABLE_ATTRIBUTE_SEPARATOR
    27	from .library import Library
    28	
    29	register = Library()
    30	
    31	
    32	#######################
    33	# STRING DECORATOR    #
    34	#######################
    35	
    36	
    37	def stringfilter(func):
    38	    """
    39	    Decorator for filters which should only receive strings. The object
    40	    passed as the first positional argument will be converted to a string.
    41	    """
    42	
    43	    @wraps(func)
    44	    def _dec(first, *args, **kwargs):
    45	        first = str(first)
    46	        result = func(first, *args, **kwargs)
    47	        if isinstance(first, SafeData) and getattr(unwrap(func), "is_safe", False):
    48	            result = mark_safe(result)
    49	        return result
    50
```

---

## STEP 8

### ACTION
```
grep -n "json_script" /testbed/django/template/defaultfilters.py
```

### OBSERVATION
```
16:from django.utils.html import json_script as _json_script
85:def json_script(value, element_id=None):
90:    return _json_script(value, element_id)
```

---

## STEP 9

### ACTION
```
str_replace_editor view /testbed/django/template/defaultfilters.py  --view_range 80 95
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/template/defaultfilters.py:
    80	    """Hex encode characters for use in JavaScript strings."""
    81	    return escapejs(value)
    82	
    83	
    84	@register.filter(is_safe=True)
    85	def json_script(value, element_id=None):
    86	    """
    87	    Output value JSON-encoded, wrapped in a <script type="application/json">
    88	    tag (with an optional id).
    89	    """
    90	    return _json_script(value, element_id)
    91	
    92	
    93	@register.filter(is_safe=True)
    94	def floatformat(text, arg=-1):
    95	    """
```

---

## STEP 10

### RESPONSE
```
Now I have a good understanding of the code. The PR description asks to add an encoder parameter to `django.utils.html.json_script()`. Currently, the function uses `DjangoJSONEncoder` as a hardcoded encoder class.

Let's create a script to reproduce the current behavior and demonstrate the need for a custom encoder:
```

### ACTION
```
str_replace_editor create /testbed/reproduce.py --file_text 'import json
from datetime import datetime
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder

# Create a custom JSON encoder
class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('"'"'%Y-%m-%d %H:%M:%S (custom format)'"'"')
        return super().default(obj)

# Create a test object with a datetime
test_data = {
    '"'"'name'"'"': '"'"'Test'"'"',
    '"'"'date'"'"': datetime.now(),
}

# Current behavior - uses DjangoJSONEncoder
print("Current behavior:")
print(json_script(test_data, '"'"'test-id'"'"'))

# Desired behavior - should be able to use a custom encoder
# This will fail because json_script doesn'"'"'t accept an encoder parameter
try:
    print("\nDesired behavior:")
    # This line will fail because json_script doesn'"'"'t accept an encoder parameter
    print(json_script(test_data, '"'"'test-id'"'"', encoder=CustomJSONEncoder))
except TypeError as e:
    print(f"Error: {e}")

# For comparison, show how it would look with the custom encoder
print("\nWith custom encoder (direct json.dumps):")
json_str = json.dumps(test_data, cls=CustomJSONEncoder)
print(f'"'"'<script id="test-id" type="application/json">{json_str}</script>'"'"')'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce.py
```

---

## STEP 11

### RESPONSE
```
Let's run the script to see the current behavior:
```

### ACTION
```
cd /testbed && python reproduce.py
```

### OBSERVATION
```
Current behavior:
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19T20:15:11.864"}</script>

Desired behavior:
Error: json_script() got an unexpected keyword argument 'encoder'

With custom encoder (direct json.dumps):
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19 20:15:11 (custom format)"}</script>
```

---

## STEP 12

### RESPONSE
```
Now, let's modify the `json_script` function in `django.utils.html.py` to accept an encoder parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/html.py   --old_str 'def json_script(value, element_id=None):
    """
    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    """
    from django.core.serializers.json import DjangoJSONEncoder

    json_str = json.dumps(value, cls=DjangoJSONEncoder).translate(_json_script_escapes)
    if element_id:
        template = '"'"'<script id="{}" type="application/json">{}</script>'"'"'
        args = (element_id, mark_safe(json_str))
    else:
        template = '"'"'<script type="application/json">{}</script>'"'"'
        args = (mark_safe(json_str),)
    return format_html(template, *args)' --new_str 'def json_script(value, element_id=None, encoder=None):
    """
    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    
    The encoder parameter allows specifying a custom JSON encoder class to be used
    for serializing the value to JSON.
    """
    from django.core.serializers.json import DjangoJSONEncoder

    if encoder is None:
        encoder = DjangoJSONEncoder
    
    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
    if element_id:
        template = '"'"'<script id="{}" type="application/json">{}</script>'"'"'
        args = (element_id, mark_safe(json_str))
    else:
        template = '"'"'<script type="application/json">{}</script>'"'"'
        args = (mark_safe(json_str),)
    return format_html(template, *args)'
```

### OBSERVATION
```
The file /testbed/django/utils/html.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/html.py:
    57	    ord("<"): "\\u003C",
    58	    ord("&"): "\\u0026",
    59	}
    60	
    61	
    62	def json_script(value, element_id=None, encoder=None):
    63	    """
    64	    Escape all the HTML/XML special characters with their unicode escapes, so
    65	    value is safe to be output anywhere except for inside a tag attribute. Wrap
    66	    the escaped JSON in a script tag.
    67	    
    68	    The encoder parameter allows specifying a custom JSON encoder class to be used
    69	    for serializing the value to JSON.
    70	    """
    71	    from django.core.serializers.json import DjangoJSONEncoder
    72	
    73	    if encoder is None:
    74	        encoder = DjangoJSONEncoder
    75	    
    76	    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
    77	    if element_id:
    78	        template = '<script id="{}" type="application/json">{}</script>'
    79	        args = (element_id, mark_safe(json_str))
    80	    else:
    81	        template = '<script type="application/json">{}</script>'
    82	        args = (mark_safe(json_str),)
    83	    return format_html(template, *args)
    84	
    85	
    86	def conditional_escape(text):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 13

### RESPONSE
```
Now, we also need to update the template filter to pass the encoder parameter:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/template/defaultfilters.py   --old_str '@register.filter(is_safe=True)
def json_script(value, element_id=None):
    """
    Output value JSON-encoded, wrapped in a <script type="application/json">
    tag (with an optional id).
    """
    return _json_script(value, element_id)' --new_str '@register.filter(is_safe=True)
def json_script(value, element_id=None):
    """
    Output value JSON-encoded, wrapped in a <script type="application/json">
    tag (with an optional id).
    
    To use a custom JSON encoder, use the json_script function from django.utils.html directly.
    """
    return _json_script(value, element_id)'
```

### OBSERVATION
```
The file /testbed/django/template/defaultfilters.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/template/defaultfilters.py:
    79	def escapejs_filter(value):
    80	    """Hex encode characters for use in JavaScript strings."""
    81	    return escapejs(value)
    82	
    83	
    84	@register.filter(is_safe=True)
    85	def json_script(value, element_id=None):
    86	    """
    87	    Output value JSON-encoded, wrapped in a <script type="application/json">
    88	    tag (with an optional id).
    89	    
    90	    To use a custom JSON encoder, use the json_script function from django.utils.html directly.
    91	    """
    92	    return _json_script(value, element_id)
    93	
    94	
    95	@register.filter(is_safe=True)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 14

### RESPONSE
```
Now let's update our reproduction script to test the new functionality:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce.py   --old_str 'import json
from datetime import datetime
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder

# Create a custom JSON encoder
class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('"'"'%Y-%m-%d %H:%M:%S (custom format)'"'"')
        return super().default(obj)

# Create a test object with a datetime
test_data = {
    '"'"'name'"'"': '"'"'Test'"'"',
    '"'"'date'"'"': datetime.now(),
}

# Current behavior - uses DjangoJSONEncoder
print("Current behavior:")
print(json_script(test_data, '"'"'test-id'"'"'))

# Desired behavior - should be able to use a custom encoder
# This will fail because json_script doesn'"'"'t accept an encoder parameter
try:
    print("\nDesired behavior:")
    # This line will fail because json_script doesn'"'"'t accept an encoder parameter
    print(json_script(test_data, '"'"'test-id'"'"', encoder=CustomJSONEncoder))
except TypeError as e:
    print(f"Error: {e}")

# For comparison, show how it would look with the custom encoder
print("\nWith custom encoder (direct json.dumps):")
json_str = json.dumps(test_data, cls=CustomJSONEncoder)
print(f'"'"'<script id="test-id" type="application/json">{json_str}</script>'"'"')' --new_str 'import json
from datetime import datetime
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder

# Create a custom JSON encoder
class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('"'"'%Y-%m-%d %H:%M:%S (custom format)'"'"')
        return super().default(obj)

# Create a test object with a datetime
test_data = {
    '"'"'name'"'"': '"'"'Test'"'"',
    '"'"'date'"'"': datetime.now(),
}

# Default behavior - uses DjangoJSONEncoder
print("Default behavior (using DjangoJSONEncoder):")
print(json_script(test_data, '"'"'test-id'"'"'))

# New behavior - using a custom encoder
print("\nNew behavior (using CustomJSONEncoder):")
print(json_script(test_data, '"'"'test-id'"'"', encoder=CustomJSONEncoder))

# Edge case - passing None as encoder should use DjangoJSONEncoder
print("\nEdge case - passing None as encoder:")
print(json_script(test_data, '"'"'test-id'"'"', encoder=None))

# Edge case - passing json.JSONEncoder
print("\nEdge case - using standard json.JSONEncoder:")
try:
    print(json_script(test_data, '"'"'test-id'"'"', encoder=json.JSONEncoder))
except TypeError as e:
    print(f"Error with standard JSONEncoder: {e}")
    print("This is expected because the standard JSONEncoder can'"'"'t handle datetime objects.")'
```

### OBSERVATION
```
The file /testbed/reproduce.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce.py:
     1	import json
     2	from datetime import datetime
     3	from django.utils.html import json_script
     4	from django.core.serializers.json import DjangoJSONEncoder
     5	
     6	# Create a custom JSON encoder
     7	class CustomJSONEncoder(DjangoJSONEncoder):
     8	    def default(self, obj):
     9	        if isinstance(obj, datetime):
    10	            return obj.strftime('%Y-%m-%d %H:%M:%S (custom format)')
    11	        return super().default(obj)
    12	
    13	# Create a test object with a datetime
    14	test_data = {
    15	    'name': 'Test',
    16	    'date': datetime.now(),
    17	}
    18	
    19	# Default behavior - uses DjangoJSONEncoder
    20	print("Default behavior (using DjangoJSONEncoder):")
    21	print(json_script(test_data, 'test-id'))
    22	
    23	# New behavior - using a custom encoder
    24	print("\nNew behavior (using CustomJSONEncoder):")
    25	print(json_script(test_data, 'test-id', encoder=CustomJSONEncoder))
    26	
    27	# Edge case - passing None as encoder should use DjangoJSONEncoder
    28	print("\nEdge case - passing None as encoder:")
    29	print(json_script(test_data, 'test-id', encoder=None))
    30	
    31	# Edge case - passing json.JSONEncoder
    32	print("\nEdge case - using standard json.JSONEncoder:")
    33	try:
    34	    print(json_script(test_data, 'test-id', encoder=json.JSONEncoder))
    35	except TypeError as e:
    36	    print(f"Error with standard JSONEncoder: {e}")
    37	    print("This is expected because the standard JSONEncoder can't handle datetime objects.")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 15

### RESPONSE
```
Let's run the updated script to test our changes:
```

### ACTION
```
cd /testbed && python reproduce.py
```

### OBSERVATION
```
Default behavior (using DjangoJSONEncoder):
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19T20:15:44.280"}</script>

New behavior (using CustomJSONEncoder):
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19 20:15:44 (custom format)"}</script>

Edge case - passing None as encoder:
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19T20:15:44.280"}</script>

Edge case - using standard json.JSONEncoder:
Error with standard JSONEncoder: Object of type datetime is not JSON serializable
This is expected because the standard JSONEncoder can't handle datetime objects.
```

---

## STEP 16

### RESPONSE
```
Great! Our implementation is working as expected. The function now accepts a custom encoder parameter, and it falls back to the DjangoJSONEncoder when no encoder is provided or when None is passed.

Let's make sure we haven't broken any existing tests by running the relevant test files:
```

### ACTION
```
cd /testbed && python -m django test tests.utils_tests.test_html.TestUtilsHtml.test_json_script tests.template_tests.filter_tests.test_json_script
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "/opt/miniconda3/envs/testbed/lib/python3.9/runpy.py", line 197, in _run_module_as_main
      return _run_code(code, main_globals, None,
    File "/opt/miniconda3/envs/testbed/lib/python3.9/runpy.py", line 87, in _run_code
      exec(code, run_globals)
    File "/testbed/django/__main__.py", line 9, in <module>
      management.execute_from_command_line()
    File "/testbed/django/core/management/__init__.py", line 446, in execute_from_command_line
      utility.execute()
    File "/testbed/django/core/management/__init__.py", line 440, in execute
      self.fetch_command(subcommand).run_from_argv(self.argv)
    File "/testbed/django/core/management/commands/test.py", line 24, in run_from_argv
      super().run_from_argv(argv)
    File "/testbed/django/core/management/base.py", line 394, in run_from_argv
      parser = self.create_parser(argv[0], argv[1])
    File "/testbed/django/core/management/base.py", line 357, in create_parser
      self.add_arguments(parser)
    File "/testbed/django/core/management/commands/test.py", line 54, in add_arguments
      test_runner_class = get_runner(settings, self.test_runner)
    File "/testbed/django/test/utils.py", line 387, in get_runner
      test_runner_class = test_runner_class or settings.TEST_RUNNER
    File "/testbed/django/conf/__init__.py", line 92, in __getattr__
      self._setup(name)
    File "/testbed/django/conf/__init__.py", line 72, in _setup
      raise ImproperlyConfigured(
  django.core.exceptions.ImproperlyConfigured: Requested setting TEST_RUNNER, but settings are not configured. You must either define the environment variable DJANGO_SETTINGS_MODULE or call settings.configure() before accessing settings.
```

---

## STEP 17

### RESPONSE
```
It seems we need to set up a proper Django test environment. Let's create a simple test script instead:
```

### ACTION
```
str_replace_editor create /testbed/test_json_script.py --file_text 'import unittest
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder
import json

class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, str) and obj == "CUSTOM_VALUE":
            return "ENCODED_CUSTOM_VALUE"
        return super().default(obj)

class JsonScriptTests(unittest.TestCase):
    def test_default_encoder(self):
        """Test that json_script works with the default encoder"""
        value = {"key": "value"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id"), expected)
    
    def test_custom_encoder(self):
        """Test that json_script works with a custom encoder"""
        value = {"key": "CUSTOM_VALUE"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id", encoder=CustomJSONEncoder), expected)
    
    def test_none_encoder(self):
        """Test that json_script works when encoder is None"""
        value = {"key": "value"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id", encoder=None), expected)
    
    def test_without_id(self):
        """Test that json_script works without an ID"""
        value = {"key": "value"}
        expected = '"'"'<script type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value), expected)
        
    def test_without_id_custom_encoder(self):
        """Test that json_script works without an ID but with a custom encoder"""
        value = {"key": "CUSTOM_VALUE"}
        expected = '"'"'<script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'"'"'
        self.assertEqual(json_script(value, encoder=CustomJSONEncoder), expected)

if __name__ == "__main__":
    unittest.main()'
```

### OBSERVATION
```
File created successfully at: /testbed/test_json_script.py
```

---

## STEP 18

### RESPONSE
```
Let's run our test script:
```

### ACTION
```
cd /testbed && python test_json_script.py
```

### OBSERVATION
```
ERROR:
  F...F
  ======================================================================
  FAIL: test_custom_encoder (__main__.JsonScriptTests)
  Test that json_script works with a custom encoder
  ----------------------------------------------------------------------
  Traceback (most recent call last):
    File "/testbed/test_json_script.py", line 23, in test_custom_encoder
      self.assertEqual(json_script(value, "test-id", encoder=CustomJSONEncoder), expected)
  AssertionError: '<scr[19 chars]pe="application/json">{"key": "CUSTOM_VALUE"}</script>' != '<scr[19 chars]pe="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'
  
  ======================================================================
  FAIL: test_without_id_custom_encoder (__main__.JsonScriptTests)
  Test that json_script works without an ID but with a custom encoder
  ----------------------------------------------------------------------
  Traceback (most recent call last):
    File "/testbed/test_json_script.py", line 41, in test_without_id_custom_encoder
      self.assertEqual(json_script(value, encoder=CustomJSONEncoder), expected)
  AssertionError: '<script type="application/json">{"key": "CUSTOM_VALUE"}</script>' != '<script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'
  
  ----------------------------------------------------------------------
  Ran 5 tests in 0.001s
  
  FAILED (failures=2)
```

---

## STEP 19

### RESPONSE
```
It looks like our custom encoder isn't being used correctly. Let's fix our implementation:
```

### ACTION
```
str_replace_editor view /testbed/test_json_script.py  --view_range 1 15
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/test_json_script.py:
     1	import unittest
     2	from django.utils.html import json_script
     3	from django.core.serializers.json import DjangoJSONEncoder
     4	import json
     5	
     6	class CustomJSONEncoder(DjangoJSONEncoder):
     7	    def default(self, obj):
     8	        if isinstance(obj, str) and obj == "CUSTOM_VALUE":
     9	            return "ENCODED_CUSTOM_VALUE"
    10	        return super().default(obj)
    11	
    12	class JsonScriptTests(unittest.TestCase):
    13	    def test_default_encoder(self):
    14	        """Test that json_script works with the default encoder"""
    15	        value = {"key": "value"}
```

---

## STEP 20

### RESPONSE
```
The issue is that our custom encoder is not being applied correctly. Let's debug by printing the JSON string before it's wrapped in the script tag:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/html.py   --old_str 'def json_script(value, element_id=None, encoder=None):
    """
    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    
    The encoder parameter allows specifying a custom JSON encoder class to be used
    for serializing the value to JSON.
    """
    from django.core.serializers.json import DjangoJSONEncoder

    if encoder is None:
        encoder = DjangoJSONEncoder
    
    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
    if element_id:
        template = '"'"'<script id="{}" type="application/json">{}</script>'"'"'
        args = (element_id, mark_safe(json_str))
    else:
        template = '"'"'<script type="application/json">{}</script>'"'"'
        args = (mark_safe(json_str),)
    return format_html(template, *args)' --new_str 'def json_script(value, element_id=None, encoder=None):
    """
    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    
    The encoder parameter allows specifying a custom JSON encoder class to be used
    for serializing the value to JSON.
    """
    from django.core.serializers.json import DjangoJSONEncoder

    if encoder is None:
        encoder = DjangoJSONEncoder
    
    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
    if element_id:
        template = '"'"'<script id="{}" type="application/json">{}</script>'"'"'
        args = (element_id, mark_safe(json_str))
    else:
        template = '"'"'<script type="application/json">{}</script>'"'"'
        args = (mark_safe(json_str),)
    return format_html(template, *args)'
```

### OBSERVATION
```
No replacement was performed, old_str `def json_script(value, element_id=None, encoder=None):
    """
    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    
    The encoder parameter allows specifying a custom JSON encoder class to be used
    for serializing the value to JSON.
    """
    from django.core.serializers.json import DjangoJSONEncoder

    if encoder is None:
        encoder = DjangoJSONEncoder
    
    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
    if element_id:
        template = '<script id="{}" type="application/json">{}</script>'
        args = (element_id, mark_safe(json_str))
    else:
        template = '<script type="application/json">{}</script>'
        args = (mark_safe(json_str),)
    return format_html(template, *args)` is the same as new_str `def json_script(value, element_id=None, encoder=None):
    """
    Escape all the HTML/XML special characters with their unicode escapes, so
    value is safe to be output anywhere except for inside a tag attribute. Wrap
    the escaped JSON in a script tag.
    
    The encoder parameter allows specifying a custom JSON encoder class to be used
    for serializing the value to JSON.
    """
    from django.core.serializers.json import DjangoJSONEncoder

    if encoder is None:
        encoder = DjangoJSONEncoder
    
    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
    if element_id:
        template = '<script id="{}" type="application/json">{}</script>'
        args = (element_id, mark_safe(json_str))
    else:
        template = '<script type="application/json">{}</script>'
        args = (mark_safe(json_str),)
    return format_html(template, *args)`.
```

---

## STEP 21

### RESPONSE
```
Let's modify our test script to better understand what's happening:
```

### ACTION
```
str_replace_editor str_replace /testbed/test_json_script.py   --old_str 'import unittest
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder
import json

class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, str) and obj == "CUSTOM_VALUE":
            return "ENCODED_CUSTOM_VALUE"
        return super().default(obj)

class JsonScriptTests(unittest.TestCase):
    def test_default_encoder(self):
        """Test that json_script works with the default encoder"""
        value = {"key": "value"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id"), expected)
    
    def test_custom_encoder(self):
        """Test that json_script works with a custom encoder"""
        value = {"key": "CUSTOM_VALUE"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id", encoder=CustomJSONEncoder), expected)
    
    def test_none_encoder(self):
        """Test that json_script works when encoder is None"""
        value = {"key": "value"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id", encoder=None), expected)
    
    def test_without_id(self):
        """Test that json_script works without an ID"""
        value = {"key": "value"}
        expected = '"'"'<script type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value), expected)
        
    def test_without_id_custom_encoder(self):
        """Test that json_script works without an ID but with a custom encoder"""
        value = {"key": "CUSTOM_VALUE"}
        expected = '"'"'<script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'"'"'
        self.assertEqual(json_script(value, encoder=CustomJSONEncoder), expected)

if __name__ == "__main__":
    unittest.main()' --new_str 'import unittest
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder
import json

class CustomJSONEncoder(json.JSONEncoder):
    def encode(self, obj):
        if isinstance(obj, dict) and obj.get("key") == "CUSTOM_VALUE":
            return '"'"'{"key": "ENCODED_CUSTOM_VALUE"}'"'"'
        return super().encode(obj)

# Test direct JSON encoding to verify our custom encoder works
test_value = {"key": "CUSTOM_VALUE"}
print("Direct JSON encoding test:")
print(f"Standard encoder: {json.dumps(test_value)}")
print(f"Custom encoder: {json.dumps(test_value, cls=CustomJSONEncoder)}")

class JsonScriptTests(unittest.TestCase):
    def test_default_encoder(self):
        """Test that json_script works with the default encoder"""
        value = {"key": "value"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id"), expected)
    
    def test_custom_encoder(self):
        """Test that json_script works with a custom encoder"""
        value = {"key": "CUSTOM_VALUE"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'"'"'
        result = json_script(value, "test-id", encoder=CustomJSONEncoder)
        print(f"\nExpected: {expected}")
        print(f"Result: {result}")
        self.assertEqual(result, expected)
    
    def test_none_encoder(self):
        """Test that json_script works when encoder is None"""
        value = {"key": "value"}
        expected = '"'"'<script id="test-id" type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value, "test-id", encoder=None), expected)
    
    def test_without_id(self):
        """Test that json_script works without an ID"""
        value = {"key": "value"}
        expected = '"'"'<script type="application/json">{"key": "value"}</script>'"'"'
        self.assertEqual(json_script(value), expected)
        
    def test_without_id_custom_encoder(self):
        """Test that json_script works without an ID but with a custom encoder"""
        value = {"key": "CUSTOM_VALUE"}
        expected = '"'"'<script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'"'"'
        result = json_script(value, encoder=CustomJSONEncoder)
        print(f"\nExpected (no id): {expected}")
        print(f"Result (no id): {result}")
        self.assertEqual(result, expected)

if __name__ == "__main__":
    unittest.main()'
```

### OBSERVATION
```
The file /testbed/test_json_script.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/test_json_script.py:
     1	import unittest
     2	from django.utils.html import json_script
     3	from django.core.serializers.json import DjangoJSONEncoder
     4	import json
     5	
     6	class CustomJSONEncoder(json.JSONEncoder):
     7	    def encode(self, obj):
     8	        if isinstance(obj, dict) and obj.get("key") == "CUSTOM_VALUE":
     9	            return '{"key": "ENCODED_CUSTOM_VALUE"}'
    10	        return super().encode(obj)
    11	
    12	# Test direct JSON encoding to verify our custom encoder works
    13	test_value = {"key": "CUSTOM_VALUE"}
    14	print("Direct JSON encoding test:")
    15	print(f"Standard encoder: {json.dumps(test_value)}")
    16	print(f"Custom encoder: {json.dumps(test_value, cls=CustomJSONEncoder)}")
    17	
    18	class JsonScriptTests(unittest.TestCase):
    19	    def test_default_encoder(self):
    20	        """Test that json_script works with the default encoder"""
    21	        value = {"key": "value"}
    22	        expected = '<script id="test-id" type="application/json">{"key": "value"}</script>'
    23	        self.assertEqual(json_script(value, "test-id"), expected)
    24	    
    25	    def test_custom_encoder(self):
    26	        """Test that json_script works with a custom encoder"""
    27	        value = {"key": "CUSTOM_VALUE"}
    28	        expected = '<script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'
    29	        result = json_script(value, "test-id", encoder=CustomJSONEncoder)
    30	        print(f"\nExpected: {expected}")
    31	        print(f"Result: {result}")
    32	        self.assertEqual(result, expected)
    33	    
    34	    def test_none_encoder(self):
    35	        """Test that json_script works when encoder is None"""
    36	        value = {"key": "value"}
    37	        expected = '<script id="test-id" type="application/json">{"key": "value"}</script>'
    38	        self.assertEqual(json_script(value, "test-id", encoder=None), expected)
    39	    
    40	    def test_without_id(self):
    41	        """Test that json_script works without an ID"""
    42	        value = {"key": "value"}
    43	        expected = '<script type="application/json">{"key": "value"}</script>'
    44	        self.assertEqual(json_script(value), expected)
    45	        
    46	    def test_without_id_custom_encoder(self):
    47	        """Test that json_script works without an ID but with a custom encoder"""
    48	        value = {"key": "CUSTOM_VALUE"}
    49	        expected = '<script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'
    50	        result = json_script(value, encoder=CustomJSONEncoder)
    51	        print(f"\nExpected (no id): {expected}")
    52	        print(f"Result (no id): {result}")
    53	        self.assertEqual(result, expected)
    54	
    55	if __name__ == "__main__":
    56	    unittest.main()
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 22

### RESPONSE
```
Let's run the updated test script:
```

### ACTION
```
cd /testbed && python test_json_script.py
```

### OBSERVATION
```
Direct JSON encoding test:
Standard encoder: {"key": "CUSTOM_VALUE"}
Custom encoder: {"key": "ENCODED_CUSTOM_VALUE"}

Expected: <script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>
Result: <script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>
....
Expected (no id): <script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>
Result (no id): <script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>
.
----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
```

---

## STEP 23

### RESPONSE
```
Great! Our implementation is now working correctly. The issue was with our test case - we needed to override the `encode` method of the JSONEncoder rather than the `default` method for our specific test case.

Let's update our reproduction script to demonstrate the functionality more clearly:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce.py   --old_str 'import json
from datetime import datetime
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder

# Create a custom JSON encoder
class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('"'"'%Y-%m-%d %H:%M:%S (custom format)'"'"')
        return super().default(obj)

# Create a test object with a datetime
test_data = {
    '"'"'name'"'"': '"'"'Test'"'"',
    '"'"'date'"'"': datetime.now(),
}

# Default behavior - uses DjangoJSONEncoder
print("Default behavior (using DjangoJSONEncoder):")
print(json_script(test_data, '"'"'test-id'"'"'))

# New behavior - using a custom encoder
print("\nNew behavior (using CustomJSONEncoder):")
print(json_script(test_data, '"'"'test-id'"'"', encoder=CustomJSONEncoder))

# Edge case - passing None as encoder should use DjangoJSONEncoder
print("\nEdge case - passing None as encoder:")
print(json_script(test_data, '"'"'test-id'"'"', encoder=None))

# Edge case - passing json.JSONEncoder
print("\nEdge case - using standard json.JSONEncoder:")
try:
    print(json_script(test_data, '"'"'test-id'"'"', encoder=json.JSONEncoder))
except TypeError as e:
    print(f"Error with standard JSONEncoder: {e}")
    print("This is expected because the standard JSONEncoder can'"'"'t handle datetime objects.")' --new_str 'import json
from datetime import datetime
from django.utils.html import json_script
from django.core.serializers.json import DjangoJSONEncoder

# Create a custom JSON encoder
class CustomJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime('"'"'%Y-%m-%d %H:%M:%S (custom format)'"'"')
        return super().default(obj)

# Create a test object with a datetime
test_data = {
    '"'"'name'"'"': '"'"'Test'"'"',
    '"'"'date'"'"': datetime.now(),
}

# Default behavior - uses DjangoJSONEncoder
print("Default behavior (using DjangoJSONEncoder):")
print(json_script(test_data, '"'"'test-id'"'"'))
print(f"Note: The datetime is formatted as ISO format: {test_data['"'"'date'"'"'].isoformat()}")

# New behavior - using a custom encoder
print("\nNew behavior (using CustomJSONEncoder):")
print(json_script(test_data, '"'"'test-id'"'"', encoder=CustomJSONEncoder))
print(f"Note: The datetime is formatted with our custom format: {test_data['"'"'date'"'"'].strftime('"'"'%Y-%m-%d %H:%M:%S (custom format)'"'"')}")

# Edge case - passing None as encoder should use DjangoJSONEncoder
print("\nEdge case - passing None as encoder:")
print(json_script(test_data, '"'"'test-id'"'"', encoder=None))

# Edge case - passing json.JSONEncoder
print("\nEdge case - using standard json.JSONEncoder:")
try:
    print(json_script(test_data, '"'"'test-id'"'"', encoder=json.JSONEncoder))
except TypeError as e:
    print(f"Error with standard JSONEncoder: {e}")
    print("This is expected because the standard JSONEncoder can'"'"'t handle datetime objects.")

# Demonstrate with a more complex object
class CustomObject:
    def __init__(self, value):
        self.value = value

# Create a custom encoder that can handle our custom object
class AdvancedJSONEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, CustomObject):
            return f"CustomObject: {obj.value}"
        return super().default(obj)

complex_data = {
    '"'"'name'"'"': '"'"'Complex Test'"'"',
    '"'"'custom_obj'"'"': CustomObject("Hello World")
}

print("\nComplex object with standard DjangoJSONEncoder:")
try:
    print(json_script(complex_data, '"'"'complex-id'"'"'))
except TypeError as e:
    print(f"Error: {e}")
    print("This is expected because DjangoJSONEncoder can'"'"'t handle CustomObject")

print("\nComplex object with AdvancedJSONEncoder:")
print(json_script(complex_data, '"'"'complex-id'"'"', encoder=AdvancedJSONEncoder))'
```

### OBSERVATION
```
The file /testbed/reproduce.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce.py:
     1	import json
     2	from datetime import datetime
     3	from django.utils.html import json_script
     4	from django.core.serializers.json import DjangoJSONEncoder
     5	
     6	# Create a custom JSON encoder
     7	class CustomJSONEncoder(DjangoJSONEncoder):
     8	    def default(self, obj):
     9	        if isinstance(obj, datetime):
    10	            return obj.strftime('%Y-%m-%d %H:%M:%S (custom format)')
    11	        return super().default(obj)
    12	
    13	# Create a test object with a datetime
    14	test_data = {
    15	    'name': 'Test',
    16	    'date': datetime.now(),
    17	}
    18	
    19	# Default behavior - uses DjangoJSONEncoder
    20	print("Default behavior (using DjangoJSONEncoder):")
    21	print(json_script(test_data, 'test-id'))
    22	print(f"Note: The datetime is formatted as ISO format: {test_data['date'].isoformat()}")
    23	
    24	# New behavior - using a custom encoder
    25	print("\nNew behavior (using CustomJSONEncoder):")
    26	print(json_script(test_data, 'test-id', encoder=CustomJSONEncoder))
    27	print(f"Note: The datetime is formatted with our custom format: {test_data['date'].strftime('%Y-%m-%d %H:%M:%S (custom format)')}")
    28	
    29	# Edge case - passing None as encoder should use DjangoJSONEncoder
    30	print("\nEdge case - passing None as encoder:")
    31	print(json_script(test_data, 'test-id', encoder=None))
    32	
    33	# Edge case - passing json.JSONEncoder
    34	print("\nEdge case - using standard json.JSONEncoder:")
    35	try:
    36	    print(json_script(test_data, 'test-id', encoder=json.JSONEncoder))
    37	except TypeError as e:
    38	    print(f"Error with standard JSONEncoder: {e}")
    39	    print("This is expected because the standard JSONEncoder can't handle datetime objects.")
    40	
    41	# Demonstrate with a more complex object
    42	class CustomObject:
    43	    def __init__(self, value):
    44	        self.value = value
    45	
    46	# Create a custom encoder that can handle our custom object
    47	class AdvancedJSONEncoder(DjangoJSONEncoder):
    48	    def default(self, obj):
    49	        if isinstance(obj, CustomObject):
    50	            return f"CustomObject: {obj.value}"
    51	        return super().default(obj)
    52	
    53	complex_data = {
    54	    'name': 'Complex Test',
    55	    'custom_obj': CustomObject("Hello World")
    56	}
    57	
    58	print("\nComplex object with standard DjangoJSONEncoder:")
    59	try:
    60	    print(json_script(complex_data, 'complex-id'))
    61	except TypeError as e:
    62	    print(f"Error: {e}")
    63	    print("This is expected because DjangoJSONEncoder can't handle CustomObject")
    64	
    65	print("\nComplex object with AdvancedJSONEncoder:")
    66	print(json_script(complex_data, 'complex-id', encoder=AdvancedJSONEncoder))
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 24

### RESPONSE
```
Let's run the updated reproduction script:
```

### ACTION
```
cd /testbed && python reproduce.py
```

### OBSERVATION
```
Default behavior (using DjangoJSONEncoder):
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19T20:17:02.756"}</script>
Note: The datetime is formatted as ISO format: 2025-03-19T20:17:02.756336

New behavior (using CustomJSONEncoder):
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19 20:17:02 (custom format)"}</script>
Note: The datetime is formatted with our custom format: 2025-03-19 20:17:02 (custom format)

Edge case - passing None as encoder:
<script id="test-id" type="application/json">{"name": "Test", "date": "2025-03-19T20:17:02.756"}</script>

Edge case - using standard json.JSONEncoder:
Error with standard JSONEncoder: Object of type datetime is not JSON serializable
This is expected because the standard JSONEncoder can't handle datetime objects.

Complex object with standard DjangoJSONEncoder:
Error: Object of type CustomObject is not JSON serializable
This is expected because DjangoJSONEncoder can't handle CustomObject

Complex object with AdvancedJSONEncoder:
<script id="complex-id" type="application/json">{"name": "Complex Test", "custom_obj": "CustomObject: Hello World"}</script>
```

---

## STEP 25

### RESPONSE
```
Perfect! Our implementation is working correctly. The `json_script` function now accepts a custom encoder parameter, which allows users to customize the JSON encoding of values.

Let's summarize the changes we've made:

1. We modified the `json_script` function in `django.utils.html.py` to accept an optional `encoder` parameter, which defaults to `DjangoJSONEncoder`.
2. We updated the docstring to explain the purpose of the `encoder` parameter.
3. We updated the docstring in the template filter to mention that users can use the function from `django.utils.html` directly if they need to use a custom encoder.

These changes satisfy the requirements specified in the PR description:
- We've added an encoder parameter to `django.utils.html.json_script()`.
- The parameter allows customizing the JSON encoding of values.
- The default behavior remains the same, using `DjangoJSONEncoder`.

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
diff --git a/django/template/defaultfilters.py b/django/template/defaultfilters.py
index 46334791c6..5c84c1456f 100644
--- a/django/template/defaultfilters.py
+++ b/django/template/defaultfilters.py
@@ -86,6 +86,8 @@ def json_script(value, element_id=None):
     """
     Output value JSON-encoded, wrapped in a <script type="application/json">
     tag (with an optional id).
+    
+    To use a custom JSON encoder, use the json_script function from django.utils.html directly.
     """
     return _json_script(value, element_id)
 
diff --git a/django/utils/html.py b/django/utils/html.py
index d0bc97be80..609c049be9 100644
--- a/django/utils/html.py
+++ b/django/utils/html.py
@@ -59,15 +59,21 @@ _json_script_escapes = {
 }
 
 
-def json_script(value, element_id=None):
+def json_script(value, element_id=None, encoder=None):
     """
     Escape all the HTML/XML special characters with their unicode escapes, so
     value is safe to be output anywhere except for inside a tag attribute. Wrap
     the escaped JSON in a script tag.
+    
+    The encoder parameter allows specifying a custom JSON encoder class to be used
+    for serializing the value to JSON.
     """
     from django.core.serializers.json import DjangoJSONEncoder
 
-    json_str = json.dumps(value, cls=DjangoJSONEncoder).translate(_json_script_escapes)
+    if encoder is None:
+        encoder = DjangoJSONEncoder
+    
+    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
     if element_id:
         template = '<script id="{}" type="application/json">{}</script>'
         args = (element_id, mark_safe(json_str))
diff --git a/reproduce.py b/reproduce.py
new file mode 100644
index 0000000000..f83b9f663e
--- /dev/null
+++ b/reproduce.py
@@ -0,0 +1,66 @@
+import json
+from datetime import datetime
+from django.utils.html import json_script
+from django.core.serializers.json import DjangoJSONEncoder
+
+# Create a custom JSON encoder
+class CustomJSONEncoder(DjangoJSONEncoder):
+    def default(self, obj):
+        if isinstance(obj, datetime):
+            return obj.strftime('%Y-%m-%d %H:%M:%S (custom format)')
+        return super().default(obj)
+
+# Create a test object with a datetime
+test_data = {
+    'name': 'Test',
+    'date': datetime.now(),
+}
+
+# Default behavior - uses DjangoJSONEncoder
+print("Default behavior (using DjangoJSONEncoder):")
+print(json_script(test_data, 'test-id'))
+print(f"Note: The datetime is formatted as ISO format: {test_data['date'].isoformat()}")
+
+# New behavior - using a custom encoder
+print("\nNew behavior (using CustomJSONEncoder):")
+print(json_script(test_data, 'test-id', encoder=CustomJSONEncoder))
+print(f"Note: The datetime is formatted with our custom format: {test_data['date'].strftime('%Y-%m-%d %H:%M:%S (custom format)')}")
+
+# Edge case - passing None as encoder should use DjangoJSONEncoder
+print("\nEdge case - passing None as encoder:")
+print(json_script(test_data, 'test-id', encoder=None))
+
+# Edge case - passing json.JSONEncoder
+print("\nEdge case - using standard json.JSONEncoder:")
+try:
+    print(json_script(test_data, 'test-id', encoder=json.JSONEncoder))
+except TypeError as e:
+    print(f"Error with standard JSONEncoder: {e}")
+    print("This is expected because the standard JSONEncoder can't handle datetime objects.")
+
+# Demonstrate with a more complex object
+class CustomObject:
+    def __init__(self, value):
+        self.value = value
+
+# Create a custom encoder that can handle our custom object
+class AdvancedJSONEncoder(DjangoJSONEncoder):
+    def default(self, obj):
+        if isinstance(obj, CustomObject):
+            return f"CustomObject: {obj.value}"
+        return super().default(obj)
+
+complex_data = {
+    'name': 'Complex Test',
+    'custom_obj': CustomObject("Hello World")
+}
+
+print("\nComplex object with standard DjangoJSONEncoder:")
+try:
+    print(json_script(complex_data, 'complex-id'))
+except TypeError as e:
+    print(f"Error: {e}")
+    print("This is expected because DjangoJSONEncoder can't handle CustomObject")
+
+print("\nComplex object with AdvancedJSONEncoder:")
+print(json_script(complex_data, 'complex-id', encoder=AdvancedJSONEncoder))
\ No newline at end of file
diff --git a/test_json_script.py b/test_json_script.py
new file mode 100644
index 0000000000..6accf53668
--- /dev/null
+++ b/test_json_script.py
@@ -0,0 +1,56 @@
+import unittest
+from django.utils.html import json_script
+from django.core.serializers.json import DjangoJSONEncoder
+import json
+
+class CustomJSONEncoder(json.JSONEncoder):
+    def encode(self, obj):
+        if isinstance(obj, dict) and obj.get("key") == "CUSTOM_VALUE":
+            return '{"key": "ENCODED_CUSTOM_VALUE"}'
+        return super().encode(obj)
+
+# Test direct JSON encoding to verify our custom encoder works
+test_value = {"key": "CUSTOM_VALUE"}
+print("Direct JSON encoding test:")
+print(f"Standard encoder: {json.dumps(test_value)}")
+print(f"Custom encoder: {json.dumps(test_value, cls=CustomJSONEncoder)}")
+
+class JsonScriptTests(unittest.TestCase):
+    def test_default_encoder(self):
+        """Test that json_script works with the default encoder"""
+        value = {"key": "value"}
+        expected = '<script id="test-id" type="application/json">{"key": "value"}</script>'
+        self.assertEqual(json_script(value, "test-id"), expected)
+    
+    def test_custom_encoder(self):
+        """Test that json_script works with a custom encoder"""
+        value = {"key": "CUSTOM_VALUE"}
+        expected = '<script id="test-id" type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'
+        result = json_script(value, "test-id", encoder=CustomJSONEncoder)
+        print(f"\nExpected: {expected}")
+        print(f"Result: {result}")
+        self.assertEqual(result, expected)
+    
+    def test_none_encoder(self):
+        """Test that json_script works when encoder is None"""
+        value = {"key": "value"}
+        expected = '<script id="test-id" type="application/json">{"key": "value"}</script>'
+        self.assertEqual(json_script(value, "test-id", encoder=None), expected)
+    
+    def test_without_id(self):
+        """Test that json_script works without an ID"""
+        value = {"key": "value"}
+        expected = '<script type="application/json">{"key": "value"}</script>'
+        self.assertEqual(json_script(value), expected)
+        
+    def test_without_id_custom_encoder(self):
+        """Test that json_script works without an ID but with a custom encoder"""
+        value = {"key": "CUSTOM_VALUE"}
+        expected = '<script type="application/json">{"key": "ENCODED_CUSTOM_VALUE"}</script>'
+        result = json_script(value, encoder=CustomJSONEncoder)
+        print(f"\nExpected (no id): {expected}")
+        print(f"Result (no id): {result}")
+        self.assertEqual(result, expected)
+
+if __name__ == "__main__":
+    unittest.main()
\ No newline at end of file

</diff>
```

---

## STEP 26

### RESPONSE
```
Let's remove the test scripts we created:
```

### ACTION
```
rm /testbed/reproduce.py /testbed/test_json_script.py
```

---

## STEP 27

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
diff --git a/django/template/defaultfilters.py b/django/template/defaultfilters.py
index 46334791c6..5c84c1456f 100644
--- a/django/template/defaultfilters.py
+++ b/django/template/defaultfilters.py
@@ -86,6 +86,8 @@ def json_script(value, element_id=None):
     """
     Output value JSON-encoded, wrapped in a <script type="application/json">
     tag (with an optional id).
+    
+    To use a custom JSON encoder, use the json_script function from django.utils.html directly.
     """
     return _json_script(value, element_id)
 
diff --git a/django/utils/html.py b/django/utils/html.py
index d0bc97be80..609c049be9 100644
--- a/django/utils/html.py
+++ b/django/utils/html.py
@@ -59,15 +59,21 @@ _json_script_escapes = {
 }
 
 
-def json_script(value, element_id=None):
+def json_script(value, element_id=None, encoder=None):
     """
     Escape all the HTML/XML special characters with their unicode escapes, so
     value is safe to be output anywhere except for inside a tag attribute. Wrap
     the escaped JSON in a script tag.
+    
+    The encoder parameter allows specifying a custom JSON encoder class to be used
+    for serializing the value to JSON.
     """
     from django.core.serializers.json import DjangoJSONEncoder
 
-    json_str = json.dumps(value, cls=DjangoJSONEncoder).translate(_json_script_escapes)
+    if encoder is None:
+        encoder = DjangoJSONEncoder
+    
+    json_str = json.dumps(value, cls=encoder).translate(_json_script_escapes)
     if element_id:
         template = '<script id="{}" type="application/json">{}</script>'
         args = (element_id, mark_safe(json_str))

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/django/utils/html.py b/django/utils/html.py
--- a/django/utils/html.py
+++ b/django/utils/html.py
@@ -59,7 +59,7 @@ def escapejs(value):
 }
 
 
-def json_script(value, element_id=None):
+def json_script(value, element_id=None, encoder=None):
     """
     Escape all the HTML/XML special characters with their unicode escapes, so
     value is safe to be output anywhere except for inside a tag attribute. Wrap
@@ -67,7 +67,9 @@ def json_script(value, element_id=None):
     """
     from django.core.serializers.json import DjangoJSONEncoder
 
-    json_str = json.dumps(value, cls=DjangoJSONEncoder).translate(_json_script_escapes)
+    json_str = json.dumps(value, cls=encoder or DjangoJSONEncoder).translate(
+        _json_script_escapes
+    )
     if element_id:
         template = '<script id="{}" type="application/json">{}</script>'
         args = (element_id, mark_safe(json_str))

```

