
# Metro Interstate Traffic Analytics
## Capstone Part 2

## 1. Project Overview

This project develops a reproducible Python data analytics pipeline
using the Metro Interstate Traffic Volume dataset.

The project includes:
- Data loading and schema validation
- Data cleaning and duplicate removal
- Missing-value handling
- Outlier validation
- Feature engineering
- Data visualization
- Logging
- Command-line traffic analytics

## 2. Project Structure

capstone_part2/
- data/
- outputs/
- figures/
- pipeline.py
- feature_engineering.py
- visualizations.py
- traffic_app.py
- main.py
- pipeline.log
- README.md
- report.md
- requirements.txt

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Logging
- Command-line interface
- Git and GitHub

## 4. Installation

Install Python on your computer.

Open the terminal inside the project folder and run:

pip install -r requirements.txt

## 5. Run the Pipeline

To execute all stages:

python main.py build

The project generates:
- Cleaned traffic dataset
- Engineered feature dataset
- Visualizations
- Pipeline log file

## 6. CLI Commands

Dataset summary:

python main.py summary

Hourly traffic:

python main.py hourly 8

Date query:

python main.py date 2016-10-01

High traffic records:

python main.py high-traffic --limit 10

Debug mode:

python main.py --debug build

## 7. Logging

The project uses Python's logging module.

Log levels:

DEBUG:
Intermediate calculations and troubleshooting information.

INFO:
Successful execution and pipeline milestones.

WARNING:
Recoverable issues, data modifications and imputations.

ERROR:
Errors that prevent an operation from completing.

Logging is configured in main.py and writes to the console
and pipeline.log.

## 8. Feature Engineering

The pipeline creates:

- Hour
- Day of week
- Day name
- Weekend indicator
- Cyclical hour encoding
- Rain indicator
- Snow indicator
- Encoded weather categories
- Encoded holiday categories
- Scaled temperature
- Scaled rainfall
- Congestion category

## 9. Visualizations

The project generates:

1. Average traffic volume by hour
2. Weekday versus weekend traffic
3. Average traffic by weather
4. Traffic volume distribution

## 10. Reproducibility

The pipeline can be executed using the original dataset
and the documented dependencies.

All cleaning and feature-engineering steps are implemented
programmatically, and output files are generated automatically.
