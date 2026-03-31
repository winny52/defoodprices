from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# This adds your 'projects' folder to the path so Airflow can find ingest.py
sys.path.append('/opt/airflow/dags/repo') 

# Define what happens when the DAG runs
def run_ingestion():
    # We import your existing function here
    from ingest import load_data
    load_data()

default_args = {
    'owner': 'winny',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='kenya_food_prices_v1',
    default_args=default_args,
    start_date=datetime(2026, 2, 1),
    schedule_interval='@monthly', # Runs once a month
    catchup=False
) as dag:

    task_ingest = PythonOperator(
        task_id='ingest_from_csv',
        python_callable=run_ingestion
    )