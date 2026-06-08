WITH source AS (
    SELECT * FROM {{ source('src_fintech', 'prestamos') }} -- Referencia a la tabla de préstamos crudos definida en sources.yml
),

renamed_and_casted AS (
    SELECT
        -- IDs
        prestamo_id AS id_prestamo, -- Renombrar para claridad
        cliente_id AS id_cliente, -- Renombrar para claridad

        -- Metricas financieras
        CAST(monto AS FLOAT64) AS monto, -- Asegurar que monto sea un número decimal
        CAST(tasa_anual AS FLOAT64) AS tasa_interes_anual, -- Asegurar que tasa_anual sea un número decimal
        CAST(plazo_meses AS INT64) AS plazo_meses, -- Asegurar que plazo_meses sea un entero

        -- Fechas (Estandarización a formato DATE)
        CAST(fecha_otorgamiento AS DATETIME) AS fecha_otorgamiento, -- Convertir a formato DATETIME

        -- Dimensiones limpias (Todo mayusculas para envitar duplicados logicos)
        UPPER(estado) AS estado_prestamo, -- Estandarizar estado a mayúsculas
        COALESCE(UPPER(sucursal), 'NO_INFORMADA') AS sucursal_nombre -- Estandarizar sucursal a mayúsculas y manejar nulos

    FROM source
)

SELECT * FROM renamed_and_casted