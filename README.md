# 🏦 PipelineForge ETL — CrediNow Analytics
> Pipeline ELT automatizado para unificar fuentes de datos financieros y calcular riesgo crediticio diario.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![dbt](https://img.shields.io/badge/dbt-Core-FF69B4)
![BigQuery](https://img.shields.io/badge/Google_Cloud-BigQuery-4285F4)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Orchestration-2088FF)

## 🎯 El Problema
El equipo de riesgos de CrediNow exportaba manualmente los préstamos de su CRM y los pagos de su plataforma online. Perdían horas cruzando datos en Excel, los reportes llegaban tarde y el cálculo de mora tenía errores humanos.

## 💡 La Solución
Construí una arquitectura ELT en la nube. Los datos se ingieren automáticamente a Google BigQuery, se limpian y transforman usando dbt, y se evalúan contra reglas estrictas de calidad de datos. Todo el proceso corre solo a las 7:30 AM.

## 🏗️ Arquitectura
```text
⏰ GitHub Actions (CRON)
   │
   ├── 1. EL: Extracció (Python) ──> Carga (BigQuery: raw)
   ├── 2. T: Transformación (dbt) ──> Staging ──> Marts (fct_prestamos)
   └── 3. Control: dbt tests ──> Docs automáticas

## 🚀 Cómo Usar

Para reproducir este proyecto en tu entorno local:

1. **Clonar el repositorio:**
```bash
   git clone [https://github.com/](https://github.com/)[tu-usuario]/pipelineforge-etl.git
   cd pipelineforge-etl

2. **Instalar Dependencias**

pip install -r requirements.txt

3. **Configurar credenciales GCP**

 Crear un archivo .env en la raíz.

   Agregar tu ruta: GOOGLE_APPLICATION_CREDENTIALS_JSON=ruta/a/tu/key.json

4. **Ejecutar Pipeline**

# Carga cruda a BigQuery
   python src/load.py
   
   # Transformación y testing con dbt
   dbt run --project-dir dbt/pipeline
   dbt test --project-dir dbt/pipeline