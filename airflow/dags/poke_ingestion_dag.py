from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import requests
from minio_client import store_to_minio


POKEMON_API_URL = "https://pokeapi.co/api/v2/pokemon/{}"
NUM_POKEMON_PER_RUN = 80
POKEMON_COUNT_FILE = "/opt/airflow/plugins/pokemon_count.txt"


# -----------------------------
# Helper Functions
# -----------------------------
def current_number_pokemon_id():
    with open(POKEMON_COUNT_FILE, 'r') as f:
        return int(f.read().strip())


def update_pokemon_id(next_id):
    with open(POKEMON_COUNT_FILE, 'w') as f:
        f.write(str(next_id))


def ingest_pokemon():
    start_id = current_number_pokemon_id()
    end_id = min(start_id + NUM_POKEMON_PER_RUN - 1, 1025)  # stop at 1025

    for pokemon_id in range(start_id, end_id + 1):
        response = requests.get(POKEMON_API_URL.format(pokemon_id))
        if response.status_code == 200:
            pokemon_data = response.json()
            store_to_minio(pokemon_data, pokemon_id)
        else:
            print(f"Failed to fetch Pokémon {pokemon_id}")

    # Update file for next run; do not exceed 1025
    next_id = end_id + 1 if end_id < 1025 else 1025
    update_pokemon_id(next_id)


# -----------------------------
# DAG Definition
# -----------------------------
default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": datetime(2025, 8, 14),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    dag_id="pokemon_ingestion_dag",
    default_args=default_args,
    schedule_interval="0 */2 * * *",  # every 2 hours
    catchup=False,
)

ingest_task = PythonOperator(
    task_id="ingest_pokemon_task",
    python_callable=ingest_pokemon,
    dag=dag
)