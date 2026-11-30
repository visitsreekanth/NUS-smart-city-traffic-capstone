# NUS SOC_AI, ML and Data Science – Capstone Project

## Smart City Traffic Analytics and Intelligent Mobility Solution

This repository contains the working deliverables for Parts 1–3 of the capstone using the Metro Interstate Traffic Volume dataset.

### Structure
- `part1_data_analytics/` – SQLite analysis, statistics/probability outputs, Power BI prepared data and figures.
- `part2_python/` – reproducible Python pipeline, feature engineering, visualisations, CLI application, logging and report.
- `part3_machine_learning/` – supervised/unsupervised models, neural network, explainability output, recommendation component, deployment mock-up and monitoring.

### Important modelling note
The assignment states that no accident dataset is provided. The classification workflow therefore uses the documented proxy accident-risk label based on congestion category and severe/low-visibility weather. This proxy must not be interpreted as actual accident prediction.

### Reproducibility
The raw dataset should be placed in the project data/input location before rerunning the Python pipeline. Generated CSVs, figures, trained models and reports are included where available.

### Power BI
`part1_data_analytics/powerbi/PowerBI_Prepared_Data.csv` contains the prepared data for the required dashboard. A `.pbix` file is not included because Power BI Desktop is required to create/save the native dashboard file.

### Git/GitHub
Git history is repository-specific and is not represented by a ZIP archive. The submission should be placed in the user's GitHub repository if the course requires incremental commits.
"# NUS-smart-city-traffic-capstone" 
