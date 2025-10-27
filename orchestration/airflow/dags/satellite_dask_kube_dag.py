from airflow.decorators import dag, task
from datetime import datetime
from driver import run_dask_job, run_dbt
from orchestration.airflow.plugins.logging_utils import get_logger

logger = get_logger()
@dag(dag_id='satellite_dask_kube_dag', start_date=datetime(2025,1,1), schedule_interval='@daily', catchup=False)
def satellite_dask_kube():
    @task()
    def run_pipeline():
        try:
            run_dask_job()
            run_dbt()
            logger.info('Pipeline DAG completed successfully')
        except Exception as e:
            logger.error(f'Pipeline DAG failed: {e}')
            raise
    run_pipeline()
satellite_dask_kube()
