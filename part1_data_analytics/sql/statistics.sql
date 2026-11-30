
WITH ordered AS (
    SELECT
        traffic_volume,
        ROW_NUMBER() OVER (ORDER BY traffic_volume) AS rn,
        COUNT(*) OVER () AS n
    FROM traffic_volume
    WHERE traffic_volume IS NOT NULL
),

stats AS (
    SELECT
        COUNT(*) AS record_count,

        -- Mean
        AVG(traffic_volume) AS mean,

        -- Minimum and maximum
        MIN(traffic_volume) AS min_volume,
        MAX(traffic_volume) AS max_volume,

        -- Population variance
        AVG(
            (traffic_volume -
                (SELECT AVG(traffic_volume)
                 FROM traffic_volume
                 WHERE traffic_volume IS NOT NULL)
            ) *
            (traffic_volume -
                (SELECT AVG(traffic_volume)
                 FROM traffic_volume
                 WHERE traffic_volume IS NOT NULL)
            )
        ) AS variance

    FROM traffic_volume
    WHERE traffic_volume IS NOT NULL
),

median AS (
    SELECT
        AVG(traffic_volume) AS median
    FROM ordered
    WHERE rn IN (
        (n + 1) / 2,
        (n + 2) / 2
    )
)

SELECT
    record_count,
    ROUND(mean, 2) AS mean,
    ROUND(median, 2) AS median,
    ROUND(SQRT(variance), 2) AS standard_deviation,
    ROUND(variance, 2) AS variance,
    max_volume - min_volume AS range,
    min_volume,
    max_volume
FROM stats
CROSS JOIN median;