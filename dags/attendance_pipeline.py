from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email_on_failure": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="attendance_pipeline",
    default_args=default_args,
    description="Employee Attendance ETL Pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["attendance", "etl"],
) as dag:

    check_files = BashOperator(
        task_id="check_files",
        bash_command="""
        ls /home/$(whoami)/attedence/pipeline/data/employees.csv \
           /home/$(whoami)/attedence/pipeline/data/attedence.csv
        """,
    )

    run_etl = BashOperator(
        task_id="run_etl",
        bash_command="""
        cd /home/$(whoami)/attedence/pipeline &&
        source venv/bin/activate &&
        python etl.py
        """,
    )

    run_reports = BashOperator(
        task_id="run_reports",
        bash_command="""
        mysql -u root -p0110 attedence_dw \
        < /home/$(whoami)/attedence/pipeline/sql/reports.sql
        """,
    )

    notify = BashOperator(
        task_id="notify",
        bash_command='echo "Attendance Pipeline completed successfully on $(date)"',
    )

    check_files >> run_etl >> run_reports >> notify
