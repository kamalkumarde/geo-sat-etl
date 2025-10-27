import pytest
from airflow.models import DagBag

def test_dag_import():
    dagbag = DagBag()
    assert 'satellite_dask_kube_dag' in dagbag.dags
