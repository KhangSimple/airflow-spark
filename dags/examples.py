from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime
from airflow.sdk import task

default_args = {"owner": "airflow", "start_date": datetime(2025, 3, 1)}

with DAG(
    "spark_batch_etl", default_args=default_args, schedule="@daily", catchup=False
) as dag:

    @task(task_id="start")
    def start_task():
        print("Starting the Spark ETL process...")

    start = start_task()

    spark_task = SparkSubmitOperator(
        task_id="spark_etl",
        application="/opt/airflow/jobs/test.py",
        conn_id="spark_default",
        verbose=True,
        deploy_mode="client",
        # conf={"spark.master": "spark://spark-master:7077"},
    )

    start >> spark_task
