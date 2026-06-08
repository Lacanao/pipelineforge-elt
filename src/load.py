import pandas as pd
import os
from google.cloud import bigquery

# 1. Apuntar a la tarjeta de acceso (Service Account)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "../gcp-credentials.json" # Ruta a las credenciales del Service Account

# 2. Conectar al frigorífico (BigQuery)
client = bigquery.Client() # Crear un cliente de BigQuery usando las credenciales configuradas
proyecto = client.project # Obtener el ID del proyecto desde las credenciales
dataset_id = f"{proyecto}.raw_fintech" # Nombre del dataset donde se cargarán las tablas

# 3. Crear el sector raw si no existe
dataset = bigquery.Dataset(dataset_id) # Crear un objeto Dataset
dataset.location = "US" # Establecer la ubicación del dataset
client.create_dataset(dataset, exists_ok=True) # Crear el dataset en BigQuery, ignorando el error si ya existe
print(f"Dataset {dataset_id} listo en la nube.") #

# 4. Leer los datos locales
print("Leyendo CSVs locales...")
df_prestamos = pd.read_csv('../data/raw/prestamos.csv')
df_pagos = pd.read_csv('../data/raw/pagos.csv')

# 5. Configuración para que la carga de datos reemplace la tabla si ya existe (en lugar de agregar o fallar)
job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE") # 

# 6. Subir los datos
print("Subiendo préstamos a BigQuery (puede tardar unos segundos)...")
client.load_table_from_dataframe(df_prestamos, f"{dataset_id}.prestamos", job_config=job_config).result() # Cargar el DataFrame de préstamos a BigQuery, esperando a que termine

print("Subiendo pagos a BigQuery...")
client.load_table_from_dataframe(df_pagos, f"{dataset_id}.pagos", job_config=job_config).result() # Cargar el DataFrame de pagos a BigQuery, esperando a que termine

print("Carga exitosa: Datos listos para dbt")