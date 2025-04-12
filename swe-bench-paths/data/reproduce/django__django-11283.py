import os
import sys
import django
from django.db import connection, IntegrityError

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "test_settings")

# Create a simple settings module
with open("/testbed/test_settings.py", "w") as f:
    f.write("""
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "test_db.sqlite3",
    }
}

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "test_app",
]

SECRET_KEY = "test-key"
""")

# Create a test app with a proxy model
os.makedirs("/testbed/test_app", exist_ok=True)
with open("/testbed/test_app/__init__.py", "w") as f:
    f.write("")

# Create migrations directory
os.makedirs("/testbed/test_app/migrations", exist_ok=True)
with open("/testbed/test_app/migrations/__init__.py", "w") as f:
    f.write("")

# Create initial models
with open("/testbed/test_app/models.py", "w") as f:
    f.write("""
from django.db import models

class ConcreteModel(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        permissions = (
            ("custom_perm", "Custom permission"),
        )
""")

# Create a fake initial migration
with open("/testbed/test_app/migrations/0001_initial.py", "w") as f:
    f.write("""
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [
        ("contenttypes", "0002_remove_content_type_name"),
    ]
    operations = [
        migrations.CreateModel(
            name="ConcreteModel",
            fields=[
                ("id", models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
            ],
            options={
                "permissions": (("custom_perm", "Custom permission"),),
            },
        ),
    ]
""")

# Setup Django
django.setup()

# Apply migrations
from django.core.management import call_command

try:
    call_command("migrate")
    print("Initial migration successful")
except Exception as e:
    print(f"Initial migration failed: {e}")
    sys.exit(1)

# Now let"s create a situation where we have a model that was previously concrete
# but is now recreated as a proxy model
with open("/testbed/test_app/models.py", "w") as f:
    f.write("""
from django.db import models

class RenamedModel(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        permissions = (
            ("custom_perm", "Custom permission"),
        )

# This model has the same name as the original concrete model
# but is now a proxy of the renamed model
class ConcreteModel(RenamedModel):
    class Meta:
        proxy = True
        permissions = (
            ("add_concretemodel", "Can add concrete model"),  # Same as default permission
            ("proxy_perm", "Proxy permission"),
        )
""")

# Create a migration that renames the model and creates a proxy with the old name
with open("/testbed/test_app/migrations/0002_rename_and_proxy.py", "w") as f:
    f.write("""
from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ("test_app", "0001_initial"),
    ]
    operations = [
        # Rename the concrete model
        migrations.RenameModel(
            old_name="ConcreteModel",
            new_name="RenamedModel",
        ),
        # Create a proxy model with the original name
        migrations.CreateModel(
            name="ConcreteModel",
            fields=[],
            options={
                "proxy": True,
                "permissions": (
                    ("add_concretemodel", "Can add concrete model"),
                    ("proxy_perm", "Proxy permission"),
                ),
            },
            bases=("test_app.renamedmodel",),
        ),
    ]
""")
    
# Try to apply migrations
try:
    call_command('migrate')
    print("Migration after model change successful")
except IntegrityError as e:
    print(f"Migration failed with IntegrityError: {e}")
    print("This reproduces the issue described in the PR")
except Exception as e:
    print(f"Migration failed with unexpected error: {e}")