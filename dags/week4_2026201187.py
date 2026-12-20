from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def extract():
    print("Extract mərhələsi başladı")

def transform():
    print("Transform mərhələsi başladı")

def load():
    print("Load mərhələsi başladı")


with DAG(
    dag_id="week4_2026201187",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["week4", "data-engineering"]
) as dag:

    task_extract = PythonOperator(
        task_id="extract",
        python_callable=extract
    )

    task_transform = PythonOperator(
        task_id="transform",
        python_callable=transform
    )

    task_load = PythonOperator(
        task_id="load",
        python_callable=load
    )

    task_extract >> task_transform >> task_load
    