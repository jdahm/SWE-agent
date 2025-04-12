import os
os.system("pip install irc")

#!/usr/bin/env python
"""
Script to reproduce the issue described in the PR description.
"""
import sys
import os
import importlib

# Import pmxbot modules
import pmxbot
import pmxbot.core as core
import pmxbot.logging as logging
from pmxbot.dictlib import ConfigDict

# Print module paths to debug
print(f"pmxbot.__file__: {pmxbot.__file__}")
print(f"pmxbot.core.__file__: {core.__file__}")
print(f"pmxbot.logging.__file__: {logging.__file__}")

# Create a minimal config
config = ConfigDict({
    'database': ':memory:',
    'log_channels': ['#test'],
    'bot_nickname': 'testbot',
})

# Initialize the bot
bot = core.initialize(config)

# Check if Logger.store is set
print(f"logging.Logger.store: {getattr(logging.Logger, 'store', None)}")

# Check if there are multiple versions of pmxbot.logging
print("\nChecking for multiple versions of pmxbot.logging:")
for name, module in sys.modules.items():
    if 'pmxbot.logging' in name or (hasattr(module, '__name__') and 'pmxbot.logging' in getattr(module, '__name__', '')):
        print(f"Module: {name}, Path: {getattr(module, '__file__', 'No file')}")

# Try to access the store attribute
try:
    logging.Logger.store.message("logged", "testrunner", "some text")
    print("Successfully called logging.Logger.store.message()")
except AttributeError as e:
    print(f"Error: {e}")
