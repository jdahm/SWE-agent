import logging
import sys

# Set up logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(filename)-25s %(lineno)4d %(levelname)-8s %(message)s",
    stream=sys.stdout
)

# Create a logger
logger = logging.getLogger("test.module")

# Log some messages
logger.debug("This is a debug message")
logger.info("This is an info message")
logger.warning("This is a warning message")
logger.error("This is an error message")

# Create another logger with a different name
another_logger = logging.getLogger("another.module")
another_logger.debug("Another debug message")