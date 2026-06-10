WITH source AS (
    SELECT * FROM {{ source('src_fintech', 'pagos') }}
),

renamed_and_casted AS (
    SELECT
        -- IDs (Estandarizamos el nombre para el futuro JOIN)
        id_pago,
        loan_id AS id_prestamo,
        
        -- Métricas
        CAST(monto_pagado AS FLOAT64) AS monto_pagado,
        CAST(dias_atraso AS INT64) AS dias_atraso,
        
        -- Fechas
        CAST(fecha_pago AS DATETIME) AS fecha_pago,
        
        -- Dimensiones
        COALESCE(UPPER(canal), 'NO_INFORMADO') AS canal_pago

    FROM source
)

SELECT * FROM renamed_and_casted