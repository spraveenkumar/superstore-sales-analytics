from airflow import DAG
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator
from datetime import datetime

DATABRICKS_CONN_ID = "databricks_default"

notebook_task = {
    "notebook_path": "/Workspace/Shared/superstore_etl"
}

with DAG(
    dag_id="superstore_databricks_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    run_databricks_job = DatabricksRunNowOperator(
        task_id="run_databricks_job",
        databricks_conn_id=DATABRICKS_CONN_ID,
        job_id=1120637917325225
    )

    run_databricks_job