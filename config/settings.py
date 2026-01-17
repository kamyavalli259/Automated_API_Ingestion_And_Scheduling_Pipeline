import os
from datetime import timedelta

API_URL = "https://api.publicapis.org/entries"  # safe public API
FETCH_INTERVAL_MINUTES = 60

# Storage
USE_S3 = False  # set True when AWS is configured
LOCAL_DATA_PATH = "data"

# S3
S3_BUCKET = "your-s3-bucket-name"
S3_PREFIX = "api_ingestion"

# Retention
HOT_DAYS = 7
WARM_DAYS = 30

LOG_FILE = "logs/pipeline.log"
