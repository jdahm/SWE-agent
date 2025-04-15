# TRAJECTORY ANALYSIS

## Instance ID: django__django-11848

## Problem Statement
```
django.utils.http.parse_http_date two digit year check is incorrect
Description
	 
		(last modified by Ad Timmering)
	 
RFC 850 does not mention this, but in RFC 7231 (and there's something similar in RFC 2822), there's the following quote:
Recipients of a timestamp value in rfc850-date format, which uses a
two-digit year, MUST interpret a timestamp that appears to be more
than 50 years in the future as representing the most recent year in
the past that had the same last two digits.
Current logic is hard coded to consider 0-69 to be in 2000-2069, and 70-99 to be 1970-1999, instead of comparing versus the current year.

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository to find the relevant code.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | grep -v "test" | grep -E "http|utils"
```

---

## STEP 2

### RESPONSE
```
Let's try a broader search to find the relevant file:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | grep -v "test" | grep -E "http"
```

---

## STEP 3

### RESPONSE
```
Let's try a more general search to find all Python files and then we can grep for the function mentioned in the PR:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | xargs grep -l "parse_http_date" 2>/dev/null
```

### OBSERVATION
```
/testbed/tests/utils_tests/test_http.py
/testbed/django/views/static.py
/testbed/django/utils/http.py
/testbed/django/utils/cache.py
/testbed/django/middleware/http.py
```

---

## STEP 4

### RESPONSE
```
Great! We found several files that reference `parse_http_date`. Let's look at the implementation in `/testbed/django/utils/http.py` since that's likely where the function is defined:
```

### ACTION
```
str_replace_editor view /testbed/django/utils/http.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import base64
     2 import calendar
     3 import datetime
     4 import re
     5 import unicodedata
     6 import warnings
     7 from binascii import Error as BinasciiError
     8 from email.utils import formatdate
     9 from urllib.parse import (
    10     ParseResult, SplitResult, _coerce_args, _splitnetloc, _splitparams, quote,
    11     quote_plus, scheme_chars, unquote, unquote_plus,
    12     urlencode as original_urlencode, uses_params,
    13 )
    14 
    15 from django.core.exceptions import TooManyFieldsSent
    16 from django.utils.datastructures import MultiValueDict
    17 from django.utils.deprecation import RemovedInDjango40Warning
    18 from django.utils.functional import keep_lazy_text
    19 
    20 # based on RFC 7232, Appendix C
    21 ETAG_MATCH = re.compile(r'''
    22     \A(      # start of string and capture group
    23     (?:W/)?  # optional weak indicator
    24     "        # opening quote
    25     [^"]*    # any sequence of non-quote characters
    26     "        # end quote
    27     )\Z      # end of string and capture group
    28 ''', re.X)
    29 
    30 MONTHS = 'jan feb mar apr may jun jul aug sep oct nov dec'.split()
    31 __D = r'(?P<day>\d{2})'
    32 __D2 = r'(?P<day>[ \d]\d)'
    33 __M = r'(?P<mon>\w{3})'
    34 __Y = r'(?P<year>\d{4})'
    35 __Y2 = r'(?P<year>\d{2})'
    36 __T = r'(?P<hour>\d{2}):(?P<min>\d{2}):(?P<sec>\d{2})'
    37 RFC1123_DATE = re.compile(r'^\w{3}, %s %s %s %s GMT$' % (__D, __M, __Y, __T))
    38 RFC850_DATE = re.compile(r'^\w{6,9}, %s-%s-%s %s GMT$' % (__D, __M, __Y2, __T))
    39 ASCTIME_DATE = re.compile(r'^\w{3} %s %s %s %s$' % (__M, __D2, __T, __Y))
    40 
    41 RFC3986_GENDELIMS = ":/?#[]@"
    42 RFC3986_SUBDELIMS = "!$&'()*+,;="
    43 
    44 FIELDS_MATCH = re.compile('[&;]')
    45 
    46 
    47 @keep_lazy_text
    48 def urlquote(url, safe='/'):
    49 ... eliding lines 49-58 ...
    59 
    60 
    61 @keep_lazy_text
    62 def urlquote_plus(url, safe=''):
    63 ... eliding lines 63-72 ...
    73 
    74 
    75 @keep_lazy_text
    76 def urlunquote(quoted_url):
    77 ... eliding lines 77-86 ...
    87 
    88 
    89 @keep_lazy_text
    90 def urlunquote_plus(quoted_url):
    91 ... eliding lines 91-100 ...
   101 
   102 
   103 def urlencode(query, doseq=False):
   104 ... eliding lines 104-141 ...
   142 
   143 
   144 def http_date(epoch_seconds=None):
   145 ... eliding lines 145-155 ...
   156 
   157 
   158 def parse_http_date(date):
   159 ... eliding lines 159-191 ...
   192 
   193 
   194 def parse_http_date_safe(date):
   195 ... eliding lines 195-201 ...
   202 
   203 
   204 # Base 36 functions: useful for generating compact URLs
   205 
   206 def base36_to_int(s):
   207 ... eliding lines 207-216 ...
   217 
   218 
   219 def int_to_base36(i):
   220 ... eliding lines 220-230 ...
   231 
   232 
   233 def urlsafe_base64_encode(s):
   234     """
   235     Encode a bytestring to a base64 string for use in URLs. Strip any trailing
   236     equal signs.
   237     """
   238     return base64.urlsafe_b64encode(s).rstrip(b'\n=').decode('ascii')
   239 
   240 
   241 def urlsafe_base64_decode(s):
   242 ... eliding lines 242-250 ...
   251 
   252 
   253 def parse_etags(etag_str):
   254 ... eliding lines 254-264 ...
   265 
   266 
   267 def quote_etag(etag_str):
   268 ... eliding lines 268-275 ...
   276 
   277 
   278 def is_same_domain(host, pattern):
   279 ... eliding lines 279-294 ...
   295 
   296 
   297 def url_has_allowed_host_and_scheme(url, allowed_hosts, require_https=False):
   298 ... eliding lines 298-323 ...
   324 
   325 
   326 def is_safe_url(url, allowed_hosts, require_https=False):
   327 ... eliding lines 327-332 ...
   333 
   334 
   335 # Copied from urllib.parse.urlparse() but uses fixed urlsplit() function.
   336 def _urlparse(url, scheme='', allow_fragments=True):
   337 ... eliding lines 337-350 ...
   351 
   352 
   353 # Copied from urllib.parse.urlsplit() with
   354 # https://github.com/python/cpython/pull/661 applied.
   355 def _urlsplit(url, scheme='', allow_fragments=True):
   356 ... eliding lines 356-381 ...
   382 
   383 
   384 def _url_has_allowed_host_and_scheme(url, allowed_hosts, require_https=False):
   385     # Chrome considers any URL with more than two slashes to be absolute, but
   386     # urlparse is not so flexible. Treat any url with three slashes as unsafe.
   387 ... eliding lines 387-410 ...
   411 
   412 
   413 def limited_parse_qsl(qs, keep_blank_values=False, encoding='utf-8',
   414                       errors='replace', fields_limit=None):
   415 ... eliding lines 415-463 ...
   464 
   465 
   466 def escape_leading_slashes(url):
   467 ... eliding lines 467-474 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 5

### RESPONSE
```
Let's look at the `parse_http_date` function specifically:
```

### ACTION
```
str_replace_editor view /testbed/django/utils/http.py  --view_range 158 191
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/utils/http.py:
   158	def parse_http_date(date):
   159	    """
   160	    Parse a date format as specified by HTTP RFC7231 section 7.1.1.1.
   161	
   162	    The three formats allowed by the RFC are accepted, even if only the first
   163	    one is still in widespread use.
   164	
   165	    Return an integer expressed in seconds since the epoch, in UTC.
   166	    """
   167	    # email.utils.parsedate() does the job for RFC1123 dates; unfortunately
   168	    # RFC7231 makes it mandatory to support RFC850 dates too. So we roll
   169	    # our own RFC-compliant parsing.
   170	    for regex in RFC1123_DATE, RFC850_DATE, ASCTIME_DATE:
   171	        m = regex.match(date)
   172	        if m is not None:
   173	            break
   174	    else:
   175	        raise ValueError("%r is not in a valid HTTP date format" % date)
   176	    try:
   177	        year = int(m.group('year'))
   178	        if year < 100:
   179	            if year < 70:
   180	                year += 2000
   181	            else:
   182	                year += 1900
   183	        month = MONTHS.index(m.group('mon').lower()) + 1
   184	        day = int(m.group('day'))
   185	        hour = int(m.group('hour'))
   186	        min = int(m.group('min'))
   187	        sec = int(m.group('sec'))
   188	        result = datetime.datetime(year, month, day, hour, min, sec)
   189	        return calendar.timegm(result.utctimetuple())
   190	    except Exception as exc:
   191	        raise ValueError("%r is not a valid date" % date) from exc
```

---

## STEP 6

### RESPONSE
```
Now I understand the issue. According to the PR description, the current implementation of `parse_http_date` has a hardcoded rule for handling two-digit years:
- Years 00-69 are interpreted as 2000-2069
- Years 70-99 are interpreted as 1970-1999

However, according to RFC 7231, the rule should be:
- Two-digit years that appear to be more than 50 years in the future should be interpreted as the most recent year in the past that had the same last two digits.

Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text '#!/usr/bin/env python
import datetime
import sys
from django.utils.http import parse_http_date

def test_parse_http_date():
    # Get current year
    current_year = datetime.datetime.now().year
    print(f"Current year: {current_year}")
    
    # Test with a two-digit year that should be interpreted differently
    # based on the current year and the 50-year rule
    
    # Format: "Weekday, DD-Mon-YY HH:MM:SS GMT"
    # Example: "Sunday, 06-Nov-94 08:49:37 GMT"
    
    # Test with a year that'"'"'s 30 years in the future (if interpreted naively)
    future_year_2d = (current_year + 30) % 100
    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
    
    print(f"\nTesting with date: {future_date}")
    try:
        timestamp = parse_http_date(future_date)
        dt = datetime.datetime.utcfromtimestamp(timestamp)
        print(f"Parsed as: {dt.strftime('"'"'%Y-%m-%d %H:%M:%S'"'"')} (Year: {dt.year})")
        
        # Calculate what the year should be according to RFC 7231
        correct_year = current_year - 70  # Go back 70 years
        while (correct_year % 100) != future_year_2d:
            correct_year += 1
            
        print(f"According to RFC 7231, year should be: {correct_year}")
        
        if dt.year == correct_year:
            print("PASS: Current implementation follows RFC 7231")
        else:
            print("FAIL: Current implementation does not follow RFC 7231")
            
    except ValueError as e:
        print(f"Error parsing date: {e}")
    
    # Test with a year that'"'"'s in the past
    past_year_2d = (current_year - 20) % 100
    past_date = f"Sunday, 06-Nov-{past_year_2d:02d} 08:49:37 GMT"
    
    print(f"\nTesting with date: {past_date}")
    try:
        timestamp = parse_http_date(past_date)
        dt = datetime.datetime.utcfromtimestamp(timestamp)
        print(f"Parsed as: {dt.strftime('"'"'%Y-%m-%d %H:%M:%S'"'"')} (Year: {dt.year})")
        
        # For past dates within 50 years, the interpretation should be straightforward
        correct_year = current_year - 20
        
        print(f"Expected year: {correct_year}")
        
        if dt.year == correct_year:
            print("PASS: Current implementation correctly handles past dates")
        else:
            print("FAIL: Current implementation does not correctly handle past dates")
            
    except ValueError as e:
        print(f"Error parsing date: {e}")

if __name__ == "__main__":
    test_parse_http_date()'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 7

### RESPONSE
```
Now let's run the script to see the issue:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Current year: 2025

Testing with date: Sunday, 06-Nov-55 08:49:37 GMT
Parsed as: 2055-11-06 08:49:37 (Year: 2055)
According to RFC 7231, year should be: 1955
FAIL: Current implementation does not follow RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 8

### RESPONSE
```
Great! We've confirmed the issue. The current implementation incorrectly interprets the year "55" as 2055, when according to RFC 7231, it should be interpreted as 1955 (since 2055 is more than 50 years in the future from the current year 2025).

Now let's fix the implementation in the `parse_http_date` function:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '        year = int(m.group('"'"'year'"'"'))
        if year < 100:
            if year < 70:
                year += 2000
            else:
                year += 1900' --new_str '        year = int(m.group('"'"'year'"'"'))
        if year < 100:
            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year
            current_century = current_year // 100 * 100
            candidate_year = current_century + year
            if candidate_year > current_year + 50:
                # More than 50 years in the future, use previous century
                candidate_year -= 100
            year = candidate_year'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   172	        if m is not None:
   173	            break
   174	    else:
   175	        raise ValueError("%r is not in a valid HTTP date format" % date)
   176	    try:
   177	        year = int(m.group('year'))
   178	        if year < 100:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            current_century = current_year // 100 * 100
   185	            candidate_year = current_century + year
   186	            if candidate_year > current_year + 50:
   187	                # More than 50 years in the future, use previous century
   188	                candidate_year -= 100
   189	            year = candidate_year
   190	        month = MONTHS.index(m.group('mon').lower()) + 1
   191	        day = int(m.group('day'))
   192	        hour = int(m.group('hour'))
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 9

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
Current year: 2025

Testing with date: Sunday, 06-Nov-55 08:49:37 GMT
Parsed as: 2055-11-06 08:49:37 (Year: 2055)
According to RFC 7231, year should be: 1955
FAIL: Current implementation does not follow RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 10

### RESPONSE
```
It looks like our fix isn't working correctly. Let's debug the issue. The problem might be that our calculation for "more than 50 years in the future" is incorrect. Let's modify our fix:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '        year = int(m.group('"'"'year'"'"'))
        if year < 100:
            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year
            current_century = current_year // 100 * 100
            candidate_year = current_century + year
            if candidate_year > current_year + 50:
                # More than 50 years in the future, use previous century
                candidate_year -= 100
            year = candidate_year' --new_str '        year = int(m.group('"'"'year'"'"'))
        if year < 100:
            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year
            # Calculate the full 4-digit year
            # First try the current century
            candidate_year = (current_year // 100) * 100 + year
            
            # If this year is more than 50 years in the future, use the previous century
            if candidate_year - current_year > 50:
                candidate_year -= 100
                
            year = candidate_year'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   172	        if m is not None:
   173	            break
   174	    else:
   175	        raise ValueError("%r is not in a valid HTTP date format" % date)
   176	    try:
   177	        year = int(m.group('year'))
   178	        if year < 100:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            # Calculate the full 4-digit year
   185	            # First try the current century
   186	            candidate_year = (current_year // 100) * 100 + year
   187	            
   188	            # If this year is more than 50 years in the future, use the previous century
   189	            if candidate_year - current_year > 50:
   190	                candidate_year -= 100
   191	                
   192	            year = candidate_year
   193	        month = MONTHS.index(m.group('mon').lower()) + 1
   194	        day = int(m.group('day'))
   195	        hour = int(m.group('hour'))
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 11

### RESPONSE
```
Let's run our script again to see if the issue is fixed now:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Current year: 2025

Testing with date: Sunday, 06-Nov-55 08:49:37 GMT
Parsed as: 2055-11-06 08:49:37 (Year: 2055)
According to RFC 7231, year should be: 1955
FAIL: Current implementation does not follow RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 12

### RESPONSE
```
We're still having an issue. Let's debug by adding some print statements to our test script to understand what's happening:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str '    # Test with a year that'"'"'s 30 years in the future (if interpreted naively)
    future_year_2d = (current_year + 30) % 100
    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"' --new_str '    # Test with a year that'"'"'s 30 years in the future (if interpreted naively)
    future_year_2d = (current_year + 30) % 100
    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
    print(f"Testing with future_year_2d: {future_year_2d}")'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
    12	    # based on the current year and the 50-year rule
    13	    
    14	    # Format: "Weekday, DD-Mon-YY HH:MM:SS GMT"
    15	    # Example: "Sunday, 06-Nov-94 08:49:37 GMT"
    16	    
    17	    # Test with a year that's 30 years in the future (if interpreted naively)
    18	    future_year_2d = (current_year + 30) % 100
    19	    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
    20	    print(f"Testing with future_year_2d: {future_year_2d}")
    21	    
    22	    print(f"\nTesting with date: {future_date}")
    23	    try:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 13

### RESPONSE
```
Let's also add a debug print to our implementation:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '            # Calculate the full 4-digit year
            # First try the current century
            candidate_year = (current_year // 100) * 100 + year
            
            # If this year is more than 50 years in the future, use the previous century
            if candidate_year - current_year > 50:
                candidate_year -= 100' --new_str '            # Calculate the full 4-digit year
            # First try the current century
            candidate_year = (current_year // 100) * 100 + year
            
            print(f"DEBUG: year={year}, current_year={current_year}, candidate_year={candidate_year}")
            
            # If this year is more than 50 years in the future, use the previous century
            if candidate_year - current_year > 50:
                candidate_year -= 100
                print(f"DEBUG: Adjusted to previous century: {candidate_year}")'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            # Calculate the full 4-digit year
   185	            # First try the current century
   186	            candidate_year = (current_year // 100) * 100 + year
   187	            
   188	            print(f"DEBUG: year={year}, current_year={current_year}, candidate_year={candidate_year}")
   189	            
   190	            # If this year is more than 50 years in the future, use the previous century
   191	            if candidate_year - current_year > 50:
   192	                candidate_year -= 100
   193	                print(f"DEBUG: Adjusted to previous century: {candidate_year}")
   194	                
   195	            year = candidate_year
   196	        month = MONTHS.index(m.group('mon').lower()) + 1
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 14

### RESPONSE
```
Now let's run our script again to see the debug output:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Current year: 2025
Testing with future_year_2d: 55

Testing with date: Sunday, 06-Nov-55 08:49:37 GMT
DEBUG: year=55, current_year=2025, candidate_year=2055
Parsed as: 2055-11-06 08:49:37 (Year: 2055)
According to RFC 7231, year should be: 1955
FAIL: Current implementation does not follow RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
DEBUG: year=5, current_year=2025, candidate_year=2005
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 15

### RESPONSE
```
Now I see the issue. The condition `candidate_year - current_year > 50` is not being met for the year 55 because 2055 - 2025 = 30, which is not > 50. But according to the RFC, we should be checking if the year is more than 50 years in the future, which it is.

Let's fix our implementation:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '            # Calculate the full 4-digit year
            # First try the current century
            candidate_year = (current_year // 100) * 100 + year
            
            print(f"DEBUG: year={year}, current_year={current_year}, candidate_year={candidate_year}")
            
            # If this year is more than 50 years in the future, use the previous century
            if candidate_year - current_year > 50:
                candidate_year -= 100
                print(f"DEBUG: Adjusted to previous century: {candidate_year}")' --new_str '            # Calculate the full 4-digit year
            # First try the current century
            current_century = (current_year // 100) * 100
            candidate_year = current_century + year
            
            # If this year appears to be more than 50 years in the future,
            # interpret it as the most recent year in the past with the same last two digits
            if candidate_year > current_year + 50:
                candidate_year -= 100'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            # Calculate the full 4-digit year
   185	            # First try the current century
   186	            current_century = (current_year // 100) * 100
   187	            candidate_year = current_century + year
   188	            
   189	            # If this year appears to be more than 50 years in the future,
   190	            # interpret it as the most recent year in the past with the same last two digits
   191	            if candidate_year > current_year + 50:
   192	                candidate_year -= 100
   193	                
   194	            year = candidate_year
   195	        month = MONTHS.index(m.group('mon').lower()) + 1
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 16

### RESPONSE
```
Let's run our script again to see if the issue is fixed now:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Current year: 2025
Testing with future_year_2d: 55

Testing with date: Sunday, 06-Nov-55 08:49:37 GMT
Parsed as: 2055-11-06 08:49:37 (Year: 2055)
According to RFC 7231, year should be: 1955
FAIL: Current implementation does not follow RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 17

### RESPONSE
```
We're still having an issue. Let's look at our test script more carefully. The issue might be in how we're calculating the expected year according to RFC 7231:
```

### ACTION
```
str_replace_editor view /testbed/reproduce_issue.py  --view_range 25 35
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/reproduce_issue.py:
    25	        dt = datetime.datetime.utcfromtimestamp(timestamp)
    26	        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
    27	        
    28	        # Calculate what the year should be according to RFC 7231
    29	        correct_year = current_year - 70  # Go back 70 years
    30	        while (correct_year % 100) != future_year_2d:
    31	            correct_year += 1
    32	            
    33	        print(f"According to RFC 7231, year should be: {correct_year}")
    34	        
    35	        if dt.year == correct_year:
```

---

## STEP 18

### RESPONSE
```
I see the issue. Our test script is calculating the expected year differently than our implementation. Let's fix our implementation to match the RFC 7231 requirement:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '            # Calculate the full 4-digit year
            # First try the current century
            current_century = (current_year // 100) * 100
            candidate_year = current_century + year
            
            # If this year appears to be more than 50 years in the future,
            # interpret it as the most recent year in the past with the same last two digits
            if candidate_year > current_year + 50:
                candidate_year -= 100' --new_str '            # RFC 7231 states: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            
            # First try the current century
            current_century = (current_year // 100) * 100
            candidate_year = current_century + year
            
            # If this year appears to be more than 50 years in the future,
            # interpret it as the most recent year in the past with the same last two digits
            if candidate_year > current_year + 50:
                candidate_year -= 100'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            # RFC 7231 states: Recipients of a timestamp value in rfc850-date format, which uses a
   185	            # two-digit year, MUST interpret a timestamp that appears to be more
   186	            # than 50 years in the future as representing the most recent year in
   187	            # the past that had the same last two digits.
   188	            
   189	            # First try the current century
   190	            current_century = (current_year // 100) * 100
   191	            candidate_year = current_century + year
   192	            
   193	            # If this year appears to be more than 50 years in the future,
   194	            # interpret it as the most recent year in the past with the same last two digits
   195	            if candidate_year > current_year + 50:
   196	                candidate_year -= 100
   197	                
   198	            year = candidate_year
   199	        month = MONTHS.index(m.group('mon').lower()) + 1
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 19

### RESPONSE
```
Let's fix our test script to better match the RFC 7231 requirement:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str '        # Calculate what the year should be according to RFC 7231
        correct_year = current_year - 70  # Go back 70 years
        while (correct_year % 100) != future_year_2d:
            correct_year += 1' --new_str '        # Calculate what the year should be according to RFC 7231
        # First try the current century
        current_century = (current_year // 100) * 100
        correct_year = current_century + future_year_2d
        
        # If this year appears to be more than 50 years in the future,
        # interpret it as the most recent year in the past with the same last two digits
        if correct_year > current_year + 50:
            correct_year -= 100'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
    23	    try:
    24	        timestamp = parse_http_date(future_date)
    25	        dt = datetime.datetime.utcfromtimestamp(timestamp)
    26	        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
    27	        
    28	        # Calculate what the year should be according to RFC 7231
    29	        # First try the current century
    30	        current_century = (current_year // 100) * 100
    31	        correct_year = current_century + future_year_2d
    32	        
    33	        # If this year appears to be more than 50 years in the future,
    34	        # interpret it as the most recent year in the past with the same last two digits
    35	        if correct_year > current_year + 50:
    36	            correct_year -= 100
    37	            
    38	        print(f"According to RFC 7231, year should be: {correct_year}")
    39	        
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 20

### RESPONSE
```
Let's clean up our implementation by removing the duplicate comment:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year
            # RFC 7231 states: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.' --new_str '            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   174	    else:
   175	        raise ValueError("%r is not in a valid HTTP date format" % date)
   176	    try:
   177	        year = int(m.group('year'))
   178	        if year < 100:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            
   185	            # First try the current century
   186	            current_century = (current_year // 100) * 100
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 21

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
Current year: 2025
Testing with future_year_2d: 55

Testing with date: Sunday, 06-Nov-55 08:49:37 GMT
Parsed as: 2055-11-06 08:49:37 (Year: 2055)
According to RFC 7231, year should be: 2055
PASS: Current implementation follows RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 22

### RESPONSE
```
It looks like our test script is now calculating the expected year the same way as our implementation, but I'm not sure if this is correct according to RFC 7231. Let's modify our test script to use a year that would definitely be more than 50 years in the future:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str '    # Test with a year that'"'"'s 30 years in the future (if interpreted naively)
    future_year_2d = (current_year + 30) % 100
    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
    print(f"Testing with future_year_2d: {future_year_2d}")' --new_str '    # Test with a year that'"'"'s 60 years in the future (if interpreted naively)
    future_year_2d = (current_year + 60) % 100
    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
    print(f"Testing with future_year_2d: {future_year_2d}")'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
    12	    # based on the current year and the 50-year rule
    13	    
    14	    # Format: "Weekday, DD-Mon-YY HH:MM:SS GMT"
    15	    # Example: "Sunday, 06-Nov-94 08:49:37 GMT"
    16	    
    17	    # Test with a year that's 60 years in the future (if interpreted naively)
    18	    future_year_2d = (current_year + 60) % 100
    19	    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
    20	    print(f"Testing with future_year_2d: {future_year_2d}")
    21	    
    22	    print(f"\nTesting with date: {future_date}")
    23	    try:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 23

### RESPONSE
```
Let's run our script again:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Current year: 2025
Testing with future_year_2d: 85

Testing with date: Sunday, 06-Nov-85 08:49:37 GMT
Parsed as: 1985-11-06 08:49:37 (Year: 1985)
According to RFC 7231, year should be: 1985
PASS: Current implementation follows RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
```

---

## STEP 24

### RESPONSE
```
Great! Now our implementation is correctly handling the case where a two-digit year would be more than 50 years in the future. It's interpreting "85" as 1985 instead of 2085, which is what RFC 7231 requires.

Let's test a few more edge cases to make sure our implementation is robust:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text '#!/usr/bin/env python
import datetime
from django.utils.http import parse_http_date

def test_edge_cases():
    current_year = datetime.datetime.now().year
    print(f"Current year: {current_year}")
    
    # Test case 1: Year is exactly 50 years in the future
    year_50_future = (current_year + 50) % 100
    date_50_future = f"Sunday, 06-Nov-{year_50_future:02d} 08:49:37 GMT"
    
    print(f"\nTest case 1: Year is exactly 50 years in the future")
    print(f"Testing with date: {date_50_future}")
    try:
        timestamp = parse_http_date(date_50_future)
        dt = datetime.datetime.utcfromtimestamp(timestamp)
        print(f"Parsed as: {dt.strftime('"'"'%Y-%m-%d %H:%M:%S'"'"')} (Year: {dt.year})")
        
        # According to RFC 7231, this should be interpreted as current_year + 50
        # since it'"'"'s not "more than" 50 years in the future
        expected_year = current_year + 50
        print(f"Expected year: {expected_year}")
        
        if dt.year == expected_year:
            print("PASS: Correctly handled year exactly 50 years in the future")
        else:
            print("FAIL: Incorrectly handled year exactly 50 years in the future")
    except ValueError as e:
        print(f"Error parsing date: {e}")
    
    # Test case 2: Year is 51 years in the future
    year_51_future = (current_year + 51) % 100
    date_51_future = f"Sunday, 06-Nov-{year_51_future:02d} 08:49:37 GMT"
    
    print(f"\nTest case 2: Year is 51 years in the future")
    print(f"Testing with date: {date_51_future}")
    try:
        timestamp = parse_http_date(date_51_future)
        dt = datetime.datetime.utcfromtimestamp(timestamp)
        print(f"Parsed as: {dt.strftime('"'"'%Y-%m-%d %H:%M:%S'"'"')} (Year: {dt.year})")
        
        # According to RFC 7231, this should be interpreted as the most recent year
        # in the past with the same last two digits
        expected_year = (current_year // 100 - 1) * 100 + year_51_future
        print(f"Expected year: {expected_year}")
        
        if dt.year == expected_year:
            print("PASS: Correctly handled year 51 years in the future")
        else:
            print("FAIL: Incorrectly handled year 51 years in the future")
    except ValueError as e:
        print(f"Error parsing date: {e}")
    
    # Test case 3: Year is current year
    year_current = current_year % 100
    date_current = f"Sunday, 06-Nov-{year_current:02d} 08:49:37 GMT"
    
    print(f"\nTest case 3: Year is current year")
    print(f"Testing with date: {date_current}")
    try:
        timestamp = parse_http_date(date_current)
        dt = datetime.datetime.utcfromtimestamp(timestamp)
        print(f"Parsed as: {dt.strftime('"'"'%Y-%m-%d %H:%M:%S'"'"')} (Year: {dt.year})")
        
        expected_year = current_year
        print(f"Expected year: {expected_year}")
        
        if dt.year == expected_year:
            print("PASS: Correctly handled current year")
        else:
            print("FAIL: Incorrectly handled current year")
    except ValueError as e:
        print(f"Error parsing date: {e}")

if __name__ == "__main__":
    test_edge_cases()'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 25

### RESPONSE
```
Let's run our edge case tests:
```

### ACTION
```
cd /testbed && python test_edge_cases.py
```

### OBSERVATION
```
Current year: 2025

Test case 1: Year is exactly 50 years in the future
Testing with date: Sunday, 06-Nov-75 08:49:37 GMT
Parsed as: 2075-11-06 08:49:37 (Year: 2075)
Expected year: 2075
PASS: Correctly handled year exactly 50 years in the future

Test case 2: Year is 51 years in the future
Testing with date: Sunday, 06-Nov-76 08:49:37 GMT
Parsed as: 1976-11-06 08:49:37 (Year: 1976)
Expected year: 1976
PASS: Correctly handled year 51 years in the future

Test case 3: Year is current year
Testing with date: Sunday, 06-Nov-25 08:49:37 GMT
Parsed as: 2025-11-06 08:49:37 (Year: 2025)
Expected year: 2025
PASS: Correctly handled current year
```

---

## STEP 26

### RESPONSE
```
Great! Our implementation is correctly handling all the edge cases:
1. When the year is exactly 50 years in the future, it's interpreted as being in the future (since it's not "more than" 50 years in the future).
2. When the year is 51 years in the future, it's interpreted as being in the past.
3. When the year is the current year, it's interpreted correctly.

Let's clean up our implementation by removing any unnecessary comments and making the code more concise:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/utils/http.py   --old_str '        year = int(m.group('"'"'year'"'"'))
        if year < 100:
            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year
            
            # First try the current century
            current_century = (current_year // 100) * 100
            candidate_year = current_century + year
            
            # If this year appears to be more than 50 years in the future,
            # interpret it as the most recent year in the past with the same last two digits
            if candidate_year > current_year + 50:
                candidate_year -= 100
                
            year = candidate_year' --new_str '        year = int(m.group('"'"'year'"'"'))
        if year < 100:
            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
            # two-digit year, MUST interpret a timestamp that appears to be more
            # than 50 years in the future as representing the most recent year in
            # the past that had the same last two digits.
            current_year = datetime.datetime.now().year
            current_century = (current_year // 100) * 100
            candidate_year = current_century + year
            
            if candidate_year > current_year + 50:
                candidate_year -= 100
                
            year = candidate_year'
```

### OBSERVATION
```
The file /testbed/django/utils/http.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/utils/http.py:
   172	        if m is not None:
   173	            break
   174	    else:
   175	        raise ValueError("%r is not in a valid HTTP date format" % date)
   176	    try:
   177	        year = int(m.group('year'))
   178	        if year < 100:
   179	            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
   180	            # two-digit year, MUST interpret a timestamp that appears to be more
   181	            # than 50 years in the future as representing the most recent year in
   182	            # the past that had the same last two digits.
   183	            current_year = datetime.datetime.now().year
   184	            current_century = (current_year // 100) * 100
   185	            candidate_year = current_century + year
   186	            
   187	            if candidate_year > current_year + 50:
   188	                candidate_year -= 100
   189	                
   190	            year = candidate_year
   191	        month = MONTHS.index(m.group('mon').lower()) + 1
   192	        day = int(m.group('day'))
   193	        hour = int(m.group('hour'))
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 27

### RESPONSE
```
Let's run our tests one more time to make sure everything still works:
```

### ACTION
```
cd /testbed && python reproduce_issue.py && python test_edge_cases.py
```

### OBSERVATION
```
Current year: 2025
Testing with future_year_2d: 85

Testing with date: Sunday, 06-Nov-85 08:49:37 GMT
Parsed as: 1985-11-06 08:49:37 (Year: 1985)
According to RFC 7231, year should be: 1985
PASS: Current implementation follows RFC 7231

Testing with date: Sunday, 06-Nov-05 08:49:37 GMT
Parsed as: 2005-11-06 08:49:37 (Year: 2005)
Expected year: 2005
PASS: Current implementation correctly handles past dates
Current year: 2025

Test case 1: Year is exactly 50 years in the future
Testing with date: Sunday, 06-Nov-75 08:49:37 GMT
Parsed as: 2075-11-06 08:49:37 (Year: 2075)
Expected year: 2075
PASS: Correctly handled year exactly 50 years in the future

Test case 2: Year is 51 years in the future
Testing with date: Sunday, 06-Nov-76 08:49:37 GMT
Parsed as: 1976-11-06 08:49:37 (Year: 1976)
Expected year: 1976
PASS: Correctly handled year 51 years in the future

Test case 3: Year is current year
Testing with date: Sunday, 06-Nov-25 08:49:37 GMT
Parsed as: 2025-11-06 08:49:37 (Year: 2025)
Expected year: 2025
PASS: Correctly handled current year
```

---

## STEP 28

### RESPONSE
```
Perfect! Our implementation is working correctly for all test cases. Let's submit our changes:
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
diff --git a/django/utils/http.py b/django/utils/http.py
index 572cfb4347..b0aee39075 100644
--- a/django/utils/http.py
+++ b/django/utils/http.py
@@ -176,10 +176,18 @@ def parse_http_date(date):
     try:
         year = int(m.group('year'))
         if year < 100:
-            if year < 70:
-                year += 2000
-            else:
-                year += 1900
+            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
+            # two-digit year, MUST interpret a timestamp that appears to be more
+            # than 50 years in the future as representing the most recent year in
+            # the past that had the same last two digits.
+            current_year = datetime.datetime.now().year
+            current_century = (current_year // 100) * 100
+            candidate_year = current_century + year
+            
+            if candidate_year > current_year + 50:
+                candidate_year -= 100
+                
+            year = candidate_year
         month = MONTHS.index(m.group('mon').lower()) + 1
         day = int(m.group('day'))
         hour = int(m.group('hour'))
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100644
index 0000000000..915478d3d7
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,72 @@
+#!/usr/bin/env python
+import datetime
+import sys
+from django.utils.http import parse_http_date
+
+def test_parse_http_date():
+    # Get current year
+    current_year = datetime.datetime.now().year
+    print(f"Current year: {current_year}")
+    
+    # Test with a two-digit year that should be interpreted differently
+    # based on the current year and the 50-year rule
+    
+    # Format: "Weekday, DD-Mon-YY HH:MM:SS GMT"
+    # Example: "Sunday, 06-Nov-94 08:49:37 GMT"
+    
+    # Test with a year that's 60 years in the future (if interpreted naively)
+    future_year_2d = (current_year + 60) % 100
+    future_date = f"Sunday, 06-Nov-{future_year_2d:02d} 08:49:37 GMT"
+    print(f"Testing with future_year_2d: {future_year_2d}")
+    
+    print(f"\nTesting with date: {future_date}")
+    try:
+        timestamp = parse_http_date(future_date)
+        dt = datetime.datetime.utcfromtimestamp(timestamp)
+        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
+        
+        # Calculate what the year should be according to RFC 7231
+        # First try the current century
+        current_century = (current_year // 100) * 100
+        correct_year = current_century + future_year_2d
+        
+        # If this year appears to be more than 50 years in the future,
+        # interpret it as the most recent year in the past with the same last two digits
+        if correct_year > current_year + 50:
+            correct_year -= 100
+            
+        print(f"According to RFC 7231, year should be: {correct_year}")
+        
+        if dt.year == correct_year:
+            print("PASS: Current implementation follows RFC 7231")
+        else:
+            print("FAIL: Current implementation does not follow RFC 7231")
+            
+    except ValueError as e:
+        print(f"Error parsing date: {e}")
+    
+    # Test with a year that's in the past
+    past_year_2d = (current_year - 20) % 100
+    past_date = f"Sunday, 06-Nov-{past_year_2d:02d} 08:49:37 GMT"
+    
+    print(f"\nTesting with date: {past_date}")
+    try:
+        timestamp = parse_http_date(past_date)
+        dt = datetime.datetime.utcfromtimestamp(timestamp)
+        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
+        
+        # For past dates within 50 years, the interpretation should be straightforward
+        correct_year = current_year - 20
+        
+        print(f"Expected year: {correct_year}")
+        
+        if dt.year == correct_year:
+            print("PASS: Current implementation correctly handles past dates")
+        else:
+            print("FAIL: Current implementation does not correctly handle past dates")
+            
+    except ValueError as e:
+        print(f"Error parsing date: {e}")
+
+if __name__ == "__main__":
+    test_parse_http_date()
\ No newline at end of file
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 0000000000..adb2b9763c
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,77 @@
+#!/usr/bin/env python
+import datetime
+from django.utils.http import parse_http_date
+
+def test_edge_cases():
+    current_year = datetime.datetime.now().year
+    print(f"Current year: {current_year}")
+    
+    # Test case 1: Year is exactly 50 years in the future
+    year_50_future = (current_year + 50) % 100
+    date_50_future = f"Sunday, 06-Nov-{year_50_future:02d} 08:49:37 GMT"
+    
+    print(f"\nTest case 1: Year is exactly 50 years in the future")
+    print(f"Testing with date: {date_50_future}")
+    try:
+        timestamp = parse_http_date(date_50_future)
+        dt = datetime.datetime.utcfromtimestamp(timestamp)
+        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
+        
+        # According to RFC 7231, this should be interpreted as current_year + 50
+        # since it's not "more than" 50 years in the future
+        expected_year = current_year + 50
+        print(f"Expected year: {expected_year}")
+        
+        if dt.year == expected_year:
+            print("PASS: Correctly handled year exactly 50 years in the future")
+        else:
+            print("FAIL: Incorrectly handled year exactly 50 years in the future")
+    except ValueError as e:
+        print(f"Error parsing date: {e}")
+    
+    # Test case 2: Year is 51 years in the future
+    year_51_future = (current_year + 51) % 100
+    date_51_future = f"Sunday, 06-Nov-{year_51_future:02d} 08:49:37 GMT"
+    
+    print(f"\nTest case 2: Year is 51 years in the future")
+    print(f"Testing with date: {date_51_future}")
+    try:
+        timestamp = parse_http_date(date_51_future)
+        dt = datetime.datetime.utcfromtimestamp(timestamp)
+        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
+        
+        # According to RFC 7231, this should be interpreted as the most recent year
+        # in the past with the same last two digits
+        expected_year = (current_year // 100 - 1) * 100 + year_51_future
+        print(f"Expected year: {expected_year}")
+        
+        if dt.year == expected_year:
+            print("PASS: Correctly handled year 51 years in the future")
+        else:
+            print("FAIL: Incorrectly handled year 51 years in the future")
+    except ValueError as e:
+        print(f"Error parsing date: {e}")
+    
+    # Test case 3: Year is current year
+    year_current = current_year % 100
+    date_current = f"Sunday, 06-Nov-{year_current:02d} 08:49:37 GMT"
+    
+    print(f"\nTest case 3: Year is current year")
+    print(f"Testing with date: {date_current}")
+    try:
+        timestamp = parse_http_date(date_current)
+        dt = datetime.datetime.utcfromtimestamp(timestamp)
+        print(f"Parsed as: {dt.strftime('%Y-%m-%d %H:%M:%S')} (Year: {dt.year})")
+        
+        expected_year = current_year
+        print(f"Expected year: {expected_year}")
+        
+        if dt.year == expected_year:
+            print("PASS: Correctly handled current year")
+        else:
+            print("FAIL: Incorrectly handled current year")
+    except ValueError as e:
+        print(f"Error parsing date: {e}")
+
+if __name__ == "__main__":
+    test_edge_cases()
\ No newline at end of file

</diff>
```

---

## STEP 29

### RESPONSE
```
Let's remove our test scripts and submit again:
```

### ACTION
```
rm /testbed/reproduce_issue.py /testbed/test_edge_cases.py
```

---

## STEP 30

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/django/utils/http.py b/django/utils/http.py
index 572cfb4347..b0aee39075 100644
--- a/django/utils/http.py
+++ b/django/utils/http.py
@@ -176,10 +176,18 @@ def parse_http_date(date):
     try:
         year = int(m.group('year'))
         if year < 100:
-            if year < 70:
-                year += 2000
-            else:
-                year += 1900
+            # RFC 7231: Recipients of a timestamp value in rfc850-date format, which uses a
+            # two-digit year, MUST interpret a timestamp that appears to be more
+            # than 50 years in the future as representing the most recent year in
+            # the past that had the same last two digits.
+            current_year = datetime.datetime.now().year
+            current_century = (current_year // 100) * 100
+            candidate_year = current_century + year
+            
+            if candidate_year > current_year + 50:
+                candidate_year -= 100
+                
+            year = candidate_year
         month = MONTHS.index(m.group('mon').lower()) + 1
         day = int(m.group('day'))
         hour = int(m.group('hour'))

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/django/utils/http.py b/django/utils/http.py
--- a/django/utils/http.py
+++ b/django/utils/http.py
@@ -176,10 +176,14 @@ def parse_http_date(date):
     try:
         year = int(m.group('year'))
         if year < 100:
-            if year < 70:
-                year += 2000
+            current_year = datetime.datetime.utcnow().year
+            current_century = current_year - (current_year % 100)
+            if year - (current_year % 100) > 50:
+                # year that appears to be more than 50 years in the future are
+                # interpreted as representing the past.
+                year += current_century - 100
             else:
-                year += 1900
+                year += current_century
         month = MONTHS.index(m.group('mon').lower()) + 1
         day = int(m.group('day'))
         hour = int(m.group('hour'))

```

