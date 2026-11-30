
import logging
import pandas as pd

logger = logging.getLogger(__name__)


def query_summary(data):

    return {
        "rows": len(data),
        "average_traffic": data["traffic_volume"].mean(),
        "maximum_traffic": data["traffic_volume"].max(),
        "minimum_traffic": data["traffic_volume"].min()
    }


def query_hourly(data, hour):

    if not isinstance(hour, int) or not 0 <= hour <= 23:
        raise ValueError(
            "Hour must be between 0 and 23."
        )

    subset = data[
        data["date_time"].dt.hour == hour
    ]

    if subset.empty:
        return {
            "hour": hour,
            "count": 0,
            "average_traffic": None
        }

    return {
        "hour": hour,
        "count": len(subset),
        "average_traffic": subset["traffic_volume"].mean()
    }


def query_date(data, date_string):

    parsed_date = pd.to_datetime(
        date_string,
        format="%Y-%m-%d",
        errors="raise"
    )

    subset = data[
        data["date_time"].dt.date == parsed_date.date()
    ]

    if subset.empty:
        return {
            "date": date_string,
            "count": 0,
            "average_traffic": None,
            "max_traffic": None
        }

    return {
        "date": date_string,
        "count": len(subset),
        "average_traffic": subset["traffic_volume"].mean(),
        "max_traffic": subset["traffic_volume"].max()
    }


def query_high_traffic(data, limit=10):

    return data.nlargest(
        limit,
        "traffic_volume"
    )[
        [
            "date_time",
            "traffic_volume",
            "weather_main"
        ]
    ]
