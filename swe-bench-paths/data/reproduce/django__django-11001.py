import os
import django
from django.conf import settings
from django.db import models, connection
from django.db.models.expressions import RawSQL

# Configure Django settings
if not settings.configured:
    settings.configure(
        DATABASES={
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": ":memory:",
            }
        },
        INSTALLED_APPS=[],
    )
    django.setup()

# Create a simple model for testing
class TestModel(models.Model):
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    
    class Meta:
        # This is a trick to avoid creating tables in the database
        # We"re just using the model for query building
        managed = False
        app_label = "test_app"

# Create a query with multiple RawSQL expressions
query = TestModel.objects.all().order_by(
    RawSQL("""
        case when status in ("accepted", "verification")
             then 2 else 1 end""", []).desc(),
    RawSQL("""
        case when status in ("accepted", "verification")
             then (name)
             else null end""", []).asc(),
    RawSQL("""
        case when status not in ("accepted", "verification")
             then (name)
             else null end""", []).desc()
)

# Get the SQL query
compiler = query.query.get_compiler("default")
sql, params = compiler.as_sql()

print("Generated SQL:")
print(sql)
print("\nParameters:", params)

# Get the order by items
order_by_items = compiler.get_order_by()

print("\nNumber of order by items:", len(order_by_items))
print("Expected number: 3")
print("Fix works correctly:", len(order_by_items) == 3)

# Print the order by items
print("\nOrder by items:")
for i, (expr, (sql, params, is_ref)) in enumerate(order_by_items):
    print(f"Item {i+1}:")
    print(f"SQL: {sql}")
    print(f"Params: {params}")
    print()