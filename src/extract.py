import pandas as pd
import numpy as np
from faker import Faker
import os

# 1. Asegurar que exista la carpeta de destino
os.makedirs('../data/raw', exist_ok=True) # Crear la carpeta data/raw si no existe

fake = Faker('es_AR') # Configuración regional para datos en español de Argentina
np.random.seed(42) 

n = 100000 # Número de préstamos a generar

print("Generando datos de préstamos...")
# Tabla préstamos (Fuente 1)
prestamos = pd.DataFrame({
    'prestamo_id': [f'P{i:06d}' for i in range(n)], # ID único del préstamo
    'cliente_id': [f'C{np.random.randint(1,20000):05d}' for _ in range(n)], # ID del cliente (puede repetirse)
    'monto': np.random.choice([None, *np.random.uniform(5000, 500000, 500)], n), # Monto del préstamo, con algunos valores faltantes
    'tasa_anual': np.random.uniform(0.35, 1.20, n), # Tasa anual entre 35% y 120%
    'plazo_meses': np.random.choice([6,12,18,24,36,48], n), # Plazo en meses
    'fecha_otorgamiento': pd.date_range('2021-01-01', periods=n, freq='45min'), # Fecha de otorgamiento
    'estado': np.random.choice(['activo','cancelado','mora','refinanciado'], n,
                                p=[0.5, 0.25, 0.15, 0.10]),
    'sucursal': np.random.choice(['online','presencial_ba','presencial_gba',None], n, p=[0.6, 0.2, 0.15, 0.05]), # sucursal donde se otorgó el préstamo, con algunos valores faltantes
}) # 
prestamos.to_csv('../data/raw/prestamos.csv', index=False) # Guardar la tabla de préstamos en formato CSV

print("Generando datos de pagos...")
# Tabla pagos (Fuente 2 - esquema diferente)
pagos = pd.DataFrame({
    'id_pago': range(n*3), # ID único del pago
    'loan_id': [f'P{np.random.randint(0,n):06d}' for _ in range(n*3)], # ID del préstamo asociado, puede no coincidir con prestamos.prestamo_id para simular datos desordenados
    'fecha_pago': pd.date_range('2021-02-01', periods=n*3, freq='15min'), # Fecha de pago, comenzando un mes después del primer préstamo
    'monto_pagado': np.random.uniform(500, 20000, n*3), # Monto pagado entre 500 y 20,000
    'canal': np.random.choice(['app','banco','efectivo','debito_auto',None], n*3), # Canal de pago, con algunos valores faltantes
    'dias_atraso': np.random.choice([0,0,0,1,5,15,30,60], n*3), # Días de atraso, con mayoría de pagos a tiempo
})
pagos.to_csv('../data/raw/pagos.csv', index=False) # Guardar la tabla de pagos en formato CSV

print(f"Extracción exitosa: {len(prestamos)} préstamos y {len(pagos)} pagos guardados en data/raw/")