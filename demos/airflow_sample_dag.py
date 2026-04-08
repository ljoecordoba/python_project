"""A sample Airflow DAG file for demonstration (not executed by tests).

This file shows how a simple DAG would look. It's a static example and
isn't imported or run by the test suite to avoid requiring Airflow.
"""

from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator


def hello():
    print("hello from dag")


with DAG(dag_id="demo_dag", start_date=datetime(2023, 1, 1), schedule_interval="@daily") as dag:
    t1 = PythonOperator(task_id="hello", python_callable=hello)
