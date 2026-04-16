"""Configuration constants for the data_pipeline application."""

import os

# Database settings
DB_HOST = os.getenv("DATA_PIPELINE_DB_HOST", "localhost")
DB_PORT = int(os.getenv("DATA_PIPELINE_DB_PORT", "5432"))
DB_NAME = os.getenv("DATA_PIPELINE_DB_NAME", "analytics")

# File I/O settings
ENCODING = "utf-8"
DELIMITER = ","
OUTPUT_DIR = os.getenv("DATA_PIPELINE_OUTPUT", "./output")

# Processing settings
BATCH_SIZE = 1000
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

# Logging
LOG_LEVEL = os.getenv("DATA_PIPELINE_LOG_LEVEL", "INFO")
LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
