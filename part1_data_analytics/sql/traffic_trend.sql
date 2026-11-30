WITH yearly_totals AS (
    SELECT
        strftime('%Y', date_time) AS year,
        SUM(traffic_volume) AS total_traffic
    FROM traffic_volume
    GROUP BY strftime('%Y', date_time)
)

SELECT
    year,
    total_traffic,
    LAG(total_traffic) OVER (ORDER BY year) AS previous_year_traffic,
    total_traffic - LAG(total_traffic) OVER (ORDER BY year) AS change,

    CASE
        WHEN LAG(total_traffic) OVER (ORDER BY year) IS NULL
            THEN 'No previous year'
        WHEN total_traffic > LAG(total_traffic) OVER (ORDER BY year)
            THEN 'Increase'
        WHEN total_traffic < LAG(total_traffic) OVER (ORDER BY year)
            THEN 'Decrease'
        ELSE 'No Change'
    END AS trend

FROM yearly_totals
ORDER BY year;


/*
Traffic volume increased significantly between 2012 and 2013.
Traffic volume increased from 8,208,767 in 2012 to 28,177,412 in 2013, an increase of 19,968,645. This is the largest year-on-year increase in the given data, indicating a substantial rise in traffic during this period.

Traffic volume showed fluctuations rather than a consistent trend.
After the increase in 2013, traffic volume decreased in 2014 and 2015, falling to 14,181,206. It then increased again in 2016 and 2017, reaching the highest value of 35,428,156 in 2017, before declining to 25,914,633 in 2018. This indicates that traffic volume varied considerably from year to year rather than following a steady upward or downward pattern.

2017 recorded the highest traffic volume in the available data.
Traffic volume reached 35,428,156 in 2017, following increases in both 2016 and 2017. However, the volume dropped by 9,513,523 in 2018, showing a significant decline after the peak.

*/