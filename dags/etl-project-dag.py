from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="employee_etl_dag",
    start_date=datetime(2026, 12, 6),
    schedule="1/3 * * * *",
    catchup=False,
    tags=["demo", "bash"],
) as dag:

    # Start Task
    start = EmptyOperator(
        task_id="start"
    )

    # Bash Task - Execute Shell Script
    extract_script = BashOperator(
        task_id="Extract",
        bash_command="/home/azureuser/etl-project/scripts/extract.sh "
    )
    
    # Bash Task - Execute Shell Script
    transform_script = BashOperator(
        task_id="Transform",
        bash_command="/home/azureuser/etl-project/scripts/transform.sh "
    )
    
    # Bash Task - Execute Shell Script
    load_script = BashOperator(
        task_id="Load",
        bash_command="/home/azureuser/etl-project/scripts/load.sh "
    )

    # End Task
    end = EmptyOperator(
        task_id="end"
    )

    # Task Dependency using Shift Operator
    start >> extract_script >> transform_script >> load_script >> end
