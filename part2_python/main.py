
import argparse
import logging
from pathlib import Path
import pandas as pd
import sys

from pipeline import run_pipeline
from feature_engineering import run_feature_engineering
from visualizations import create_visualizations

from traffic_app import (
    query_summary,
    query_hourly,
    query_date,
    query_high_traffic
)

ROOT = Path(__file__).resolve().parent

RAW = (
    ROOT / "data"
    / "Metro_Interstate_Traffic_Volume.csv"
)

CLEAN = ROOT / "outputs" / "cleaned_traffic.csv"

FEATURES = (
    ROOT / "outputs"
    / "traffic_features.csv"
)

FIGURES = ROOT / "figures"


def configure_logging(debug=False):

    level = (
        logging.DEBUG
        if debug
        else logging.INFO
    )

    log_path = ROOT / "pipeline.log"

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | "
        "%(name)s | %(message)s"
    )

    root_logger = logging.getLogger()

    root_logger.setLevel(level)

    # Remove old handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Console handler
    console_handler = logging.StreamHandler()

    console_handler.setLevel(level)

    console_handler.setFormatter(formatter)

    # File handler
    file_handler = logging.FileHandler(
        log_path,
        mode="w",
        encoding="utf-8"
    )

    file_handler.setLevel(level)

    file_handler.setFormatter(formatter)

    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)


def build_all():

    cleaned = run_pipeline(
        RAW,
        CLEAN
    )

    features = run_feature_engineering(
        CLEAN,
        FEATURES
    )

    create_visualizations(
        cleaned,
        FIGURES
    )

    return cleaned, features


def cli():

    parser = argparse.ArgumentParser(
        description="Metro Interstate Traffic Analytics"
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    subparsers.add_parser(
        "build",
        help="Run the complete pipeline"
    )

    subparsers.add_parser(
        "summary",
        help="Show dataset summary"
    )

    hourly_parser = subparsers.add_parser(
        "hourly",
        help="Query traffic for a specific hour"
    )

    hourly_parser.add_argument(
        "hour",
        type=int
    )

    date_parser = subparsers.add_parser(
        "date",
        help="Query traffic for a date"
    )

    date_parser.add_argument(
        "date"
    )

    high_parser = subparsers.add_parser(
        "high-traffic",
        help="Show highest traffic records"
    )

    high_parser.add_argument(
        "--limit",
        type=int,
        default=10
    )

    args = parser.parse_args()

    configure_logging(args.debug)

    logger = logging.getLogger(__name__)

    logger.info(
        "CLI command invoked: %s | arguments: %s",
        args.command,
        vars(args)
    )

    try:

        if args.command == "build":

            build_all()

            print(
                "Pipeline completed successfully."
            )

            print(
                "Cleaned data, engineered features "
                "and figures were generated."
            )

            return

        # Automatically create cleaned dataset
        # if it does not exist
        if not CLEAN.exists():

            logger.info(
                "Cleaned dataset not found. "
                "Building cleaning pipeline."
            )

            run_pipeline(
                RAW,
                CLEAN
            )

        data = pd.read_csv(
            CLEAN,
            parse_dates=["date_time"]
        )

        # Summary
        if args.command == "summary":

            result = query_summary(data)

            print(
                f"Rows: {result['rows']:,}"
            )

            print(
                "Average traffic volume: "
                f"{result['average_traffic']:,.2f}"
            )

            print(
                "Maximum traffic volume: "
                f"{result['maximum_traffic']:,}"
            )

            print(
                "Minimum traffic volume: "
                f"{result['minimum_traffic']:,}"
            )

        # Hourly query
        elif args.command == "hourly":

            result = query_hourly(
                data,
                args.hour
            )

            if result["count"] == 0:

                print(
                    f"No data available for hour {args.hour}."
                )

            else:

                print(
                    f"Hour {args.hour:02d}: "
                    f"Average traffic = "
                    f"{result['average_traffic']:,.2f}"
                )

                print(
                    f"Records = {result['count']:,}"
                )

        # Date query
        elif args.command == "date":

            result = query_date(
                data,
                args.date
            )

            if result["count"] == 0:

                print(
                    "No records available for "
                    f"{args.date}"
                )

            else:

                print(
                    f"Date: {result['date']}"
                )

                print(
                    "Average traffic: "
                    f"{result['average_traffic']:,.2f}"
                )

                print(
                    "Maximum traffic: "
                    f"{result['max_traffic']:,}"
                )

                print(
                    f"Records: {result['count']:,}"
                )

        # High traffic query
        elif args.command == "high-traffic":

            if args.limit <= 0:

                raise ValueError(
                    "Limit must be greater than zero."
                )

            result = query_high_traffic(
                data,
                args.limit
            )

            print(
                result.to_string(index=False)
            )

    except (ValueError, OSError, KeyError) as exc:

        logger.error(
            "Command failed: %s",
            exc
        )

        print(f"Error: {exc}")

        sys.exit(1)


if __name__ == "__main__":
    cli()
