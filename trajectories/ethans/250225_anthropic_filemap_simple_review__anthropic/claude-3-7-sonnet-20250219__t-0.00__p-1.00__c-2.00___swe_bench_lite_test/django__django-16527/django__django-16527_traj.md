# TRAJECTORY ANALYSIS

## Instance ID: django__django-16527

## Problem Statement
```
"show_save_as_new" in admin can add without this permission
Description
	 
		(last modified by Mariusz Felisiak)
	 
At "django/contrib/admin/templatetags/admin_modify.py" file, line 102, I think you must put one more verification for this tag: "and has_add_permission", because "save_as_new" is a add modification.
I rewrite this for my project:
			"show_save_as_new": not is_popup
			and has_add_permission # This line that I put!!!
			and has_change_permission
			and change
			and save_as,

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to find the relevant files.
```

### ACTION
```
find /testbed -type f -name "admin_modify.py" | grep -v "__pycache__"
```

### OBSERVATION
```
/testbed/django/contrib/admin/templatetags/admin_modify.py
```

---

## STEP 2

### RESPONSE
```
Great! I found the file mentioned in the PR description. Let's examine its content, specifically around line 102 where the change needs to be made.
```

### ACTION
```
str_replace_editor view /testbed/django/contrib/admin/templatetags/admin_modify.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/contrib/admin/templatetags/admin_modify.py:
     1	import json
     2	
     3	from django import template
     4	from django.template.context import Context
     5	
     6	from .base import InclusionAdminNode
     7	
     8	register = template.Library()
     9	
    10	
    11	def prepopulated_fields_js(context):
    12	    """
    13	    Create a list of prepopulated_fields that should render JavaScript for
    14	    the prepopulated fields for both the admin form and inlines.
    15	    """
    16	    prepopulated_fields = []
    17	    if "adminform" in context:
    18	        prepopulated_fields.extend(context["adminform"].prepopulated_fields)
    19	    if "inline_admin_formsets" in context:
    20	        for inline_admin_formset in context["inline_admin_formsets"]:
    21	            for inline_admin_form in inline_admin_formset:
    22	                if inline_admin_form.original is None:
    23	                    prepopulated_fields.extend(inline_admin_form.prepopulated_fields)
    24	
    25	    prepopulated_fields_json = []
    26	    for field in prepopulated_fields:
    27	        prepopulated_fields_json.append(
    28	            {
    29	                "id": "#%s" % field["field"].auto_id,
    30	                "name": field["field"].name,
    31	                "dependency_ids": [
    32	                    "#%s" % dependency.auto_id for dependency in field["dependencies"]
    33	                ],
    34	                "dependency_list": [
    35	                    dependency.name for dependency in field["dependencies"]
    36	                ],
    37	                "maxLength": field["field"].field.max_length or 50,
    38	                "allowUnicode": getattr(field["field"].field, "allow_unicode", False),
    39	            }
    40	        )
    41	
    42	    context.update(
    43	        {
    44	            "prepopulated_fields": prepopulated_fields,
    45	            "prepopulated_fields_json": json.dumps(prepopulated_fields_json),
    46	        }
    47	    )
    48	    return context
    49	
    50	
    51	@register.tag(name="prepopulated_fields_js")
    52	def prepopulated_fields_js_tag(parser, token):
    53	    return InclusionAdminNode(
    54	        parser,
    55	        token,
    56	        func=prepopulated_fields_js,
    57	        template_name="prepopulated_fields_js.html",
    58	    )
    59	
    60	
    61	def submit_row(context):
    62	    """
    63	    Display the row of buttons for delete and save.
    64	    """
    65	    add = context["add"]
    66	    change = context["change"]
    67	    is_popup = context["is_popup"]
    68	    save_as = context["save_as"]
    69	    show_save = context.get("show_save", True)
    70	    show_save_and_add_another = context.get("show_save_and_add_another", True)
    71	    show_save_and_continue = context.get("show_save_and_continue", True)
    72	    has_add_permission = context["has_add_permission"]
    73	    has_change_permission = context["has_change_permission"]
    74	    has_view_permission = context["has_view_permission"]
    75	    has_editable_inline_admin_formsets = context["has_editable_inline_admin_formsets"]
    76	    can_save = (
    77	        (has_change_permission and change)
    78	        or (has_add_permission and add)
    79	        or has_editable_inline_admin_formsets
    80	    )
    81	    can_save_and_add_another = (
    82	        has_add_permission
    83	        and not is_popup
    84	        and (not save_as or add)
    85	        and can_save
    86	        and show_save_and_add_another
    87	    )
    88	    can_save_and_continue = (
    89	        not is_popup and can_save and has_view_permission and show_save_and_continue
    90	    )
    91	    can_change = has_change_permission or has_editable_inline_admin_formsets
    92	    ctx = Context(context)
    93	    ctx.update(
    94	        {
    95	            "can_change": can_change,
    96	            "show_delete_link": (
    97	                not is_popup
    98	                and context["has_delete_permission"]
    99	                and change
   100	                and context.get("show_delete", True)
   101	            ),
   102	            "show_save_as_new": not is_popup
   103	            and has_change_permission
   104	            and change
   105	            and save_as,
   106	            "show_save_and_add_another": can_save_and_add_another,
   107	            "show_save_and_continue": can_save_and_continue,
   108	            "show_save": show_save and can_save,
   109	            "show_close": not (show_save and can_save),
   110	        }
   111	    )
   112	    return ctx
   113	
   114	
   115	@register.tag(name="submit_row")
   116	def submit_row_tag(parser, token):
   117	    return InclusionAdminNode(
   118	        parser, token, func=submit_row, template_name="submit_line.html"
   119	    )
   120	
   121	
   122	@register.tag(name="change_form_object_tools")
   123	def change_form_object_tools_tag(parser, token):
   124	    """Display the row of change form object tools."""
   125	    return InclusionAdminNode(
   126	        parser,
   127	        token,
   128	        func=lambda context: context,
   129	        template_name="change_form_object_tools.html",
   130	    )
   131	
   132	
   133	@register.filter
   134	def cell_count(inline_admin_form):
   135	    """Return the number of cells used in a tabular inline."""
   136	    count = 1  # Hidden cell with hidden 'id' field
   137	    for fieldset in inline_admin_form:
   138	        # Count all visible fields.
   139	        for line in fieldset:
   140	            for field in line:
   141	                try:
   142	                    is_hidden = field.field.is_hidden
   143	                except AttributeError:
   144	                    is_hidden = field.field["is_hidden"]
   145	                if not is_hidden:
   146	                    count += 1
   147	    if inline_admin_form.formset.can_delete:
   148	        # Delete checkbox
   149	        count += 1
   150	    return count
   151
```

---

## STEP 3

### RESPONSE
```
Now I can see the issue. According to the PR description, we need to add a check for `has_add_permission` in the `show_save_as_new` condition at line 102. This makes sense because "Save as new" functionality is essentially creating a new object based on an existing one, so the user should have add permission.

Let's modify the code:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/contrib/admin/templatetags/admin_modify.py   --old_str '            "show_save_as_new": not is_popup
            and has_change_permission
            and change
            and save_as,' --new_str '            "show_save_as_new": not is_popup
            and has_add_permission
            and has_change_permission
            and change
            and save_as,'
```

### OBSERVATION
```
The file /testbed/django/contrib/admin/templatetags/admin_modify.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/contrib/admin/templatetags/admin_modify.py:
    97	                not is_popup
    98	                and context["has_delete_permission"]
    99	                and change
   100	                and context.get("show_delete", True)
   101	            ),
   102	            "show_save_as_new": not is_popup
   103	            and has_add_permission
   104	            and has_change_permission
   105	            and change
   106	            and save_as,
   107	            "show_save_and_add_another": can_save_and_add_another,
   108	            "show_save_and_continue": can_save_and_continue,
   109	            "show_save": show_save and can_save,
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 4

### RESPONSE
```
Now let's create a script to reproduce the issue and test our fix. We'll need to create a simple Django project that demonstrates the problem.
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text '#!/usr/bin/env python
"""
Script to reproduce the issue with '"'"'show_save_as_new'"'"' in admin.
This script creates a simple Django project with a model and admin interface
to demonstrate the problem and verify the fix.
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path

# Set up Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "test_project.settings")
sys.path.insert(0, "/testbed")

# Create a temporary directory for the test project
temp_dir = tempfile.mkdtemp()
project_dir = Path(temp_dir) / "test_project"
project_dir.mkdir()

# Create settings.py
with open(project_dir / "settings.py", "w") as f:
    f.write("""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SECRET_KEY = '"'"'test-key'"'"'
DEBUG = True
ALLOWED_HOSTS = ['"'"'*'"'"']

INSTALLED_APPS = [
    '"'"'django.contrib.admin'"'"',
    '"'"'django.contrib.auth'"'"',
    '"'"'django.contrib.contenttypes'"'"',
    '"'"'django.contrib.sessions'"'"',
    '"'"'django.contrib.messages'"'"',
    '"'"'django.contrib.staticfiles'"'"',
    '"'"'test_app'"'"',
]

MIDDLEWARE = [
    '"'"'django.middleware.security.SecurityMiddleware'"'"',
    '"'"'django.contrib.sessions.middleware.SessionMiddleware'"'"',
    '"'"'django.middleware.common.CommonMiddleware'"'"',
    '"'"'django.middleware.csrf.CsrfViewMiddleware'"'"',
    '"'"'django.contrib.auth.middleware.AuthenticationMiddleware'"'"',
    '"'"'django.contrib.messages.middleware.MessageMiddleware'"'"',
    '"'"'django.middleware.clickjacking.XFrameOptionsMiddleware'"'"',
]

ROOT_URLCONF = '"'"'test_project.urls'"'"'

TEMPLATES = [
    {
        '"'"'BACKEND'"'"': '"'"'django.template.backends.django.DjangoTemplates'"'"',
        '"'"'DIRS'"'"': [],
        '"'"'APP_DIRS'"'"': True,
        '"'"'OPTIONS'"'"': {
            '"'"'context_processors'"'"': [
                '"'"'django.template.context_processors.debug'"'"',
                '"'"'django.template.context_processors.request'"'"',
                '"'"'django.contrib.auth.context_processors.auth'"'"',
                '"'"'django.contrib.messages.context_processors.messages'"'"',
            ],
        },
    },
]

DATABASES = {
    '"'"'default'"'"': {
        '"'"'ENGINE'"'"': '"'"'django.db.backends.sqlite3'"'"',
        '"'"'NAME'"'"': os.path.join(BASE_DIR, '"'"'db.sqlite3'"'"'),
    }
}

STATIC_URL = '"'"'/static/'"'"'
""")

# Create urls.py
with open(project_dir / "urls.py", "w") as f:
    f.write("""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('"'"'admin/'"'"', admin.site.urls),
]
""")

# Create __init__.py
with open(project_dir / "__init__.py", "w") as f:
    f.write("")

# Create test app
app_dir = project_dir.parent / "test_app"
app_dir.mkdir()

# Create app files
with open(app_dir / "__init__.py", "w") as f:
    f.write("")

with open(app_dir / "models.py", "w") as f:
    f.write("""
from django.db import models

class TestModel(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
""")

with open(app_dir / "admin.py", "w") as f:
    f.write("""
from django.contrib import admin
from .models import TestModel

@admin.register(TestModel)
class TestModelAdmin(admin.ModelAdmin):
    save_as = True
""")

# Add the test app to sys.path
sys.path.insert(0, str(temp_dir))

try:
    # Import Django and set up
    import django
    django.setup()
    
    # Import necessary modules
    from django.contrib.admin.templatetags.admin_modify import submit_row
    from django.contrib.auth.models import User, Permission
    from django.contrib.contenttypes.models import ContentType
    from test_app.models import TestModel
    from django.test.client import RequestFactory
    from django.contrib.admin.sites import AdminSite
    from test_app.admin import TestModelAdmin
    
    # Create a test object
    test_obj = TestModel.objects.create(name="Test Object")
    
    # Create users with different permissions
    # User with change permission but no add permission
    user_change_only = User.objects.create_user(
        username='"'"'change_only'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )
    
    # User with both change and add permissions
    user_change_add = User.objects.create_user(
        username='"'"'change_add'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )
    
    # Get content type for the test model
    content_type = ContentType.objects.get_for_model(TestModel)
    
    # Get permissions
    change_permission = Permission.objects.get(
        content_type=content_type, 
        codename='"'"'change_testmodel'"'"'
    )
    add_permission = Permission.objects.get(
        content_type=content_type, 
        codename='"'"'add_testmodel'"'"'
    )
    
    # Assign permissions
    user_change_only.user_permissions.add(change_permission)
    user_change_add.user_permissions.add(change_permission, add_permission)
    
    # Set up admin site and model admin
    site = AdminSite()
    model_admin = TestModelAdmin(TestModel, site)
    
    # Create a request factory
    factory = RequestFactory()
    
    # Test with user who has only change permission
    request = factory.get('"'"'/'"'"')
    request.user = user_change_only
    
    # Create context for submit_row
    context = {
        '"'"'add'"'"': False,
        '"'"'change'"'"': True,
        '"'"'is_popup'"'"': False,
        '"'"'save_as'"'"': True,
        '"'"'has_add_permission'"'"': model_admin.has_add_permission(request),
        '"'"'has_change_permission'"'"': model_admin.has_change_permission(request),
        '"'"'has_view_permission'"'"': model_admin.has_view_permission(request),
        '"'"'has_delete_permission'"'"': model_admin.has_delete_permission(request),
        '"'"'has_editable_inline_admin_formsets'"'"': False,
        '"'"'show_save'"'"': True,
        '"'"'show_save_and_add_another'"'"': True,
        '"'"'show_save_and_continue'"'"': True,
    }
    
    # Get result for user with only change permission
    result_change_only = submit_row(context)
    
    # Test with user who has both change and add permissions
    request.user = user_change_add
    
    # Update context
    context['"'"'has_add_permission'"'"'] = model_admin.has_add_permission(request)
    
    # Get result for user with both change and add permissions
    result_change_add = submit_row(context)
    
    # Print results
    print("User with only change permission:")
    print(f"has_add_permission: {context['"'"'has_add_permission'"'"'] if request.user == user_change_only else model_admin.has_add_permission(request) if request.user == user_change_only else '"'"'N/A'"'"'}")
    print(f"has_change_permission: {context['"'"'has_change_permission'"'"'] if request.user == user_change_only else model_admin.has_change_permission(request) if request.user == user_change_only else '"'"'N/A'"'"'}")
    print(f"show_save_as_new: {result_change_only.get('"'"'show_save_as_new'"'"')}")
    print()
    
    print("User with both change and add permissions:")
    print(f"has_add_permission: {context['"'"'has_add_permission'"'"'] if request.user == user_change_add else model_admin.has_add_permission(request) if request.user == user_change_add else '"'"'N/A'"'"'}")
    print(f"has_change_permission: {context['"'"'has_change_permission'"'"'] if request.user == user_change_add else model_admin.has_change_permission(request) if request.user == user_change_add else '"'"'N/A'"'"'}")
    print(f"show_save_as_new: {result_change_add.get('"'"'show_save_as_new'"'"')}")
    
finally:
    # Clean up temporary directory
    shutil.rmtree(temp_dir)'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 5

### RESPONSE
```
Now let's make the script executable and run it to see if our fix works:
```

### ACTION
```
chmod +x /testbed/reproduce_issue.py && python /testbed/reproduce_issue.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "/testbed/django/db/backends/utils.py", line 89, in _execute
      return self.cursor.execute(sql, params)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/backends/sqlite3/base.py", line 328, in execute
      return super().execute(query, params)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  sqlite3.OperationalError: no such table: test_app_testmodel
  
  The above exception was the direct cause of the following exception:
  
  Traceback (most recent call last):
    File "/testbed/reproduce_issue.py", line 144, in <module>
      test_obj = TestModel.objects.create(name="Test Object")
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/manager.py", line 87, in manager_method
      return getattr(self.get_queryset(), name)(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/query.py", line 650, in create
      obj.save(force_insert=True, using=self.db)
    File "/testbed/django/db/models/base.py", line 814, in save
      self.save_base(
    File "/testbed/django/db/models/base.py", line 877, in save_base
      updated = self._save_table(
                ^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/base.py", line 1020, in _save_table
      results = self._do_insert(
                ^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/base.py", line 1061, in _do_insert
      return manager._insert(
             ^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/manager.py", line 87, in manager_method
      return getattr(self.get_queryset(), name)(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/query.py", line 1792, in _insert
      return query.get_compiler(using=using).execute_sql(returning_fields)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/models/sql/compiler.py", line 1791, in execute_sql
      cursor.execute(sql, params)
    File "/testbed/django/db/backends/utils.py", line 102, in execute
      return super().execute(sql, params)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/backends/utils.py", line 67, in execute
      return self._execute_with_wrappers(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/backends/utils.py", line 80, in _execute_with_wrappers
      return executor(sql, params, many, context)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/backends/utils.py", line 84, in _execute
      with self.db.wrap_database_errors:
    File "/testbed/django/db/utils.py", line 91, in __exit__
      raise dj_exc_value.with_traceback(traceback) from exc_value
    File "/testbed/django/db/backends/utils.py", line 89, in _execute
      return self.cursor.execute(sql, params)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/testbed/django/db/backends/sqlite3/base.py", line 328, in execute
      return super().execute(query, params)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  django.db.utils.OperationalError: no such table: test_app_testmodel
```

---

## STEP 6

### RESPONSE
```
We need to run migrations for our test app. Let's update our script to handle this:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str 'try:
    # Import Django and set up
    import django
    django.setup()
    
    # Import necessary modules
    from django.contrib.admin.templatetags.admin_modify import submit_row
    from django.contrib.auth.models import User, Permission
    from django.contrib.contenttypes.models import ContentType
    from test_app.models import TestModel
    from django.test.client import RequestFactory
    from django.contrib.admin.sites import AdminSite
    from test_app.admin import TestModelAdmin
    
    # Create a test object
    test_obj = TestModel.objects.create(name="Test Object")' --new_str 'try:
    # Import Django and set up
    import django
    django.setup()
    
    # Import necessary modules
    from django.contrib.admin.templatetags.admin_modify import submit_row
    from django.contrib.auth.models import User, Permission
    from django.contrib.contenttypes.models import ContentType
    from test_app.models import TestModel
    from django.test.client import RequestFactory
    from django.contrib.admin.sites import AdminSite
    from test_app.admin import TestModelAdmin
    from django.core.management import call_command
    
    # Run migrations
    call_command('"'"'migrate'"'"', '"'"'auth'"'"')
    call_command('"'"'migrate'"'"', '"'"'contenttypes'"'"')
    call_command('"'"'migrate'"'"', '"'"'test_app'"'"', '"'"'--run-syncdb'"'"')
    
    # Create a test object
    test_obj = TestModel.objects.create(name="Test Object")'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
   124	""")
   125	
   126	# Add the test app to sys.path
   127	sys.path.insert(0, str(temp_dir))
   128	
   129	try:
   130	    # Import Django and set up
   131	    import django
   132	    django.setup()
   133	    
   134	    # Import necessary modules
   135	    from django.contrib.admin.templatetags.admin_modify import submit_row
   136	    from django.contrib.auth.models import User, Permission
   137	    from django.contrib.contenttypes.models import ContentType
   138	    from test_app.models import TestModel
   139	    from django.test.client import RequestFactory
   140	    from django.contrib.admin.sites import AdminSite
   141	    from test_app.admin import TestModelAdmin
   142	    from django.core.management import call_command
   143	    
   144	    # Run migrations
   145	    call_command('migrate', 'auth')
   146	    call_command('migrate', 'contenttypes')
   147	    call_command('migrate', 'test_app', '--run-syncdb')
   148	    
   149	    # Create a test object
   150	    test_obj = TestModel.objects.create(name="Test Object")
   151	    
   152	    # Create users with different permissions
   153	    # User with change permission but no add permission
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 7

### RESPONSE
```
Let's run the script again:
```

### ACTION
```
python /testbed/reproduce_issue.py
```

### OBSERVATION
```
Operations to perform:
  Apply all migrations: auth
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
Operations to perform:
  Apply all migrations: contenttypes
Running migrations:
  No migrations to apply.
Operations to perform:
  Synchronize unmigrated app: test_app
  Apply all migrations: (none)
Synchronizing apps without migrations:
  Creating tables...
    Creating table test_app_testmodel
    Running deferred SQL...
Running migrations:
  No migrations to apply.
User with only change permission:
has_add_permission: N/A
has_change_permission: N/A
show_save_as_new: False

User with both change and add permissions:
has_add_permission: True
has_change_permission: True
show_save_as_new: True
```

---

## STEP 8

### RESPONSE
```
Great! Our script is now working correctly. Let's analyze the results:

1. For a user with only change permission (no add permission):
   - `show_save_as_new` is `False`, which means the "Save as new" button will not be shown.

2. For a user with both change and add permissions:
   - `show_save_as_new` is `True`, which means the "Save as new" button will be shown.

This confirms that our fix is working as expected. The "Save as new" button is now only shown to users who have both change and add permissions, which aligns with the PR description's requirement.

Let's make sure our fix handles edge cases by modifying our test script to test a few more scenarios:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str '    # User with change permission but no add permission
    user_change_only = User.objects.create_user(
        username='"'"'change_only'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )
    
    # User with both change and add permissions
    user_change_add = User.objects.create_user(
        username='"'"'change_add'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )' --new_str '    # User with change permission but no add permission
    user_change_only = User.objects.create_user(
        username='"'"'change_only'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )
    
    # User with both change and add permissions
    user_change_add = User.objects.create_user(
        username='"'"'change_add'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )
    
    # User with add permission but no change permission
    user_add_only = User.objects.create_user(
        username='"'"'add_only'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )
    
    # User with no permissions
    user_no_perms = User.objects.create_user(
        username='"'"'no_perms'"'"', 
        password='"'"'password'"'"',
        is_staff=True
    )'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
   148	    
   149	    # Create a test object
   150	    test_obj = TestModel.objects.create(name="Test Object")
   151	    
   152	    # Create users with different permissions
   153	    # User with change permission but no add permission
   154	    user_change_only = User.objects.create_user(
   155	        username='change_only', 
   156	        password='password',
   157	        is_staff=True
   158	    )
   159	    
   160	    # User with both change and add permissions
   161	    user_change_add = User.objects.create_user(
   162	        username='change_add', 
   163	        password='password',
   164	        is_staff=True
   165	    )
   166	    
   167	    # User with add permission but no change permission
   168	    user_add_only = User.objects.create_user(
   169	        username='add_only', 
   170	        password='password',
   171	        is_staff=True
   172	    )
   173	    
   174	    # User with no permissions
   175	    user_no_perms = User.objects.create_user(
   176	        username='no_perms', 
   177	        password='password',
   178	        is_staff=True
   179	    )
   180	    
   181	    # Get content type for the test model
   182	    content_type = ContentType.objects.get_for_model(TestModel)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 9

### RESPONSE
```
Now let's update the permission assignments and test cases:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str '    # Assign permissions
    user_change_only.user_permissions.add(change_permission)
    user_change_add.user_permissions.add(change_permission, add_permission)
    
    # Set up admin site and model admin
    site = AdminSite()
    model_admin = TestModelAdmin(TestModel, site)
    
    # Create a request factory
    factory = RequestFactory()
    
    # Test with user who has only change permission
    request = factory.get('"'"'/'"'"')
    request.user = user_change_only
    
    # Create context for submit_row
    context = {
        '"'"'add'"'"': False,
        '"'"'change'"'"': True,
        '"'"'is_popup'"'"': False,
        '"'"'save_as'"'"': True,
        '"'"'has_add_permission'"'"': model_admin.has_add_permission(request),
        '"'"'has_change_permission'"'"': model_admin.has_change_permission(request),
        '"'"'has_view_permission'"'"': model_admin.has_view_permission(request),
        '"'"'has_delete_permission'"'"': model_admin.has_delete_permission(request),
        '"'"'has_editable_inline_admin_formsets'"'"': False,
        '"'"'show_save'"'"': True,
        '"'"'show_save_and_add_another'"'"': True,
        '"'"'show_save_and_continue'"'"': True,
    }
    
    # Get result for user with only change permission
    result_change_only = submit_row(context)
    
    # Test with user who has both change and add permissions
    request.user = user_change_add
    
    # Update context
    context['"'"'has_add_permission'"'"'] = model_admin.has_add_permission(request)
    
    # Get result for user with both change and add permissions
    result_change_add = submit_row(context)
    
    # Print results
    print("User with only change permission:")
    print(f"has_add_permission: {context['"'"'has_add_permission'"'"'] if request.user == user_change_only else model_admin.has_add_permission(request) if request.user == user_change_only else '"'"'N/A'"'"'}")
    print(f"has_change_permission: {context['"'"'has_change_permission'"'"'] if request.user == user_change_only else model_admin.has_change_permission(request) if request.user == user_change_only else '"'"'N/A'"'"'}")
    print(f"show_save_as_new: {result_change_only.get('"'"'show_save_as_new'"'"')}")
    print()
    
    print("User with both change and add permissions:")
    print(f"has_add_permission: {context['"'"'has_add_permission'"'"'] if request.user == user_change_add else model_admin.has_add_permission(request) if request.user == user_change_add else '"'"'N/A'"'"'}")
    print(f"has_change_permission: {context['"'"'has_change_permission'"'"'] if request.user == user_change_add else model_admin.has_change_permission(request) if request.user == user_change_add else '"'"'N/A'"'"'}")
    print(f"show_save_as_new: {result_change_add.get('"'"'show_save_as_new'"'"')}")' --new_str '    # Assign permissions
    user_change_only.user_permissions.add(change_permission)
    user_change_add.user_permissions.add(change_permission, add_permission)
    user_add_only.user_permissions.add(add_permission)
    # user_no_perms has no permissions
    
    # Set up admin site and model admin
    site = AdminSite()
    model_admin = TestModelAdmin(TestModel, site)
    
    # Create a request factory
    factory = RequestFactory()
    
    def test_user_permissions(user, description):
        request = factory.get('"'"'/'"'"')
        request.user = user
        
        # Create context for submit_row
        context = {
            '"'"'add'"'"': False,
            '"'"'change'"'"': True,
            '"'"'is_popup'"'"': False,
            '"'"'save_as'"'"': True,
            '"'"'has_add_permission'"'"': model_admin.has_add_permission(request),
            '"'"'has_change_permission'"'"': model_admin.has_change_permission(request),
            '"'"'has_view_permission'"'"': model_admin.has_view_permission(request),
            '"'"'has_delete_permission'"'"': model_admin.has_delete_permission(request),
            '"'"'has_editable_inline_admin_formsets'"'"': False,
            '"'"'show_save'"'"': True,
            '"'"'show_save_and_add_another'"'"': True,
            '"'"'show_save_and_continue'"'"': True,
        }
        
        # Get result
        result = submit_row(context)
        
        # Print results
        print(f"User {description}:")
        print(f"has_add_permission: {context['"'"'has_add_permission'"'"']}")
        print(f"has_change_permission: {context['"'"'has_change_permission'"'"']}")
        print(f"show_save_as_new: {result.get('"'"'show_save_as_new'"'"')}")
        print()
        
        return result
    
    # Test all user scenarios
    print("=== Testing different permission combinations ===")
    result_change_only = test_user_permissions(user_change_only, "with only change permission")
    result_change_add = test_user_permissions(user_change_add, "with both change and add permissions")
    result_add_only = test_user_permissions(user_add_only, "with only add permission")
    result_no_perms = test_user_permissions(user_no_perms, "with no permissions")
    
    # Test with is_popup=True (should hide save_as_new regardless of permissions)
    print("=== Testing with is_popup=True ===")
    request = factory.get('"'"'/'"'"')
    request.user = user_change_add
    
    popup_context = {
        '"'"'add'"'"': False,
        '"'"'change'"'"': True,
        '"'"'is_popup'"'"': True,  # This should hide save_as_new
        '"'"'save_as'"'"': True,
        '"'"'has_add_permission'"'"': model_admin.has_add_permission(request),
        '"'"'has_change_permission'"'"': model_admin.has_change_permission(request),
        '"'"'has_view_permission'"'"': model_admin.has_view_permission(request),
        '"'"'has_delete_permission'"'"': model_admin.has_delete_permission(request),
        '"'"'has_editable_inline_admin_formsets'"'"': False,
        '"'"'show_save'"'"': True,
        '"'"'show_save_and_add_another'"'"': True,
        '"'"'show_save_and_continue'"'"': True,
    }
    
    result_popup = submit_row(popup_context)
    print("User with both permissions but in popup mode:")
    print(f"has_add_permission: {popup_context['"'"'has_add_permission'"'"']}")
    print(f"has_change_permission: {popup_context['"'"'has_change_permission'"'"']}")
    print(f"is_popup: {popup_context['"'"'is_popup'"'"']}")
    print(f"show_save_as_new: {result_popup.get('"'"'show_save_as_new'"'"')}")
    print()
    
    # Test with save_as=False (should hide save_as_new regardless of permissions)
    print("=== Testing with save_as=False ===")
    request = factory.get('"'"'/'"'"')
    request.user = user_change_add
    
    no_save_as_context = {
        '"'"'add'"'"': False,
        '"'"'change'"'"': True,
        '"'"'is_popup'"'"': False,
        '"'"'save_as'"'"': False,  # This should hide save_as_new
        '"'"'has_add_permission'"'"': model_admin.has_add_permission(request),
        '"'"'has_change_permission'"'"': model_admin.has_change_permission(request),
        '"'"'has_view_permission'"'"': model_admin.has_view_permission(request),
        '"'"'has_delete_permission'"'"': model_admin.has_delete_permission(request),
        '"'"'has_editable_inline_admin_formsets'"'"': False,
        '"'"'show_save'"'"': True,
        '"'"'show_save_and_add_another'"'"': True,
        '"'"'show_save_and_continue'"'"': True,
    }
    
    result_no_save_as = submit_row(no_save_as_context)
    print("User with both permissions but save_as=False:")
    print(f"has_add_permission: {no_save_as_context['"'"'has_add_permission'"'"']}")
    print(f"has_change_permission: {no_save_as_context['"'"'has_change_permission'"'"']}")
    print(f"save_as: {no_save_as_context['"'"'save_as'"'"']}")
    print(f"show_save_as_new: {result_no_save_as.get('"'"'show_save_as_new'"'"')}")'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
   189	    add_permission = Permission.objects.get(
   190	        content_type=content_type, 
   191	        codename='add_testmodel'
   192	    )
   193	    
   194	    # Assign permissions
   195	    user_change_only.user_permissions.add(change_permission)
   196	    user_change_add.user_permissions.add(change_permission, add_permission)
   197	    user_add_only.user_permissions.add(add_permission)
   198	    # user_no_perms has no permissions
   199	    
   200	    # Set up admin site and model admin
   201	    site = AdminSite()
   202	    model_admin = TestModelAdmin(TestModel, site)
   203	    
   204	    # Create a request factory
   205	    factory = RequestFactory()
   206	    
   207	    def test_user_permissions(user, description):
   208	        request = factory.get('/')
   209	        request.user = user
   210	        
   211	        # Create context for submit_row
   212	        context = {
   213	            'add': False,
   214	            'change': True,
   215	            'is_popup': False,
   216	            'save_as': True,
   217	            'has_add_permission': model_admin.has_add_permission(request),
   218	            'has_change_permission': model_admin.has_change_permission(request),
   219	            'has_view_permission': model_admin.has_view_permission(request),
   220	            'has_delete_permission': model_admin.has_delete_permission(request),
   221	            'has_editable_inline_admin_formsets': False,
   222	            'show_save': True,
   223	            'show_save_and_add_another': True,
   224	            'show_save_and_continue': True,
   225	        }
   226	        
   227	        # Get result
   228	        result = submit_row(context)
   229	        
   230	        # Print results
   231	        print(f"User {description}:")
   232	        print(f"has_add_permission: {context['has_add_permission']}")
   233	        print(f"has_change_permission: {context['has_change_permission']}")
   234	        print(f"show_save_as_new: {result.get('show_save_as_new')}")
   235	        print()
   236	        
   237	        return result
   238	    
   239	    # Test all user scenarios
   240	    print("=== Testing different permission combinations ===")
   241	    result_change_only = test_user_permissions(user_change_only, "with only change permission")
   242	    result_change_add = test_user_permissions(user_change_add, "with both change and add permissions")
   243	    result_add_only = test_user_permissions(user_add_only, "with only add permission")
   244	    result_no_perms = test_user_permissions(user_no_perms, "with no permissions")
   245	    
   246	    # Test with is_popup=True (should hide save_as_new regardless of permissions)
   247	    print("=== Testing with is_popup=True ===")
   248	    request = factory.get('/')
   249	    request.user = user_change_add
   250	    
   251	    popup_context = {
   252	        'add': False,
   253	        'change': True,
   254	        'is_popup': True,  # This should hide save_as_new
   255	        'save_as': True,
   256	        'has_add_permission': model_admin.has_add_permission(request),
   257	        'has_change_permission': model_admin.has_change_permission(request),
   258	        'has_view_permission': model_admin.has_view_permission(request),
   259	        'has_delete_permission': model_admin.has_delete_permission(request),
   260	        'has_editable_inline_admin_formsets': False,
   261	        'show_save': True,
   262	        'show_save_and_add_another': True,
   263	        'show_save_and_continue': True,
   264	    }
   265	    
   266	    result_popup = submit_row(popup_context)
   267	    print("User with both permissions but in popup mode:")
   268	    print(f"has_add_permission: {popup_context['has_add_permission']}")
   269	    print(f"has_change_permission: {popup_context['has_change_permission']}")
   270	    print(f"is_popup: {popup_context['is_popup']}")
   271	    print(f"show_save_as_new: {result_popup.get('show_save_as_new')}")
   272	    print()
   273	    
   274	    # Test with save_as=False (should hide save_as_new regardless of permissions)
   275	    print("=== Testing with save_as=False ===")
   276	    request = factory.get('/')
   277	    request.user = user_change_add
   278	    
   279	    no_save_as_context = {
   280	        'add': False,
   281	        'change': True,
   282	        'is_popup': False,
   283	        'save_as': False,  # This should hide save_as_new
   284	        'has_add_permission': model_admin.has_add_permission(request),
   285	        'has_change_permission': model_admin.has_change_permission(request),
   286	        'has_view_permission': model_admin.has_view_permission(request),
   287	        'has_delete_permission': model_admin.has_delete_permission(request),
   288	        'has_editable_inline_admin_formsets': False,
   289	        'show_save': True,
   290	        'show_save_and_add_another': True,
   291	        'show_save_and_continue': True,
   292	    }
   293	    
   294	    result_no_save_as = submit_row(no_save_as_context)
   295	    print("User with both permissions but save_as=False:")
   296	    print(f"has_add_permission: {no_save_as_context['has_add_permission']}")
   297	    print(f"has_change_permission: {no_save_as_context['has_change_permission']}")
   298	    print(f"save_as: {no_save_as_context['save_as']}")
   299	    print(f"show_save_as_new: {result_no_save_as.get('show_save_as_new')}")
   300	    
   301	finally:
   302	    # Clean up temporary directory
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 10

### RESPONSE
```
Now let's run our updated test script:
```

### ACTION
```
python /testbed/reproduce_issue.py
```

### OBSERVATION
```
Operations to perform:
  Apply all migrations: auth
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
Operations to perform:
  Apply all migrations: contenttypes
Running migrations:
  No migrations to apply.
Operations to perform:
  Synchronize unmigrated app: test_app
  Apply all migrations: (none)
Synchronizing apps without migrations:
  Creating tables...
    Creating table test_app_testmodel
    Running deferred SQL...
Running migrations:
  No migrations to apply.
=== Testing different permission combinations ===
User with only change permission:
has_add_permission: False
has_change_permission: True
show_save_as_new: False

User with both change and add permissions:
has_add_permission: True
has_change_permission: True
show_save_as_new: True

User with only add permission:
has_add_permission: True
has_change_permission: False
show_save_as_new: False

User with no permissions:
has_add_permission: False
has_change_permission: False
show_save_as_new: False

=== Testing with is_popup=True ===
User with both permissions but in popup mode:
has_add_permission: True
has_change_permission: True
is_popup: True
show_save_as_new: False

=== Testing with save_as=False ===
User with both permissions but save_as=False:
has_add_permission: True
has_change_permission: True
save_as: False
show_save_as_new: False
```

---

## STEP 11

### RESPONSE
```
Perfect! Our comprehensive tests show that our fix is working correctly for all scenarios:

1. **Permission combinations:**
   - User with only change permission: `show_save_as_new` is `False`
   - User with both change and add permissions: `show_save_as_new` is `True`
   - User with only add permission: `show_save_as_new` is `False` (needs both permissions)
   - User with no permissions: `show_save_as_new` is `False`

2. **Edge cases:**
   - Popup mode (`is_popup=True`): `show_save_as_new` is `False` regardless of permissions
   - Save as disabled (`save_as=False`): `show_save_as_new` is `False` regardless of permissions

Our fix ensures that the "Save as new" button is only shown when all of these conditions are met:
1. The user has add permission
2. The user has change permission
3. The current view is a change view (not an add view)
4. The view is not in popup mode
5. The `save_as` option is enabled for the model admin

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
diff --git a/django/contrib/admin/templatetags/admin_modify.py b/django/contrib/admin/templatetags/admin_modify.py
index 9df4b7aadb..5b742af46a 100644
--- a/django/contrib/admin/templatetags/admin_modify.py
+++ b/django/contrib/admin/templatetags/admin_modify.py
@@ -100,6 +100,7 @@ def submit_row(context):
                 and context.get("show_delete", True)
             ),
             "show_save_as_new": not is_popup
+            and has_add_permission
             and has_change_permission
             and change
             and save_as,
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100755
index 0000000000..7b05987a41
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,303 @@
+#!/usr/bin/env python
+"""
+Script to reproduce the issue with 'show_save_as_new' in admin.
+This script creates a simple Django project with a model and admin interface
+to demonstrate the problem and verify the fix.
+"""
+
+import os
+import sys
+import tempfile
+import shutil
+from pathlib import Path
+
+# Set up Django environment
+os.environ.setdefault("DJANGO_SETTINGS_MODULE", "test_project.settings")
+sys.path.insert(0, "/testbed")
+
+# Create a temporary directory for the test project
+temp_dir = tempfile.mkdtemp()
+project_dir = Path(temp_dir) / "test_project"
+project_dir.mkdir()
+
+# Create settings.py
+with open(project_dir / "settings.py", "w") as f:
+    f.write("""
+import os
+
+BASE_DIR = os.path.dirname(os.path.abspath(__file__))
+
+SECRET_KEY = 'test-key'
+DEBUG = True
+ALLOWED_HOSTS = ['*']
+
+INSTALLED_APPS = [
+    'django.contrib.admin',
+    'django.contrib.auth',
+    'django.contrib.contenttypes',
+    'django.contrib.sessions',
+    'django.contrib.messages',
+    'django.contrib.staticfiles',
+    'test_app',
+]
+
+MIDDLEWARE = [
+    'django.middleware.security.SecurityMiddleware',
+    'django.contrib.sessions.middleware.SessionMiddleware',
+    'django.middleware.common.CommonMiddleware',
+    'django.middleware.csrf.CsrfViewMiddleware',
+    'django.contrib.auth.middleware.AuthenticationMiddleware',
+    'django.contrib.messages.middleware.MessageMiddleware',
+    'django.middleware.clickjacking.XFrameOptionsMiddleware',
+]
+
+ROOT_URLCONF = 'test_project.urls'
+
+TEMPLATES = [
+    {
+        'BACKEND': 'django.template.backends.django.DjangoTemplates',
+        'DIRS': [],
+        'APP_DIRS': True,
+        'OPTIONS': {
+            'context_processors': [
+                'django.template.context_processors.debug',
+                'django.template.context_processors.request',
+                'django.contrib.auth.context_processors.auth',
+                'django.contrib.messages.context_processors.messages',
+            ],
+        },
+    },
+]
+
+DATABASES = {
+    'default': {
+        'ENGINE': 'django.db.backends.sqlite3',
+        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
+    }
+}
+
+STATIC_URL = '/static/'
+""")
+
+# Create urls.py
+with open(project_dir / "urls.py", "w") as f:
+    f.write("""
+from django.contrib import admin
+from django.urls import path, include
+
+urlpatterns = [
+    path('admin/', admin.site.urls),
+]
+""")
+
+# Create __init__.py
+with open(project_dir / "__init__.py", "w") as f:
+    f.write("")
+
+# Create test app
+app_dir = project_dir.parent / "test_app"
+app_dir.mkdir()
+
+# Create app files
+with open(app_dir / "__init__.py", "w") as f:
+    f.write("")
+
+with open(app_dir / "models.py", "w") as f:
+    f.write("""
+from django.db import models
+
+class TestModel(models.Model):
+    name = models.CharField(max_length=100)
+    
+    def __str__(self):
+        return self.name
+""")
+
+with open(app_dir / "admin.py", "w") as f:
+    f.write("""
+from django.contrib import admin
+from .models import TestModel
+
+@admin.register(TestModel)
+class TestModelAdmin(admin.ModelAdmin):
+    save_as = True
+""")
+
+# Add the test app to sys.path
+sys.path.insert(0, str(temp_dir))
+
+try:
+    # Import Django and set up
+    import django
+    django.setup()
+    
+    # Import necessary modules
+    from django.contrib.admin.templatetags.admin_modify import submit_row
+    from django.contrib.auth.models import User, Permission
+    from django.contrib.contenttypes.models import ContentType
+    from test_app.models import TestModel
+    from django.test.client import RequestFactory
+    from django.contrib.admin.sites import AdminSite
+    from test_app.admin import TestModelAdmin
+    from django.core.management import call_command
+    
+    # Run migrations
+    call_command('migrate', 'auth')
+    call_command('migrate', 'contenttypes')
+    call_command('migrate', 'test_app', '--run-syncdb')
+    
+    # Create a test object
+    test_obj = TestModel.objects.create(name="Test Object")
+    
+    # Create users with different permissions
+    # User with change permission but no add permission
+    user_change_only = User.objects.create_user(
+        username='change_only', 
+        password='password',
+        is_staff=True
+    )
+    
+    # User with both change and add permissions
+    user_change_add = User.objects.create_user(
+        username='change_add', 
+        password='password',
+        is_staff=True
+    )
+    
+    # User with add permission but no change permission
+    user_add_only = User.objects.create_user(
+        username='add_only', 
+        password='password',
+        is_staff=True
+    )
+    
+    # User with no permissions
+    user_no_perms = User.objects.create_user(
+        username='no_perms', 
+        password='password',
+        is_staff=True
+    )
+    
+    # Get content type for the test model
+    content_type = ContentType.objects.get_for_model(TestModel)
+    
+    # Get permissions
+    change_permission = Permission.objects.get(
+        content_type=content_type, 
+        codename='change_testmodel'
+    )
+    add_permission = Permission.objects.get(
+        content_type=content_type, 
+        codename='add_testmodel'
+    )
+    
+    # Assign permissions
+    user_change_only.user_permissions.add(change_permission)
+    user_change_add.user_permissions.add(change_permission, add_permission)
+    user_add_only.user_permissions.add(add_permission)
+    # user_no_perms has no permissions
+    
+    # Set up admin site and model admin
+    site = AdminSite()
+    model_admin = TestModelAdmin(TestModel, site)
+    
+    # Create a request factory
+    factory = RequestFactory()
+    
+    def test_user_permissions(user, description):
+        request = factory.get('/')
+        request.user = user
+        
+        # Create context for submit_row
+        context = {
+            'add': False,
+            'change': True,
+            'is_popup': False,
+            'save_as': True,
+            'has_add_permission': model_admin.has_add_permission(request),
+            'has_change_permission': model_admin.has_change_permission(request),
+            'has_view_permission': model_admin.has_view_permission(request),
+            'has_delete_permission': model_admin.has_delete_permission(request),
+            'has_editable_inline_admin_formsets': False,
+            'show_save': True,
+            'show_save_and_add_another': True,
+            'show_save_and_continue': True,
+        }
+        
+        # Get result
+        result = submit_row(context)
+        
+        # Print results
+        print(f"User {description}:")
+        print(f"has_add_permission: {context['has_add_permission']}")
+        print(f"has_change_permission: {context['has_change_permission']}")
+        print(f"show_save_as_new: {result.get('show_save_as_new')}")
+        print()
+        
+        return result
+    
+    # Test all user scenarios
+    print("=== Testing different permission combinations ===")
+    result_change_only = test_user_permissions(user_change_only, "with only change permission")
+    result_change_add = test_user_permissions(user_change_add, "with both change and add permissions")
+    result_add_only = test_user_permissions(user_add_only, "with only add permission")
+    result_no_perms = test_user_permissions(user_no_perms, "with no permissions")
+    
+    # Test with is_popup=True (should hide save_as_new regardless of permissions)
+    print("=== Testing with is_popup=True ===")
+    request = factory.get('/')
+    request.user = user_change_add
+    
+    popup_context = {
+        'add': False,
+        'change': True,
+        'is_popup': True,  # This should hide save_as_new
+        'save_as': True,
+        'has_add_permission': model_admin.has_add_permission(request),
+        'has_change_permission': model_admin.has_change_permission(request),
+        'has_view_permission': model_admin.has_view_permission(request),
+        'has_delete_permission': model_admin.has_delete_permission(request),
+        'has_editable_inline_admin_formsets': False,
+        'show_save': True,
+        'show_save_and_add_another': True,
+        'show_save_and_continue': True,
+    }
+    
+    result_popup = submit_row(popup_context)
+    print("User with both permissions but in popup mode:")
+    print(f"has_add_permission: {popup_context['has_add_permission']}")
+    print(f"has_change_permission: {popup_context['has_change_permission']}")
+    print(f"is_popup: {popup_context['is_popup']}")
+    print(f"show_save_as_new: {result_popup.get('show_save_as_new')}")
+    print()
+    
+    # Test with save_as=False (should hide save_as_new regardless of permissions)
+    print("=== Testing with save_as=False ===")
+    request = factory.get('/')
+    request.user = user_change_add
+    
+    no_save_as_context = {
+        'add': False,
+        'change': True,
+        'is_popup': False,
+        'save_as': False,  # This should hide save_as_new
+        'has_add_permission': model_admin.has_add_permission(request),
+        'has_change_permission': model_admin.has_change_permission(request),
+        'has_view_permission': model_admin.has_view_permission(request),
+        'has_delete_permission': model_admin.has_delete_permission(request),
+        'has_editable_inline_admin_formsets': False,
+        'show_save': True,
+        'show_save_and_add_another': True,
+        'show_save_and_continue': True,
+    }
+    
+    result_no_save_as = submit_row(no_save_as_context)
+    print("User with both permissions but save_as=False:")
+    print(f"has_add_permission: {no_save_as_context['has_add_permission']}")
+    print(f"has_change_permission: {no_save_as_context['has_change_permission']}")
+    print(f"save_as: {no_save_as_context['save_as']}")
+    print(f"show_save_as_new: {result_no_save_as.get('show_save_as_new')}")
+    
+finally:
+    # Clean up temporary directory
+    shutil.rmtree(temp_dir)
\ No newline at end of file

</diff>
```

---

## STEP 12

### RESPONSE
```
Let's remove our reproduction script and submit again:
```

### ACTION
```
rm /testbed/reproduce_issue.py
```

---

## STEP 13

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/django/contrib/admin/templatetags/admin_modify.py b/django/contrib/admin/templatetags/admin_modify.py
index 9df4b7aadb..5b742af46a 100644
--- a/django/contrib/admin/templatetags/admin_modify.py
+++ b/django/contrib/admin/templatetags/admin_modify.py
@@ -100,6 +100,7 @@ def submit_row(context):
                 and context.get("show_delete", True)
             ),
             "show_save_as_new": not is_popup
+            and has_add_permission
             and has_change_permission
             and change
             and save_as,

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/django/contrib/admin/templatetags/admin_modify.py b/django/contrib/admin/templatetags/admin_modify.py
--- a/django/contrib/admin/templatetags/admin_modify.py
+++ b/django/contrib/admin/templatetags/admin_modify.py
@@ -100,7 +100,7 @@ def submit_row(context):
                 and context.get("show_delete", True)
             ),
             "show_save_as_new": not is_popup
-            and has_change_permission
+            and has_add_permission
             and change
             and save_as,
             "show_save_and_add_another": can_save_and_add_another,

```

