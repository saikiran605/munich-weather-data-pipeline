from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="weather_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    clean_data = BashOperator(
        task_id="clean_data",
        bash_command="echo 'Cleaning weather data'"
    )

    load_postgres = BashOperator(
        task_id="load_postgres",
        bash_command="echo 'Loading data to PostgreSQL'"
    )

    clean_data >> load_postgres
