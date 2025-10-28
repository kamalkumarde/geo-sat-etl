from airflow.models.dagbag import DagBag
import os

# Define the path relative to the project root
DAG_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'dags')

def test_dag_import():
    # Pass the custom DAG folder path to the DagBag constructor
    dagbag = DagBag(dag_folder=DAG_FOLDER, include_examples=False) # include_examples=False speeds up testing

    # The test will now load only the DAGs from your project folder
    assert 'satellite_dask_kube_dag' in dagbag.dags
    # Optionally, you should also assert that there are no import errors
    assert not dagbag.import_errors, "Airflow import errors found!"