import os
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
os.remove("config.toml")
