import os, yaml, subprocess
from etl.transforms.geo_cleaner import clean_record, logger as geo_cleaner_logger_placeholder # <-- Import the placeholder logger
from orchestration.airflow.plugins.logging_utils import get_logger

ENV = os.environ.get("ENVIRONMENT", "local")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Construct the full absolute path to the config file
config_path = os.path.join(SCRIPT_DIR, "configs", f"{ENV}.yaml")
# 1. Configuration is loaded first.
with open(config_path) as f:
    CONFIG = yaml.safe_load(f)
    print(CONFIG)

# 2. Initialize the logger for the driver script
logger = get_logger(CONFIG['pipeline_log_file']) 
logger.info("Configuration loaded and logger initialized.")

# 3. Update the logger in the geo_cleaner module
from etl.transforms import geo_cleaner
geo_cleaner.logger = logger # This points the geo_cleaner's logger to the initialized logger

OUTPUT_GCS_PATH = CONFIG['gcs_bucket']

OUTPUT_GCS_PATH = CONFIG['gcs_bucket']
BIGQUERY_TABLE = CONFIG['bigquery_table']
WORKER_POD_SPEC = CONFIG['dask_worker_spec']
DBT_TARGET = CONFIG['dbt_target']

def run_dask_job():
    logger.info(f"Running Dask job to write to {OUTPUT_GCS_PATH}")

def run_dbt():
    logger.info(f"Running DBT models for {DBT_TARGET}")

if __name__ == "__main__":
    run_dask_job()
    run_dbt()
