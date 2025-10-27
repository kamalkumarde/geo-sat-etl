import os, yaml, subprocess
from etl.transforms.geo_cleaner import clean_record
from orchestration.airflow.plugins.logging_utils import get_logger

logger = get_logger()
ENV = os.environ.get("ENVIRONMENT", "local")
with open(f"configs/{ENV}.yaml") as f:
    CONFIG = yaml.safe_load(f)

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
