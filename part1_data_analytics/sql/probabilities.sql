
WITH probability_data AS (
    SELECT
        COUNT(*) AS total_records,

        -- Congestion: traffic volume > 5500
        SUM(CASE
            WHEN traffic_volume > 5500 THEN 1
            ELSE 0
        END) AS congestion_records,

        -- Clear weather
        SUM(CASE
            WHEN weather_main = 'Clear' THEN 1
            ELSE 0
        END) AS clear_weather_records,

        -- High temperature: above 292 Kelvin
        SUM(CASE
            WHEN temp > 292 THEN 1
            ELSE 0
        END) AS high_temp_records,

        -- Congestion AND clear weather
        SUM(CASE
            WHEN traffic_volume > 5500
             AND weather_main = 'Clear' THEN 1
            ELSE 0
        END) AS congestion_clear_records,

        -- Congestion AND high temperature
        SUM(CASE
            WHEN traffic_volume > 5500
             AND temp > 292 THEN 1
            ELSE 0
        END) AS congestion_high_temp_records,

        -- Congestion AND non-clear weather
        SUM(CASE
            WHEN traffic_volume > 5500
             AND weather_main <> 'Clear' THEN 1
            ELSE 0
        END) AS congestion_nonclear_records,

        -- No congestion AND clear weather
        SUM(CASE
            WHEN traffic_volume <= 5500
             AND weather_main = 'Clear' THEN 1
            ELSE 0
        END) AS no_congestion_clear_records,

        -- No congestion AND non-clear weather
        SUM(CASE
            WHEN traffic_volume <= 5500
             AND weather_main <> 'Clear' THEN 1
            ELSE 0
        END) AS no_congestion_nonclear_records

    FROM traffic_volume
),

probabilities AS (
    SELECT
        *,
        1.0 * congestion_records / total_records
            AS p_congestion,

        1.0 * clear_weather_records / total_records
            AS p_clear_weather,

        1.0 * congestion_clear_records / total_records
            AS p_congestion_clear

    FROM probability_data
)

SELECT
    -- 3.1 Basic probability

    ROUND(p_congestion, 9)
        AS "P(Congestion)",

    ROUND(p_clear_weather, 9)
        AS "P(Clear Weather)",

    ROUND(p_congestion_clear, 9)
        AS "P(Congestion AND Clear Weather)",

    -- 3.2 Conditional probability

    ROUND(
        1.0 * congestion_clear_records /
        NULLIF(congestion_records, 0), 9
    ) AS "P(Clear Weather | Congestion)",

    ROUND(
        1.0 * congestion_high_temp_records /
        NULLIF(congestion_records, 0), 9
    ) AS "P(High Temperature | Congestion)",

    -- Independence test

    ROUND(
        p_congestion * p_clear_weather, 9
    ) AS "P(Congestion) * P(Clear Weather)",

    ROUND(
        p_congestion_clear /
        NULLIF(p_congestion * p_clear_weather, 0), 9
    ) AS "Observed Intersection / Expected Intersection",

    CASE
        WHEN ABS(
            p_congestion_clear -
            (p_congestion * p_clear_weather)
        ) < 0.000000001
        THEN 'Independent'
        ELSE 'Not Independent'
    END AS "Independence Result",

    -- Odds ratio: Clear vs Non-clear weather

    ROUND(
        1.0 * congestion_clear_records *
        no_congestion_nonclear_records
        /
        NULLIF(
            congestion_nonclear_records *
            no_congestion_clear_records, 0
        ), 9
    ) AS "Odds Ratio: Clear vs Non-clear Weather"

FROM probabilities;
