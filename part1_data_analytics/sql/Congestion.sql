SELECT
  AVG(CASE WHEN traffic_volume > 5500 THEN 1.0 ELSE 0.0 END) AS p_congestion,
  AVG(CASE WHEN weather_main = 'Clear' THEN 1.0 ELSE 0.0 END) AS p_clear,
  AVG(CASE WHEN traffic_volume > 5500 AND weather_main = 'Clear' THEN 1.0 ELSE 0.0 END)
    AS p_congestion_and_clear
FROM traffic_volume;
