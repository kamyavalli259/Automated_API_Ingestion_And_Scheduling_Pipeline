'''
Pipline Orchestration
'''
import logging
from api.fetch_api_data import fetch_api_data
from validation.schema_validation import validate_api_data
from storage.local_storage import save_locally
from storage.s3_storage import upload_to_s3
from config import settings

logging.basicConfig(
    filename=settings.LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def run_pipeline():
    logging.info("Pipeline started")

    data = fetch_api_data(settings.API_URL)
    validate_api_data(data)

    if settings.USE_S3:
        key = upload_to_s3(data, settings.S3_BUCKET, settings.S3_PREFIX)
        logging.info(f"Uploaded data to S3: {key}")
    else:
        path = save_locally(data, settings.LOCAL_DATA_PATH)
        logging.info(f"Saved data locally at {path}")

    logging.info("Pipeline completed successfully")

if __name__ == "__main__":
    run_pipeline()
