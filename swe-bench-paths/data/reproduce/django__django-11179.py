from django.db import models
from django.conf import settings
import os
import sys

# Configure Django settings
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
settings.configure(
    DEBUG=True,
    DATABASES={
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",  # Use in-memory database
        }
    },
    INSTALLED_APPS=[
        "django.contrib.auth",
        "django.contrib.contenttypes",
    ],
)

import django
django.setup()

# Define models
class SimpleModel(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        app_label = "final_test"
    
    def __str__(self):
        return f"{self.name} (pk={self.pk})"

class ParentModel(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        app_label = "final_test"
    
    def __str__(self):
        return f"{self.name} (pk={self.pk})"

class ChildModel(models.Model):
    parent = models.ForeignKey(ParentModel, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    
    class Meta:
        app_label = "final_test"
    
    def __str__(self):
        return f"{self.name} (pk={self.pk})"

# Create the database tables
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(SimpleModel)
    schema_editor.create_model(ParentModel)
    schema_editor.create_model(ChildModel)

# Test case 1: Delete a model without dependencies
print("=== Test case 1: Delete a model without dependencies ===")
simple = SimpleModel.objects.create(name="Simple Object")
print(f"Created simple: {simple}")
print(f"PK before deletion: {simple.pk}")
simple.delete()
print(f"PK after deletion: {simple.pk}")

# Test case 2: Delete a model with dependencies
print("\n=== Test case 2: Delete a model with dependencies ===")
parent = ParentModel.objects.create(name="Parent Object")
child = ChildModel.objects.create(parent=parent, name="Child Object")
print(f"Created parent: {parent}")
print(f"Created child: {child}")
print(f"Parent PK before deletion: {parent.pk}")
print(f"Child PK before deletion: {child.pk}")

# Delete the child first
child.delete()
print(f"Child PK after deletion: {child.pk}")

# Now delete the parent
parent.delete()
print(f"Parent PK after deletion: {parent.pk}")