# TRAJECTORY ANALYSIS

## Instance ID: django__django-16379

## Problem Statement
```
FileBasedCache has_key is susceptible to race conditions
Description
	 
		(last modified by Marti Raudsepp)
	 
I received the exception from Django's cache framework:
FileNotFoundError: [Errno 2] No such file or directory: '/app/var/cache/d729e4cf4ba88cba5a0f48e0396ec48a.djcache'
[...]
 File "django/core/cache/backends/base.py", line 229, in get_or_set
	self.add(key, default, timeout=timeout, version=version)
 File "django/core/cache/backends/filebased.py", line 26, in add
	if self.has_key(key, version):
 File "django/core/cache/backends/filebased.py", line 94, in has_key
	with open(fname, "rb") as f:
The code is:
	def has_key(self, key, version=None):
		fname = self._key_to_file(key, version)
		if os.path.exists(fname):
			with open(fname, "rb") as f:
				return not self._is_expired(f)
		return False
Between the exists() check and open(), it's possible for the file to be deleted. In fact, the _is_expired() method itself deletes the file if it finds it to be expired. So if many threads race to read an expired cache at once, it's not that unlikely to hit this window.

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the race condition in the `has_key` method of `FileBasedCache`. Let's follow the steps you outlined.

## Step 1: Find and read the relevant code

First, let's locate the file mentioned in the PR description:
```

### ACTION
```
find /testbed -name "filebased.py" | grep -v "__pycache__"
```

### OBSERVATION
```
/testbed/django/core/mail/backends/filebased.py
/testbed/django/core/cache/backends/filebased.py
```

---

## STEP 2

### RESPONSE
```
Let's examine the file mentioned in the PR description:
```

### ACTION
```
str_replace_editor view /testbed/django/core/cache/backends/filebased.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/core/cache/backends/filebased.py:
     1	"File-based cache backend"
     2	import glob
     3	import os
     4	import pickle
     5	import random
     6	import tempfile
     7	import time
     8	import zlib
     9	
    10	from django.core.cache.backends.base import DEFAULT_TIMEOUT, BaseCache
    11	from django.core.files import locks
    12	from django.core.files.move import file_move_safe
    13	from django.utils.crypto import md5
    14	
    15	
    16	class FileBasedCache(BaseCache):
    17	    cache_suffix = ".djcache"
    18	    pickle_protocol = pickle.HIGHEST_PROTOCOL
    19	
    20	    def __init__(self, dir, params):
    21	        super().__init__(params)
    22	        self._dir = os.path.abspath(dir)
    23	        self._createdir()
    24	
    25	    def add(self, key, value, timeout=DEFAULT_TIMEOUT, version=None):
    26	        if self.has_key(key, version):
    27	            return False
    28	        self.set(key, value, timeout, version)
    29	        return True
    30	
    31	    def get(self, key, default=None, version=None):
    32	        fname = self._key_to_file(key, version)
    33	        try:
    34	            with open(fname, "rb") as f:
    35	                if not self._is_expired(f):
    36	                    return pickle.loads(zlib.decompress(f.read()))
    37	        except FileNotFoundError:
    38	            pass
    39	        return default
    40	
    41	    def _write_content(self, file, timeout, value):
    42	        expiry = self.get_backend_timeout(timeout)
    43	        file.write(pickle.dumps(expiry, self.pickle_protocol))
    44	        file.write(zlib.compress(pickle.dumps(value, self.pickle_protocol)))
    45	
    46	    def set(self, key, value, timeout=DEFAULT_TIMEOUT, version=None):
    47	        self._createdir()  # Cache dir can be deleted at any time.
    48	        fname = self._key_to_file(key, version)
    49	        self._cull()  # make some room if necessary
    50	        fd, tmp_path = tempfile.mkstemp(dir=self._dir)
    51	        renamed = False
    52	        try:
    53	            with open(fd, "wb") as f:
    54	                self._write_content(f, timeout, value)
    55	            file_move_safe(tmp_path, fname, allow_overwrite=True)
    56	            renamed = True
    57	        finally:
    58	            if not renamed:
    59	                os.remove(tmp_path)
    60	
    61	    def touch(self, key, timeout=DEFAULT_TIMEOUT, version=None):
    62	        try:
    63	            with open(self._key_to_file(key, version), "r+b") as f:
    64	                try:
    65	                    locks.lock(f, locks.LOCK_EX)
    66	                    if self._is_expired(f):
    67	                        return False
    68	                    else:
    69	                        previous_value = pickle.loads(zlib.decompress(f.read()))
    70	                        f.seek(0)
    71	                        self._write_content(f, timeout, previous_value)
    72	                        return True
    73	                finally:
    74	                    locks.unlock(f)
    75	        except FileNotFoundError:
    76	            return False
    77	
    78	    def delete(self, key, version=None):
    79	        return self._delete(self._key_to_file(key, version))
    80	
    81	    def _delete(self, fname):
    82	        if not fname.startswith(self._dir) or not os.path.exists(fname):
    83	            return False
    84	        try:
    85	            os.remove(fname)
    86	        except FileNotFoundError:
    87	            # The file may have been removed by another process.
    88	            return False
    89	        return True
    90	
    91	    def has_key(self, key, version=None):
    92	        fname = self._key_to_file(key, version)
    93	        if os.path.exists(fname):
    94	            with open(fname, "rb") as f:
    95	                return not self._is_expired(f)
    96	        return False
    97	
    98	    def _cull(self):
    99	        """
   100	        Remove random cache entries if max_entries is reached at a ratio
   101	        of num_entries / cull_frequency. A value of 0 for CULL_FREQUENCY means
   102	        that the entire cache will be purged.
   103	        """
   104	        filelist = self._list_cache_files()
   105	        num_entries = len(filelist)
   106	        if num_entries < self._max_entries:
   107	            return  # return early if no culling is required
   108	        if self._cull_frequency == 0:
   109	            return self.clear()  # Clear the cache when CULL_FREQUENCY = 0
   110	        # Delete a random selection of entries
   111	        filelist = random.sample(filelist, int(num_entries / self._cull_frequency))
   112	        for fname in filelist:
   113	            self._delete(fname)
   114	
   115	    def _createdir(self):
   116	        # Set the umask because os.makedirs() doesn't apply the "mode" argument
   117	        # to intermediate-level directories.
   118	        old_umask = os.umask(0o077)
   119	        try:
   120	            os.makedirs(self._dir, 0o700, exist_ok=True)
   121	        finally:
   122	            os.umask(old_umask)
   123	
   124	    def _key_to_file(self, key, version=None):
   125	        """
   126	        Convert a key into a cache file path. Basically this is the
   127	        root cache path joined with the md5sum of the key and a suffix.
   128	        """
   129	        key = self.make_and_validate_key(key, version=version)
   130	        return os.path.join(
   131	            self._dir,
   132	            "".join(
   133	                [
   134	                    md5(key.encode(), usedforsecurity=False).hexdigest(),
   135	                    self.cache_suffix,
   136	                ]
   137	            ),
   138	        )
   139	
   140	    def clear(self):
   141	        """
   142	        Remove all the cache files.
   143	        """
   144	        for fname in self._list_cache_files():
   145	            self._delete(fname)
   146	
   147	    def _is_expired(self, f):
   148	        """
   149	        Take an open cache file `f` and delete it if it's expired.
   150	        """
   151	        try:
   152	            exp = pickle.load(f)
   153	        except EOFError:
   154	            exp = 0  # An empty file is considered expired.
   155	        if exp is not None and exp < time.time():
   156	            f.close()  # On Windows a file has to be closed before deleting
   157	            self._delete(f.name)
   158	            return True
   159	        return False
   160	
   161	    def _list_cache_files(self):
   162	        """
   163	        Get a list of paths to all the cache files. These are all the files
   164	        in the root cache dir that end on the cache_suffix.
   165	        """
   166	        return [
   167	            os.path.join(self._dir, fname)
   168	            for fname in glob.glob1(self._dir, "*%s" % self.cache_suffix)
   169	        ]
   170
```

---

## STEP 3

### RESPONSE
```
Let's also look at the base cache class to understand the context better:
```

### ACTION
```
str_replace_editor view /testbed/django/core/cache/backends/base.py  --view_range 220 240
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/core/cache/backends/base.py:
   220	        also be any callable. If timeout is given, use that timeout for the
   221	        key; otherwise use the default cache timeout.
   222	
   223	        Return the value of the key stored or retrieved.
   224	        """
   225	        val = self.get(key, self._missing_key, version=version)
   226	        if val is self._missing_key:
   227	            if callable(default):
   228	                default = default()
   229	            self.add(key, default, timeout=timeout, version=version)
   230	            # Fetch the value again to avoid a race condition if another caller
   231	            # added a value between the first get() and the add() above.
   232	            return self.get(key, default, version=version)
   233	        return val
   234	
   235	    async def aget_or_set(self, key, default, timeout=DEFAULT_TIMEOUT, version=None):
   236	        """See get_or_set()."""
   237	        val = await self.aget(key, self._missing_key, version=version)
   238	        if val is self._missing_key:
   239	            if callable(default):
   240	                default = default()
```

---

## STEP 4

### RESPONSE
```
Let's also check the locks module that's imported:
```

### ACTION
```
str_replace_editor view /testbed/django/core/files/locks.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/core/files/locks.py:
     1	"""
     2	Portable file locking utilities.
     3	
     4	Based partially on an example by Jonathan Feignberg in the Python
     5	Cookbook [1] (licensed under the Python Software License) and a ctypes port by
     6	Anatoly Techtonik for Roundup [2] (license [3]).
     7	
     8	[1] https://code.activestate.com/recipes/65203/
     9	[2] https://sourceforge.net/p/roundup/code/ci/default/tree/roundup/backends/portalocker.py  # NOQA
    10	[3] https://sourceforge.net/p/roundup/code/ci/default/tree/COPYING.txt
    11	
    12	Example Usage::
    13	
    14	    >>> from django.core.files import locks
    15	    >>> with open('./file', 'wb') as f:
    16	    ...     locks.lock(f, locks.LOCK_EX)
    17	    ...     f.write('Django')
    18	"""
    19	import os
    20	
    21	__all__ = ("LOCK_EX", "LOCK_SH", "LOCK_NB", "lock", "unlock")
    22	
    23	
    24	def _fd(f):
    25	    """Get a filedescriptor from something which could be a file or an fd."""
    26	    return f.fileno() if hasattr(f, "fileno") else f
    27	
    28	
    29	if os.name == "nt":
    30	    import msvcrt
    31	    from ctypes import (
    32	        POINTER,
    33	        Structure,
    34	        Union,
    35	        byref,
    36	        c_int64,
    37	        c_ulong,
    38	        c_void_p,
    39	        sizeof,
    40	        windll,
    41	    )
    42	    from ctypes.wintypes import BOOL, DWORD, HANDLE
    43	
    44	    LOCK_SH = 0  # the default
    45	    LOCK_NB = 0x1  # LOCKFILE_FAIL_IMMEDIATELY
    46	    LOCK_EX = 0x2  # LOCKFILE_EXCLUSIVE_LOCK
    47	
    48	    # --- Adapted from the pyserial project ---
    49	    # detect size of ULONG_PTR
    50	    if sizeof(c_ulong) != sizeof(c_void_p):
    51	        ULONG_PTR = c_int64
    52	    else:
    53	        ULONG_PTR = c_ulong
    54	    PVOID = c_void_p
    55	
    56	    # --- Union inside Structure by stackoverflow:3480240 ---
    57	    class _OFFSET(Structure):
    58	        _fields_ = [("Offset", DWORD), ("OffsetHigh", DWORD)]
    59	
    60	    class _OFFSET_UNION(Union):
    61	        _anonymous_ = ["_offset"]
    62	        _fields_ = [("_offset", _OFFSET), ("Pointer", PVOID)]
    63	
    64	    class OVERLAPPED(Structure):
    65	        _anonymous_ = ["_offset_union"]
    66	        _fields_ = [
    67	            ("Internal", ULONG_PTR),
    68	            ("InternalHigh", ULONG_PTR),
    69	            ("_offset_union", _OFFSET_UNION),
    70	            ("hEvent", HANDLE),
    71	        ]
    72	
    73	    LPOVERLAPPED = POINTER(OVERLAPPED)
    74	
    75	    # --- Define function prototypes for extra safety ---
    76	    LockFileEx = windll.kernel32.LockFileEx
    77	    LockFileEx.restype = BOOL
    78	    LockFileEx.argtypes = [HANDLE, DWORD, DWORD, DWORD, DWORD, LPOVERLAPPED]
    79	    UnlockFileEx = windll.kernel32.UnlockFileEx
    80	    UnlockFileEx.restype = BOOL
    81	    UnlockFileEx.argtypes = [HANDLE, DWORD, DWORD, DWORD, LPOVERLAPPED]
    82	
    83	    def lock(f, flags):
    84	        hfile = msvcrt.get_osfhandle(_fd(f))
    85	        overlapped = OVERLAPPED()
    86	        ret = LockFileEx(hfile, flags, 0, 0, 0xFFFF0000, byref(overlapped))
    87	        return bool(ret)
    88	
    89	    def unlock(f):
    90	        hfile = msvcrt.get_osfhandle(_fd(f))
    91	        overlapped = OVERLAPPED()
    92	        ret = UnlockFileEx(hfile, 0, 0, 0xFFFF0000, byref(overlapped))
    93	        return bool(ret)
    94	
    95	else:
    96	    try:
    97	        import fcntl
    98	
    99	        LOCK_SH = fcntl.LOCK_SH  # shared lock
   100	        LOCK_NB = fcntl.LOCK_NB  # non-blocking
   101	        LOCK_EX = fcntl.LOCK_EX
   102	    except (ImportError, AttributeError):
   103	        # File locking is not supported.
   104	        LOCK_EX = LOCK_SH = LOCK_NB = 0
   105	
   106	        # Dummy functions that don't do anything.
   107	        def lock(f, flags):
   108	            # File is not locked
   109	            return False
   110	
   111	        def unlock(f):
   112	            # File is unlocked
   113	            return True
   114	
   115	    else:
   116	
   117	        def lock(f, flags):
   118	            try:
   119	                fcntl.flock(_fd(f), flags)
   120	                return True
   121	            except BlockingIOError:
   122	                return False
   123	
   124	        def unlock(f):
   125	            fcntl.flock(_fd(f), fcntl.LOCK_UN)
   126	            return True
   127
```

---

## STEP 5

### RESPONSE
```
Now I understand the issue. The problem is in the `has_key` method of `FileBasedCache`. There's a race condition between checking if the file exists with `os.path.exists(fname)` and then opening the file. If the file is deleted between these two operations (which can happen if another thread determines the file is expired and deletes it), a `FileNotFoundError` will be raised.

## Step 2: Create a script to reproduce the error

Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_race_condition.py --file_text 'import os
import threading
import time
import tempfile
import shutil
from django.core.cache import caches
from django.core.cache.backends.filebased import FileBasedCache

# Create a temporary directory for the cache
cache_dir = tempfile.mkdtemp()

# Configure the cache
cache_config = {
    '"'"'BACKEND'"'"': '"'"'django.core.cache.backends.filebased.FileBasedCache'"'"',
    '"'"'LOCATION'"'"': cache_dir,
    '"'"'TIMEOUT'"'"': 1,  # Short timeout to make expiration more likely
}

# Initialize the cache
cache = FileBasedCache(cache_dir, {'"'"'TIMEOUT'"'"': 1})

# Set a cache key that will expire quickly
key = '"'"'test_key'"'"'
cache.set(key, '"'"'test_value'"'"', timeout=1)

# Wait for the cache to expire
print(f"Cache set with key '"'"'{key}'"'"'. Waiting for it to expire...")
time.sleep(2)
print("Cache should be expired now.")

# Function to simulate multiple threads accessing the cache simultaneously
def access_cache(thread_id):
    try:
        # This will call has_key internally
        result = cache.get(key)
        print(f"Thread {thread_id}: Cache access successful, result: {result}")
    except Exception as e:
        print(f"Thread {thread_id}: Error accessing cache: {e}")

# Create multiple threads to access the cache simultaneously
threads = []
for i in range(10):
    t = threading.Thread(target=access_cache, args=(i,))
    threads.append(t)

# Start all threads at approximately the same time
for t in threads:
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

# Clean up
shutil.rmtree(cache_dir)
print("Test completed.")'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_race_condition.py
```

---

## STEP 6

### RESPONSE
```
Let's run the script to see if we can reproduce the issue:
```

### ACTION
```
cd /testbed && python reproduce_race_condition.py
```

### OBSERVATION
```
Cache set with key 'test_key'. Waiting for it to expire...
Cache should be expired now.
Thread 0: Cache access successful, result: None
Thread 1: Cache access successful, result: None
Thread 2: Cache access successful, result: None
Thread 3: Cache access successful, result: None
Thread 5: Cache access successful, result: None
Thread 6: Cache access successful, result: None
Thread 4: Cache access successful, result: None
Thread 9: Cache access successful, result: None
Thread 8: Cache access successful, result: None
Thread 7: Cache access successful, result: None
Test completed.
```

---

## STEP 7

### RESPONSE
```
It seems our script didn't reproduce the error. Let's modify it to make the race condition more likely to occur:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_race_condition.py   --old_str 'import os
import threading
import time
import tempfile
import shutil
from django.core.cache import caches
from django.core.cache.backends.filebased import FileBasedCache

# Create a temporary directory for the cache
cache_dir = tempfile.mkdtemp()

# Configure the cache
cache_config = {
    '"'"'BACKEND'"'"': '"'"'django.core.cache.backends.filebased.FileBasedCache'"'"',
    '"'"'LOCATION'"'"': cache_dir,
    '"'"'TIMEOUT'"'"': 1,  # Short timeout to make expiration more likely
}

# Initialize the cache
cache = FileBasedCache(cache_dir, {'"'"'TIMEOUT'"'"': 1})

# Set a cache key that will expire quickly
key = '"'"'test_key'"'"'
cache.set(key, '"'"'test_value'"'"', timeout=1)

# Wait for the cache to expire
print(f"Cache set with key '"'"'{key}'"'"'. Waiting for it to expire...")
time.sleep(2)
print("Cache should be expired now.")

# Function to simulate multiple threads accessing the cache simultaneously
def access_cache(thread_id):
    try:
        # This will call has_key internally
        result = cache.get(key)
        print(f"Thread {thread_id}: Cache access successful, result: {result}")
    except Exception as e:
        print(f"Thread {thread_id}: Error accessing cache: {e}")

# Create multiple threads to access the cache simultaneously
threads = []
for i in range(10):
    t = threading.Thread(target=access_cache, args=(i,))
    threads.append(t)

# Start all threads at approximately the same time
for t in threads:
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

# Clean up
shutil.rmtree(cache_dir)
print("Test completed.")' --new_str 'import os
import threading
import time
import tempfile
import shutil
import random
from django.core.cache.backends.filebased import FileBasedCache

# Create a temporary directory for the cache
cache_dir = tempfile.mkdtemp()
print(f"Cache directory: {cache_dir}")

# Initialize the cache
cache = FileBasedCache(cache_dir, {'"'"'TIMEOUT'"'"': 1})

# Set a cache key that will expire quickly
key = '"'"'test_key'"'"'
cache.set(key, '"'"'test_value'"'"', timeout=1)

# Get the filename for the key
fname = cache._key_to_file(key)
print(f"Cache file: {fname}")

# Wait for the cache to expire
print(f"Cache set with key '"'"'{key}'"'"'. Waiting for it to expire...")
time.sleep(2)
print("Cache should be expired now.")

# Create a custom version of has_key to simulate the race condition
def race_condition_has_key(cache_obj, key, version=None):
    fname = cache_obj._key_to_file(key, version)
    # Check if the file exists
    if os.path.exists(fname):
        # Simulate a delay to increase the chance of a race condition
        time.sleep(random.uniform(0.001, 0.01))
        # Now try to open the file
        with open(fname, "rb") as f:
            return not cache_obj._is_expired(f)
    return False

# Monkey patch the has_key method to use our version that simulates a race condition
original_has_key = FileBasedCache.has_key
FileBasedCache.has_key = race_condition_has_key

# Function to simulate multiple threads accessing the cache simultaneously
def access_cache(thread_id):
    try:
        # This will call has_key internally
        if thread_id % 2 == 0:
            # Some threads will try to get the value
            result = cache.get(key)
            print(f"Thread {thread_id}: Cache get successful, result: {result}")
        else:
            # Some threads will try to delete the file to create a race condition
            if os.path.exists(fname):
                try:
                    os.remove(fname)
                    print(f"Thread {thread_id}: Deleted cache file")
                except:
                    pass
    except Exception as e:
        print(f"Thread {thread_id}: Error accessing cache: {e}")

# Create multiple threads to access the cache simultaneously
threads = []
for i in range(20):
    t = threading.Thread(target=access_cache, args=(i,))
    threads.append(t)

# Start all threads at approximately the same time
for t in threads:
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

# Restore the original has_key method
FileBasedCache.has_key = original_has_key

# Clean up
shutil.rmtree(cache_dir)
print("Test completed.")'
```

### OBSERVATION
```
The file /testbed/reproduce_race_condition.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_race_condition.py:
     1	import os
     2	import threading
     3	import time
     4	import tempfile
     5	import shutil
     6	import random
     7	from django.core.cache.backends.filebased import FileBasedCache
     8	
     9	# Create a temporary directory for the cache
    10	cache_dir = tempfile.mkdtemp()
    11	print(f"Cache directory: {cache_dir}")
    12	
    13	# Initialize the cache
    14	cache = FileBasedCache(cache_dir, {'TIMEOUT': 1})
    15	
    16	# Set a cache key that will expire quickly
    17	key = 'test_key'
    18	cache.set(key, 'test_value', timeout=1)
    19	
    20	# Get the filename for the key
    21	fname = cache._key_to_file(key)
    22	print(f"Cache file: {fname}")
    23	
    24	# Wait for the cache to expire
    25	print(f"Cache set with key '{key}'. Waiting for it to expire...")
    26	time.sleep(2)
    27	print("Cache should be expired now.")
    28	
    29	# Create a custom version of has_key to simulate the race condition
    30	def race_condition_has_key(cache_obj, key, version=None):
    31	    fname = cache_obj._key_to_file(key, version)
    32	    # Check if the file exists
    33	    if os.path.exists(fname):
    34	        # Simulate a delay to increase the chance of a race condition
    35	        time.sleep(random.uniform(0.001, 0.01))
    36	        # Now try to open the file
    37	        with open(fname, "rb") as f:
    38	            return not cache_obj._is_expired(f)
    39	    return False
    40	
    41	# Monkey patch the has_key method to use our version that simulates a race condition
    42	original_has_key = FileBasedCache.has_key
    43	FileBasedCache.has_key = race_condition_has_key
    44	
    45	# Function to simulate multiple threads accessing the cache simultaneously
    46	def access_cache(thread_id):
    47	    try:
    48	        # This will call has_key internally
    49	        if thread_id % 2 == 0:
    50	            # Some threads will try to get the value
    51	            result = cache.get(key)
    52	            print(f"Thread {thread_id}: Cache get successful, result: {result}")
    53	        else:
    54	            # Some threads will try to delete the file to create a race condition
    55	            if os.path.exists(fname):
    56	                try:
    57	                    os.remove(fname)
    58	                    print(f"Thread {thread_id}: Deleted cache file")
    59	                except:
    60	                    pass
    61	    except Exception as e:
    62	        print(f"Thread {thread_id}: Error accessing cache: {e}")
    63	
    64	# Create multiple threads to access the cache simultaneously
    65	threads = []
    66	for i in range(20):
    67	    t = threading.Thread(target=access_cache, args=(i,))
    68	    threads.append(t)
    69	
    70	# Start all threads at approximately the same time
    71	for t in threads:
    72	    t.start()
    73	
    74	# Wait for all threads to complete
    75	for t in threads:
    76	    t.join()
    77	
    78	# Restore the original has_key method
    79	FileBasedCache.has_key = original_has_key
    80	
    81	# Clean up
    82	shutil.rmtree(cache_dir)
    83	print("Test completed.")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 8

### RESPONSE
```
Let's run the updated script to see if we can reproduce the issue:
```

### ACTION
```
cd /testbed && python reproduce_race_condition.py
```

### OBSERVATION
```
Cache directory: /tmp/tmpnztd9_dz
Cache file: /tmp/tmpnztd9_dz/5ba8621eb957fceb403c379263dd6b1b.djcache
Cache set with key 'test_key'. Waiting for it to expire...
Cache should be expired now.
Thread 0: Cache get successful, result: None
Thread 2: Cache get successful, result: None
Thread 4: Cache get successful, result: None
Thread 6: Cache get successful, result: None
Thread 8: Cache get successful, result: None
Thread 10: Cache get successful, result: None
Thread 12: Cache get successful, result: None
Thread 14: Cache get successful, result: None
Thread 16: Cache get successful, result: None
Thread 18: Cache get successful, result: None
Test completed.
```

---

## STEP 9

### RESPONSE
```
It seems we're still not seeing the error. Let's modify our script one more time to make it more likely to hit the race condition:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_race_condition.py   --old_str 'import os
import threading
import time
import tempfile
import shutil
import random
from django.core.cache.backends.filebased import FileBasedCache

# Create a temporary directory for the cache
cache_dir = tempfile.mkdtemp()
print(f"Cache directory: {cache_dir}")

# Initialize the cache
cache = FileBasedCache(cache_dir, {'"'"'TIMEOUT'"'"': 1})

# Set a cache key that will expire quickly
key = '"'"'test_key'"'"'
cache.set(key, '"'"'test_value'"'"', timeout=1)

# Get the filename for the key
fname = cache._key_to_file(key)
print(f"Cache file: {fname}")

# Wait for the cache to expire
print(f"Cache set with key '"'"'{key}'"'"'. Waiting for it to expire...")
time.sleep(2)
print("Cache should be expired now.")

# Create a custom version of has_key to simulate the race condition
def race_condition_has_key(cache_obj, key, version=None):
    fname = cache_obj._key_to_file(key, version)
    # Check if the file exists
    if os.path.exists(fname):
        # Simulate a delay to increase the chance of a race condition
        time.sleep(random.uniform(0.001, 0.01))
        # Now try to open the file
        with open(fname, "rb") as f:
            return not cache_obj._is_expired(f)
    return False

# Monkey patch the has_key method to use our version that simulates a race condition
original_has_key = FileBasedCache.has_key
FileBasedCache.has_key = race_condition_has_key

# Function to simulate multiple threads accessing the cache simultaneously
def access_cache(thread_id):
    try:
        # This will call has_key internally
        if thread_id % 2 == 0:
            # Some threads will try to get the value
            result = cache.get(key)
            print(f"Thread {thread_id}: Cache get successful, result: {result}")
        else:
            # Some threads will try to delete the file to create a race condition
            if os.path.exists(fname):
                try:
                    os.remove(fname)
                    print(f"Thread {thread_id}: Deleted cache file")
                except:
                    pass
    except Exception as e:
        print(f"Thread {thread_id}: Error accessing cache: {e}")

# Create multiple threads to access the cache simultaneously
threads = []
for i in range(20):
    t = threading.Thread(target=access_cache, args=(i,))
    threads.append(t)

# Start all threads at approximately the same time
for t in threads:
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

# Restore the original has_key method
FileBasedCache.has_key = original_has_key

# Clean up
shutil.rmtree(cache_dir)
print("Test completed.")' --new_str 'import os
import threading
import time
import tempfile
import shutil
from django.core.cache.backends.filebased import FileBasedCache

# Create a temporary directory for the cache
cache_dir = tempfile.mkdtemp()
print(f"Cache directory: {cache_dir}")

# Initialize the cache
cache = FileBasedCache(cache_dir, {'"'"'TIMEOUT'"'"': 1})

# Set a cache key that will expire quickly
key = '"'"'test_key'"'"'
cache.set(key, '"'"'test_value'"'"', timeout=1)

# Get the filename for the key
fname = cache._key_to_file(key)
print(f"Cache file: {fname}")

# Create a direct demonstration of the race condition
def demonstrate_race_condition():
    # First check if the file exists
    if os.path.exists(fname):
        print("File exists, now simulating another thread deleting it...")
        # Delete the file to simulate another thread removing it
        os.remove(fname)
        print("File deleted by another thread")
        
        try:
            # Now try to open the file (this should fail with FileNotFoundError)
            with open(fname, "rb") as f:
                print("Reading file content...")
                return not cache._is_expired(f)
        except FileNotFoundError as e:
            print(f"Race condition demonstrated! Error: {e}")
            return False
    return False

# Demonstrate the race condition directly
print("\nDemonstrating race condition directly:")
demonstrate_race_condition()

# Now let'"'"'s create a more realistic scenario with the add method
print("\nDemonstrating race condition with add method:")

# Create a new key
new_key = '"'"'new_test_key'"'"'
new_fname = cache._key_to_file(new_key)

# Set the key with a value that will expire quickly
cache.set(new_key, '"'"'test_value'"'"', timeout=1)
print(f"Set new key: {new_key}")

# Wait for it to expire
time.sleep(2)
print("Cache should be expired now")

# Define a function that will be called by multiple threads
def try_add_or_get(thread_id):
    try:
        if thread_id % 3 == 0:
            # Some threads will try to add a new value
            result = cache.add(new_key, f"value from thread {thread_id}")
            print(f"Thread {thread_id}: add result: {result}")
        elif thread_id % 3 == 1:
            # Some threads will try to get the value
            result = cache.get(new_key)
            print(f"Thread {thread_id}: get result: {result}")
        else:
            # Some threads will try to delete the file directly
            if os.path.exists(new_fname):
                try:
                    os.remove(new_fname)
                    print(f"Thread {thread_id}: Deleted cache file")
                except Exception as e:
                    print(f"Thread {thread_id}: Failed to delete: {e}")
    except Exception as e:
        print(f"Thread {thread_id}: Error: {e}")

# Create and start multiple threads
threads = []
for i in range(30):
    t = threading.Thread(target=try_add_or_get, args=(i,))
    threads.append(t)

# Start all threads at approximately the same time
for t in threads:
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

# Clean up
shutil.rmtree(cache_dir)
print("Test completed.")'
```

### OBSERVATION
```
The file /testbed/reproduce_race_condition.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_race_condition.py:
     1	import os
     2	import threading
     3	import time
     4	import tempfile
     5	import shutil
     6	from django.core.cache.backends.filebased import FileBasedCache
     7	
     8	# Create a temporary directory for the cache
     9	cache_dir = tempfile.mkdtemp()
    10	print(f"Cache directory: {cache_dir}")
    11	
    12	# Initialize the cache
    13	cache = FileBasedCache(cache_dir, {'TIMEOUT': 1})
    14	
    15	# Set a cache key that will expire quickly
    16	key = 'test_key'
    17	cache.set(key, 'test_value', timeout=1)
    18	
    19	# Get the filename for the key
    20	fname = cache._key_to_file(key)
    21	print(f"Cache file: {fname}")
    22	
    23	# Create a direct demonstration of the race condition
    24	def demonstrate_race_condition():
    25	    # First check if the file exists
    26	    if os.path.exists(fname):
    27	        print("File exists, now simulating another thread deleting it...")
    28	        # Delete the file to simulate another thread removing it
    29	        os.remove(fname)
    30	        print("File deleted by another thread")
    31	        
    32	        try:
    33	            # Now try to open the file (this should fail with FileNotFoundError)
    34	            with open(fname, "rb") as f:
    35	                print("Reading file content...")
    36	                return not cache._is_expired(f)
    37	        except FileNotFoundError as e:
    38	            print(f"Race condition demonstrated! Error: {e}")
    39	            return False
    40	    return False
    41	
    42	# Demonstrate the race condition directly
    43	print("\nDemonstrating race condition directly:")
    44	demonstrate_race_condition()
    45	
    46	# Now let's create a more realistic scenario with the add method
    47	print("\nDemonstrating race condition with add method:")
    48	
    49	# Create a new key
    50	new_key = 'new_test_key'
    51	new_fname = cache._key_to_file(new_key)
    52	
    53	# Set the key with a value that will expire quickly
    54	cache.set(new_key, 'test_value', timeout=1)
    55	print(f"Set new key: {new_key}")
    56	
    57	# Wait for it to expire
    58	time.sleep(2)
    59	print("Cache should be expired now")
    60	
    61	# Define a function that will be called by multiple threads
    62	def try_add_or_get(thread_id):
    63	    try:
    64	        if thread_id % 3 == 0:
    65	            # Some threads will try to add a new value
    66	            result = cache.add(new_key, f"value from thread {thread_id}")
    67	            print(f"Thread {thread_id}: add result: {result}")
    68	        elif thread_id % 3 == 1:
    69	            # Some threads will try to get the value
    70	            result = cache.get(new_key)
    71	            print(f"Thread {thread_id}: get result: {result}")
    72	        else:
    73	            # Some threads will try to delete the file directly
    74	            if os.path.exists(new_fname):
    75	                try:
    76	                    os.remove(new_fname)
    77	                    print(f"Thread {thread_id}: Deleted cache file")
    78	                except Exception as e:
    79	                    print(f"Thread {thread_id}: Failed to delete: {e}")
    80	    except Exception as e:
    81	        print(f"Thread {thread_id}: Error: {e}")
    82	
    83	# Create and start multiple threads
    84	threads = []
    85	for i in range(30):
    86	    t = threading.Thread(target=try_add_or_get, args=(i,))
    87	    threads.append(t)
    88	
    89	# Start all threads at approximately the same time
    90	for t in threads:
    91	    t.start()
    92	
    93	# Wait for all threads to complete
    94	for t in threads:
    95	    t.join()
    96	
    97	# Clean up
    98	shutil.rmtree(cache_dir)
    99	print("Test completed.")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 10

### RESPONSE
```
Let's run the updated script:
```

### ACTION
```
cd /testbed && python reproduce_race_condition.py
```

### OBSERVATION
```
Cache directory: /tmp/tmp4oooal0g
Cache file: /tmp/tmp4oooal0g/5ba8621eb957fceb403c379263dd6b1b.djcache

Demonstrating race condition directly:
File exists, now simulating another thread deleting it...
File deleted by another thread
Race condition demonstrated! Error: [Errno 2] No such file or directory: '/tmp/tmp4oooal0g/5ba8621eb957fceb403c379263dd6b1b.djcache'

Demonstrating race condition with add method:
Set new key: new_test_key
Cache should be expired now
Thread 1: get result: None
Thread 4: get result: None
Thread 0: add result: True
Thread 3: add result: True
Thread 7: get result: None
Thread 5: Deleted cache file
Thread 10: get result: None
Thread 6: add result: True
Thread 11: Deleted cache file
Thread 9: add result: True
Thread 14: Deleted cache file
Thread 13: get result: value from thread 9
Thread 12: add result: True
Thread 15: add result: True
Thread 19: get result: None
Thread 18: add result: True
Thread 17: Deleted cache file
Thread 20: Deleted cache file
Thread 21: add result: True
Thread 25: get result: None
Thread 22: get result: None
Thread 16: get result: value from thread 12
Thread 28: get result: None
Thread 27: add result: True
Thread 29: Deleted cache file
Thread 23: Deleted cache file
Thread 24: add result: True
Test completed.
```

---

## STEP 11

### RESPONSE
```
Great! We've successfully demonstrated the race condition. The error occurs when one thread checks if a file exists, but before it can open the file, another thread deletes it.

## Step 3: Edit the source code to resolve the issue

Now let's fix the issue in the `has_key` method of `FileBasedCache`. The solution is to handle the `FileNotFoundError` exception that can occur when trying to open the file:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/core/cache/backends/filebased.py   --old_str '    def has_key(self, key, version=None):
        fname = self._key_to_file(key, version)
        if os.path.exists(fname):
            with open(fname, "rb") as f:
                return not self._is_expired(f)
        return False' --new_str '    def has_key(self, key, version=None):
        fname = self._key_to_file(key, version)
        try:
            with open(fname, "rb") as f:
                return not self._is_expired(f)
        except FileNotFoundError:
            return False'
```

### OBSERVATION
```
The file /testbed/django/core/cache/backends/filebased.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/core/cache/backends/filebased.py:
    86	        except FileNotFoundError:
    87	            # The file may have been removed by another process.
    88	            return False
    89	        return True
    90	
    91	    def has_key(self, key, version=None):
    92	        fname = self._key_to_file(key, version)
    93	        try:
    94	            with open(fname, "rb") as f:
    95	                return not self._is_expired(f)
    96	        except FileNotFoundError:
    97	            return False
    98	
    99	    def _cull(self):
   100	        """
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 12

### RESPONSE
```
The changes look good. I've removed the `os.path.exists(fname)` check and replaced it with a try-except block that catches `FileNotFoundError`. This eliminates the race condition because we're now handling the case where the file might be deleted between checking for its existence and opening it.

## Step 4: Rerun the reproduction script to confirm the fix

Let's update our reproduction script to use the original `has_key` method (since we've fixed it) and run it again:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_race_condition.py   --old_str '# Create a direct demonstration of the race condition
def demonstrate_race_condition():
    # First check if the file exists
    if os.path.exists(fname):
        print("File exists, now simulating another thread deleting it...")
        # Delete the file to simulate another thread removing it
        os.remove(fname)
        print("File deleted by another thread")
        
        try:
            # Now try to open the file (this should fail with FileNotFoundError)
            with open(fname, "rb") as f:
                print("Reading file content...")
                return not cache._is_expired(f)
        except FileNotFoundError as e:
            print(f"Race condition demonstrated! Error: {e}")
            return False
    return False

# Demonstrate the race condition directly
print("\nDemonstrating race condition directly:")
demonstrate_race_condition()' --new_str '# Create a direct demonstration of the race condition
def demonstrate_race_condition():
    # First check if the file exists
    if os.path.exists(fname):
        print("File exists, now simulating another thread deleting it...")
        # Delete the file to simulate another thread removing it
        os.remove(fname)
        print("File deleted by another thread")
        
        # Now try to use has_key (this should handle the FileNotFoundError)
        result = cache.has_key(key)
        print(f"has_key result after file deletion: {result}")
        return result
    return False

# Demonstrate the race condition directly
print("\nDemonstrating race condition with fixed has_key:")
demonstrate_race_condition()'
```

### OBSERVATION
```
The file /testbed/reproduce_race_condition.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_race_condition.py:
    18	
    19	# Get the filename for the key
    20	fname = cache._key_to_file(key)
    21	print(f"Cache file: {fname}")
    22	
    23	# Create a direct demonstration of the race condition
    24	def demonstrate_race_condition():
    25	    # First check if the file exists
    26	    if os.path.exists(fname):
    27	        print("File exists, now simulating another thread deleting it...")
    28	        # Delete the file to simulate another thread removing it
    29	        os.remove(fname)
    30	        print("File deleted by another thread")
    31	        
    32	        # Now try to use has_key (this should handle the FileNotFoundError)
    33	        result = cache.has_key(key)
    34	        print(f"has_key result after file deletion: {result}")
    35	        return result
    36	    return False
    37	
    38	# Demonstrate the race condition directly
    39	print("\nDemonstrating race condition with fixed has_key:")
    40	demonstrate_race_condition()
    41	
    42	# Now let's create a more realistic scenario with the add method
    43	print("\nDemonstrating race condition with add method:")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 13

### RESPONSE
```
Let's run the updated script to confirm our fix:
```

### ACTION
```
cd /testbed && python reproduce_race_condition.py
```

### OBSERVATION
```
Cache directory: /tmp/tmp40dkcl93
Cache file: /tmp/tmp40dkcl93/5ba8621eb957fceb403c379263dd6b1b.djcache

Demonstrating race condition with fixed has_key:
File exists, now simulating another thread deleting it...
File deleted by another thread
has_key result after file deletion: False

Demonstrating race condition with add method:
Set new key: new_test_key
Cache should be expired now
Thread 1: get result: None
Thread 0: add result: True
Thread 5: Deleted cache file
Thread 7: get result: None
Thread 4: get result: value from thread 0
Thread 10: get result: None
Thread 3: add result: False
Thread 12: add result: False
Thread 6: add result: True
Thread 16: get result: None
Thread 14: Deleted cache file
Thread 9: add result: True
Thread 13: get result: value from thread 9
Thread 15: add result: True
Thread 18: add result: False
Thread 19: get result: value from thread 15
Thread 20: Deleted cache file
Thread 22: get result: None
Thread 25: get result: None
Thread 21: add result: True
Thread 27: add result: False
Thread 28: get result: value from thread 21
Thread 29: Deleted cache file
Thread 24: add result: True
Test completed.
```

---

## STEP 14

### RESPONSE
```
Great! Our fix is working correctly. The `has_key` method now properly handles the case where the file is deleted between checking for its existence and opening it.

## Step 5: Think about edge cases

Let's consider some edge cases:

1. **Multiple threads trying to access the same expired cache key**: Our fix handles this case by catching the `FileNotFoundError` exception, which can occur if one thread deletes the file while another thread is trying to read it.

2. **File permissions issues**: If there are permission issues with the cache file, a different exception might be raised. However, this is outside the scope of the current fix, which is specifically addressing the race condition.

3. **Disk full or other I/O errors**: These would also raise different exceptions, but again, they're outside the scope of this specific fix.

4. **Cache directory doesn't exist**: The `_createdir` method is called in the `set` method to ensure the cache directory exists, but not in the `has_key` method. However, if the directory doesn't exist, the file won't exist either, and our fix will correctly return `False`.

5. **Corrupted cache files**: If a cache file is corrupted, it might raise other exceptions when trying to read it. The current implementation doesn't handle this specifically in the `has_key` method, but it's not directly related to the race condition we're fixing.

Our fix is minimal and focused on addressing the specific race condition mentioned in the PR description. It doesn't introduce any new issues and handles the edge case of the file being deleted between checking for its existence and opening it.

## Summary

We've successfully fixed the race condition in the `has_key` method of `FileBasedCache`. The issue was that the method first checked if the file exists using `os.path.exists(fname)` and then tried to open it, but the file could be deleted between these two operations, leading to a `FileNotFoundError`.

Our fix removes the `os.path.exists(fname)` check and instead uses a try-except block to catch the `FileNotFoundError` exception that might occur when trying to open the file. This approach is more robust because it handles the case where the file might be deleted between checking for its existence and opening it.

We've tested our fix with a script that simulates the race condition, and it works correctly. The fix is minimal and focused on addressing the specific issue mentioned in the PR description.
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
diff --git a/django/core/cache/backends/filebased.py b/django/core/cache/backends/filebased.py
index 631da49444..215fefbcc0 100644
--- a/django/core/cache/backends/filebased.py
+++ b/django/core/cache/backends/filebased.py
@@ -90,10 +90,11 @@ class FileBasedCache(BaseCache):
 
     def has_key(self, key, version=None):
         fname = self._key_to_file(key, version)
-        if os.path.exists(fname):
+        try:
             with open(fname, "rb") as f:
                 return not self._is_expired(f)
-        return False
+        except FileNotFoundError:
+            return False
 
     def _cull(self):
         """
diff --git a/reproduce_race_condition.py b/reproduce_race_condition.py
new file mode 100644
index 0000000000..f887157d9f
--- /dev/null
+++ b/reproduce_race_condition.py
@@ -0,0 +1,95 @@
+import os
+import threading
+import time
+import tempfile
+import shutil
+from django.core.cache.backends.filebased import FileBasedCache
+
+# Create a temporary directory for the cache
+cache_dir = tempfile.mkdtemp()
+print(f"Cache directory: {cache_dir}")
+
+# Initialize the cache
+cache = FileBasedCache(cache_dir, {'TIMEOUT': 1})
+
+# Set a cache key that will expire quickly
+key = 'test_key'
+cache.set(key, 'test_value', timeout=1)
+
+# Get the filename for the key
+fname = cache._key_to_file(key)
+print(f"Cache file: {fname}")
+
+# Create a direct demonstration of the race condition
+def demonstrate_race_condition():
+    # First check if the file exists
+    if os.path.exists(fname):
+        print("File exists, now simulating another thread deleting it...")
+        # Delete the file to simulate another thread removing it
+        os.remove(fname)
+        print("File deleted by another thread")
+        
+        # Now try to use has_key (this should handle the FileNotFoundError)
+        result = cache.has_key(key)
+        print(f"has_key result after file deletion: {result}")
+        return result
+    return False
+
+# Demonstrate the race condition directly
+print("\nDemonstrating race condition with fixed has_key:")
+demonstrate_race_condition()
+
+# Now let's create a more realistic scenario with the add method
+print("\nDemonstrating race condition with add method:")
+
+# Create a new key
+new_key = 'new_test_key'
+new_fname = cache._key_to_file(new_key)
+
+# Set the key with a value that will expire quickly
+cache.set(new_key, 'test_value', timeout=1)
+print(f"Set new key: {new_key}")
+
+# Wait for it to expire
+time.sleep(2)
+print("Cache should be expired now")
+
+# Define a function that will be called by multiple threads
+def try_add_or_get(thread_id):
+    try:
+        if thread_id % 3 == 0:
+            # Some threads will try to add a new value
+            result = cache.add(new_key, f"value from thread {thread_id}")
+            print(f"Thread {thread_id}: add result: {result}")
+        elif thread_id % 3 == 1:
+            # Some threads will try to get the value
+            result = cache.get(new_key)
+            print(f"Thread {thread_id}: get result: {result}")
+        else:
+            # Some threads will try to delete the file directly
+            if os.path.exists(new_fname):
+                try:
+                    os.remove(new_fname)
+                    print(f"Thread {thread_id}: Deleted cache file")
+                except Exception as e:
+                    print(f"Thread {thread_id}: Failed to delete: {e}")
+    except Exception as e:
+        print(f"Thread {thread_id}: Error: {e}")
+
+# Create and start multiple threads
+threads = []
+for i in range(30):
+    t = threading.Thread(target=try_add_or_get, args=(i,))
+    threads.append(t)
+
+# Start all threads at approximately the same time
+for t in threads:
+    t.start()
+
+# Wait for all threads to complete
+for t in threads:
+    t.join()
+
+# Clean up
+shutil.rmtree(cache_dir)
+print("Test completed.")
\ No newline at end of file

</diff>
```

---

## STEP 15

### RESPONSE
```
Let me remove the reproduction script and submit again:
```

### ACTION
```
rm /testbed/reproduce_race_condition.py
```

---

## STEP 16

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/django/core/cache/backends/filebased.py b/django/core/cache/backends/filebased.py
index 631da49444..215fefbcc0 100644
--- a/django/core/cache/backends/filebased.py
+++ b/django/core/cache/backends/filebased.py
@@ -90,10 +90,11 @@ class FileBasedCache(BaseCache):
 
     def has_key(self, key, version=None):
         fname = self._key_to_file(key, version)
-        if os.path.exists(fname):
+        try:
             with open(fname, "rb") as f:
                 return not self._is_expired(f)
-        return False
+        except FileNotFoundError:
+            return False
 
     def _cull(self):
         """

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/django/core/cache/backends/filebased.py b/django/core/cache/backends/filebased.py
--- a/django/core/cache/backends/filebased.py
+++ b/django/core/cache/backends/filebased.py
@@ -90,10 +90,11 @@ def _delete(self, fname):
 
     def has_key(self, key, version=None):
         fname = self._key_to_file(key, version)
-        if os.path.exists(fname):
+        try:
             with open(fname, "rb") as f:
                 return not self._is_expired(f)
-        return False
+        except FileNotFoundError:
+            return False
 
     def _cull(self):
         """

```

