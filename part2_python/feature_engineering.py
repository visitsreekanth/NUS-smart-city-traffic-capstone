
import logging
from pathlib import Path
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)


def engineer_features(data):

    features = data.copy()

    logger.info(
        "Before feature engineering: %d rows, %d columns",
        *features.shape
    )

    features["date_time"] = pd.to_datetime(
        features["date_time"]
    )

    # Time features
    features["hour"] = (
        features["date_time"].dt.hour
    )

    features["day_of_week"] = (
        features["date_time"].dt.dayofweek
    )

    features["day_name"] = (
        features["date_time"].dt.day_name()
    )

    features["is_weekend"] = (
        features["day_of_week"]
        .isin([5, 6])
        .astype(int)
    )

    # Cyclical time encoding
    features["hour_sin"] = np.sin(
        2 * np.pi * features["hour"] / 24
    )

    features["hour_cos"] = np.cos(
        2 * np.pi * features["hour"] / 24
    )

    # Weather indicators
    features["is_rainy"] = (
        features["rain_1h"] > 0
    ).astype(int)

    features["is_snowy"] = (
        features["snow_1h"] > 0
    ).astype(int)

    # Category encoding
    features["weather_main_encoded"] = (
        features["weather_main"]
        .astype("category")
        .cat.codes
    )

    features["holiday_encoded"] = (
        features["holiday"]
        .astype("category")
        .cat.codes
    )

    # Min-max scaling
    for column in ["temp", "rain_1h"]:

        minimum = features[column].min()
        maximum = features[column].max()

        logger.debug(
            "%s min=%s max=%s",
            column,
            minimum,
            maximum
        )

        if maximum == minimum:
            features[f"{column}_scaled"] = 0

        else:
            features[f"{column}_scaled"] = (
                (features[column] - minimum)
                / (maximum - minimum)
            )

    # Congestion category based on traffic-volume terciles
    lower_threshold = (
        features["traffic_volume"].quantile(1 / 3)
    )

    upper_threshold = (
        features["traffic_volume"].quantile(2 / 3)
    )

    logger.debug(
        "Congestion thresholds: %.2f and %.2f",
        lower_threshold,
        upper_threshold
    )

    features["congestion_category"] = pd.cut(
        features["traffic_volume"],
        bins=[
            -np.inf,
            lower_threshold,
            upper_threshold,
            np.inf
        ],
        labels=[
            "low",
            "medium",
            "high"
        ],
        include_lowest=True
    )

    logger.info(
        "After feature engineering: %d rows, %d columns",
        *features.shape
    )

    return features


def run_feature_engineering(
    input_path,
    output_path
):

    data = pd.read_csv(
        input_path,
        parse_dates=["date_time"]
    )

    engineered = engineer_features(data)

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    engineered.to_csv(
        output_path,
        index=False
    )

    logger.info(
        "Feature dataset saved to %s",
        output_path
    )

    return engineered
