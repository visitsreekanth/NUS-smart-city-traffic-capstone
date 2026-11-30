
from pathlib import Path
import logging
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)

EXPECTED_COLUMNS = [
    "holiday",
    "temp",
    "rain_1h",
    "snow_1h",
    "clouds_all",
    "weather_main",
    "weather_description",
    "date_time",
    "traffic_volume"
]


def load_raw_data(path):
    """Load raw CSV and validate required columns."""
    path = Path(path)

    try:
        data = pd.read_csv(path)
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as exc:
        logger.error("Unable to read CSV: %s", exc, exc_info=True)
        raise

    missing_columns = [
        column for column in EXPECTED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    logger.info(
        "Raw data loaded successfully: %d rows, %d columns",
        *data.shape
    )

    return data


def clean_data(data):
    """Clean and validate the dataset."""

    cleaned = data.copy()

    # 1. Standardise categorical values
    for column in [
        "holiday",
        "weather_main",
        "weather_description"
    ]:

        cleaned[column] = (
            cleaned[column]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    holiday_missing = cleaned["holiday"].isna().sum()

    cleaned["holiday"] = cleaned["holiday"].fillna("none")

    if holiday_missing:
        logger.warning(
            "Filled %d missing holiday values with 'none'",
            holiday_missing
        )

    logger.info("Categorical values standardised")

    # 2. Validate date/time
    cleaned["date_time"] = pd.to_datetime(
        cleaned["date_time"],
        errors="coerce"
    )

    invalid_dates = cleaned["date_time"].isna().sum()

    if invalid_dates:
        cleaned = cleaned.dropna(
            subset=["date_time"]
        )

        logger.warning(
            "Dropped %d invalid date/time rows",
            invalid_dates
        )
    else:
        logger.info("Date/time validation passed")

    # 3. Remove duplicate rows
    duplicates = cleaned.duplicated().sum()

    if duplicates:
        cleaned = cleaned.drop_duplicates()

        logger.warning(
            "Removed %d duplicate rows",
            duplicates
        )
    else:
        logger.info("No duplicate rows found")

    # 4. Convert numeric columns
    numeric_columns = [
        "temp",
        "rain_1h",
        "snow_1h",
        "clouds_all",
        "traffic_volume"
    ]

    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(
            cleaned[column],
            errors="coerce"
        )

        missing = cleaned[column].isna().sum()

        if missing:
            median_value = cleaned[column].median()

            cleaned[column] = cleaned[column].fillna(
                median_value
            )

            logger.warning(
                "Imputed %d missing values in %s using median",
                missing,
                column
            )

    # 5. Temperature validation
    invalid_temp = (
        (cleaned["temp"] < 0)
        | (cleaned["temp"] > 350)
    )

    if invalid_temp.any():

        median_temp = cleaned.loc[
            ~invalid_temp, "temp"
        ].median()

        count = invalid_temp.sum()

        cleaned.loc[
            invalid_temp, "temp"
        ] = median_temp

        logger.warning(
            "Imputed %d invalid temperature values",
            count
        )

    # 6. Rainfall validation
    invalid_rain = (
        (cleaned["rain_1h"] < 0)
        | (cleaned["rain_1h"] > 9000)
    )

    if invalid_rain.any():

        median_rain = cleaned.loc[
            ~invalid_rain, "rain_1h"
        ].median()

        count = invalid_rain.sum()

        cleaned.loc[
            invalid_rain, "rain_1h"
        ] = median_rain

        logger.warning(
            "Imputed %d invalid rainfall values",
            count
        )

    # 7. Snow validation
    invalid_snow = cleaned["snow_1h"] < 0

    if invalid_snow.any():

        median_snow = cleaned.loc[
            ~invalid_snow, "snow_1h"
        ].median()

        count = invalid_snow.sum()

        cleaned.loc[
            invalid_snow, "snow_1h"
        ] = median_snow

        logger.warning(
            "Imputed %d negative snow values",
            count
        )

    # 8. Cloud coverage validation
    invalid_clouds = (
        (cleaned["clouds_all"] < 0)
        | (cleaned["clouds_all"] > 100)
    )

    if invalid_clouds.any():

        median_clouds = cleaned.loc[
            ~invalid_clouds, "clouds_all"
        ].median()

        count = invalid_clouds.sum()

        cleaned.loc[
            invalid_clouds, "clouds_all"
        ] = median_clouds

        logger.warning(
            "Imputed %d invalid cloud coverage values",
            count
        )

    # 9. Traffic validation
    invalid_traffic = cleaned["traffic_volume"] < 0

    if invalid_traffic.any():

        median_traffic = cleaned.loc[
            ~invalid_traffic, "traffic_volume"
        ].median()

        count = invalid_traffic.sum()

        cleaned.loc[
            invalid_traffic, "traffic_volume"
        ] = median_traffic

        logger.warning(
            "Imputed %d negative traffic values",
            count
        )

    # 10. Sort by date/time
    cleaned = cleaned.sort_values(
        "date_time"
    ).reset_index(drop=True)

    logger.info(
        "Cleaning completed: %d rows, %d columns",
        *cleaned.shape
    )

    return cleaned


def run_pipeline(input_path, output_path):

    raw_data = load_raw_data(input_path)

    cleaned_data = clean_data(raw_data)

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    cleaned_data.to_csv(
        output_path,
        index=False
    )

    logger.info(
        "Cleaned dataset saved to %s",
        output_path
    )

    return cleaned_data
