
# Metro Interstate Traffic Analytics
## Capstone Part 2 Report

## 1. Introduction

This project focuses on developing a reproducible traffic analytics
pipeline using the Metro Interstate Traffic Volume dataset.

The main objective is to clean real-world traffic data, create
analytical features, explore traffic patterns through visualization,
and develop a command-line application for querying traffic data.

## 2. Dataset

The dataset contains traffic volume observations along with weather
information and timestamps.

The original dataset contains 48,204 records and 9 columns.

The variables include temperature, rainfall, snowfall, cloud coverage,
weather conditions, date/time, holidays, and traffic volume.

## 3. Data Cleaning

The data-cleaning stage validates the required columns and standardizes
categorical variables.

Missing holiday values are represented as "none".

Timestamp values are parsed into datetime format. Invalid timestamps
are removed.

Duplicate records are identified and removed.

Numeric columns are validated. Missing numeric values are imputed
using the median.

Physically implausible values are checked in temperature, rainfall,
snowfall, cloud coverage, and traffic volume.

The cleaning process uses logging to document important changes.

## 4. Feature Engineering

Time-based features are created, including hour, day of week,
day name, and weekend indicator.

Cyclical hour encoding uses sine and cosine transformations to
represent the circular nature of time.

Weather indicators identify rainy and snowy observations.

Categorical weather and holiday variables are encoded numerically.

Temperature and rainfall are normalized using Min-Max scaling.

Traffic volume is divided into low, medium, and high categories
using data distribution terciles.

## 5. Visualizations

Four visualizations are created:

- Average traffic volume by hour
- Weekday versus weekend traffic
- Average traffic volume by weather
- Traffic volume distribution

These visualizations help identify traffic patterns and compare
traffic volume across different time and weather conditions.

## 6. Findings

Complete this section after examining the generated figures.

Discuss:
- Peak traffic hours
- Low-traffic hours
- Weekday and weekend differences
- Weather-related traffic patterns
- Distribution of traffic volume

The results are descriptive and should not be interpreted as
proof of causal relationships.

## 7. Mini Analytics Application

The command-line application provides four queries:

- Dataset summary
- Hourly traffic
- Date-specific traffic
- Highest traffic records

This allows users to obtain insights without manually
performing analysis in a notebook.

## 8. Conclusion

The project demonstrates a reproducible data analytics workflow
using Python.

The pipeline integrates data validation, cleaning, feature engineering,
visualization, logging, and command-line querying.

The project also demonstrates the importance of maintaining
traceable processing steps and documenting reproducibility.
