from airflow.decorators import dag, task
from datetime import datetime
import requests

@dag(
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
    default_args={
        'owner': 'sereact',
        'depends_on_past': False,
        'retries': 1
    }
)
def product_pipeline():
    @task
    def trigger_indexing():
        # Call the indexing endpoint on API service
        api_url = "http://api:8080/api/v1/index"
        response = requests.post(api_url)
        response.raise_for_status()
        return "Indexing triggered successfully"

    trigger_indexing()

product_pipeline_dag = product_pipeline()
