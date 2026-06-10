WITH prestamos AS (
    SELECT * FROM {{ ref('stg_prestamos') }}
),

resumen_pagos AS (
    SELECT
        prestamo_id,
        -- Sumamos el total recuperado por cada préstamo
        SUM(monto_pagado) AS total_recuperado,
        -- Buscamos el peor escenario dea traso que tuvo este credito
        MAX(dias_atraso) AS max_dias_atraso,
        -- Contamos cuantos pagos realizó el cliente
        COUNT(id_pago) AS cantidad_cuotas_pagadas
    FROM {{ ref('stg_pagos') }}
    GROUP BY 1
),

final AS (
    SELECT
        p.id_prestamo,
        p.id_cliente,
        p.sucursal_nombre,
        p.estado_prestamo,
        p.monto,
        p.tasa_interes_anual,
        p.plazo_meses,
        p.fecha_otorgamiento,

        -- Datos de pagos consolidados (usamos COALESCE para manejar casos donde no hay pagos registrados)
        COALESCE(rp.total_recuperado, 0) AS total_recuperado,
        COALESCE(rp.max_dias_atraso, 0) AS max_dias_atraso,
        COALESCE(rp.cantidad_cuotas_pagadas, 0) AS cantidad_cuotas_pagadas,

        -- Metricas calculadas de negocio
        p.monto - COALESCE(rp.total_recuperado, 0) AS saldo_deuda_pendiente,

        -- Regla de negocio de Riesto
        CASE
            WHEN COALESCE(rp.max_dias_atraso, 0) > 15 THEN 'MORA CARDINAL'
            WHEN p.estado_prestamo = 'MORA' THEN 'MORA OPERATIVA'
            ELSE 'ACTIVO SALUDABLE'
        END AS clasificacion_riesgo
    FROM prestamos p
    LEFT JOIN resumen_pagos rp
        ON p.id_prestamo = rp.prestamo_id
)

SELECT * FROM final