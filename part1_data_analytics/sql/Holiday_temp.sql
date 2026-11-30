
WITH hol AS (
    SELECT DISTINCT
        date(date_time) AS holiday_date,
        holiday
    FROM traffic_volume
    WHERE holiday IN ('New Years Day', 'Labor Day')
      AND strftime('%Y', date_time) IN ('2015', '2016', '2017')
)

SELECT
    h.holiday,
    strftime('%Y', h.holiday_date) AS year,
    h.holiday_date,
    ROUND(AVG(t.temp) - 273.15, 2) AS avg_temp_c,
    ROUND(AVG(t.traffic_volume), 0) AS avg_traffic

FROM hol h
JOIN traffic_volume t
    ON date(t.date_time) = h.holiday_date
   AND t.temp > 0

GROUP BY
    h.holiday,
    h.holiday_date

ORDER BY
    year,
    h.holiday;