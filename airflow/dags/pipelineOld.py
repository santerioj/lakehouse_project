from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG("lakehouse_pipeline",
         start_date=datetime(2024,1,1),
         schedule_interval=None,
         catchup=False) as dag:

    bronze = BashOperator(
        task_id="bronze",
        bash_command="spark-submit /opt/spark/jobs/bronze.py"
    )

    prata = BashOperator(
        task_id="prata",
        bash_command="spark-submit /opt/spark/jobs/prata.py"
    )

    ouro = BashOperator(
        task_id="ouro",
        bash_command="spark-submit /opt/spark/jobs/ouro.py"
    )

    bronze >> prata >> ouro
