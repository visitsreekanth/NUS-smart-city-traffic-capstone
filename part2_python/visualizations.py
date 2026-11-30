
import logging
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

logger = logging.getLogger(__name__)


def create_visualizations(data, output_dir):

    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    data = data.copy()

    data["date_time"] = pd.to_datetime(
        data["date_time"]
    )

    data["hour"] = data["date_time"].dt.hour

    data["day_of_week"] = (
        data["date_time"].dt.dayofweek
    )

    data["day_name"] = (
        data["date_time"].dt.day_name()
    )

    # Chart 1: Average traffic by hour
    hourly_traffic = (
        data.groupby("hour")["traffic_volume"]
        .mean()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    hourly_traffic.plot(
        kind="line",
        marker="o",
        ax=ax
    )

    ax.set_title("Average Traffic Volume by Hour")
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Average Traffic Volume")
    ax.grid(True, alpha=0.3)

    fig.tight_layout()

    file_path = (
        output_dir / "traffic_by_hour.png"
    )

    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    logger.info("Saved figure: %s", file_path)

    # Chart 2: Weekday versus weekend
    data["day_type"] = data["day_of_week"].apply(
        lambda day: (
            "Weekend" if day >= 5 else "Weekday"
        )
    )

    day_comparison = (
        data.groupby("day_type")["traffic_volume"]
        .mean()
        .reindex(["Weekday", "Weekend"])
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    day_comparison.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title(
        "Average Traffic: Weekday vs Weekend"
    )

    ax.set_xlabel("Day Type")
    ax.set_ylabel("Average Traffic Volume")
    ax.tick_params(axis="x", rotation=0)

    fig.tight_layout()

    file_path = (
        output_dir / "weekday_vs_weekend.png"
    )

    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    logger.info("Saved figure: %s", file_path)

    # Chart 3: Traffic by weather
    weather_traffic = (
        data.groupby("weather_main")["traffic_volume"]
        .mean()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    weather_traffic.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title(
        "Average Traffic Volume by Weather"
    )

    ax.set_xlabel("Weather")
    ax.set_ylabel("Average Traffic Volume")
    ax.tick_params(axis="x", rotation=35)

    fig.tight_layout()

    file_path = (
        output_dir / "traffic_by_weather.png"
    )

    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    logger.info("Saved figure: %s", file_path)

    # Chart 4: Traffic distribution
    fig, ax = plt.subplots(figsize=(8, 5))

    data["traffic_volume"].hist(
        bins=30,
        ax=ax
    )

    ax.set_title(
        "Distribution of Traffic Volume"
    )

    ax.set_xlabel("Traffic Volume")
    ax.set_ylabel("Frequency")

    fig.tight_layout()

    file_path = (
        output_dir / "traffic_distribution.png"
    )

    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    logger.info("Saved figure: %s", file_path)

    return True
