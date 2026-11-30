# Final Capstone Report – Intelligent Mobility Solution

## 1. Objective
The project progresses from descriptive traffic analytics to a reproducible Python pipeline and then to machine-learning and AI components for intelligent mobility decision support.

## 2. Supervised learning
A common engineered feature set includes time features, weather variables, holiday indicators and cyclical encodings. Classification uses the documented proxy accident-risk label. Regression predicts traffic volume. Results are stored in `reports/classification_results.csv` and `reports/regression_results.csv`.

## 3. Unsupervised learning
K-means groups traffic conditions using time, temperature, cloud and traffic-volume information. Association-rule mining identifies combinations of time/day/weather conditions associated with High or Severe traffic categories. Outputs are provided in the reports directory.

## 4. Deep learning
An MLP neural network is used for traffic-demand prediction. Its performance is recorded in `neural_network_results.csv`.

## 5. Explainability
Tree-model feature importance is provided as an interpretable baseline. The report should clearly distinguish this from SHAP/LIME explanations if a SHAP/LIME run is added later.

## 6. Advanced AI / MLOps
An MLflow integration script is included in `scripts/mlflow_tracking.py`. The supplied environment used to create this ZIP did not have the MLflow package installed, so native MLflow run artifacts are not claimed as completed in this archive.

## 7. Recommendation system
The recommendation component focuses on travel timing because the dataset represents one corridor. `recommendation_system/recommended_windows.csv` contains lower-traffic travel-window analysis.

## 8. Deployment and monitoring
`deployment/app.py` provides a FastAPI prediction mock-up. `monitoring/model_monitoring_status.csv` provides PASS/ALERT monitoring output.

## 9. Responsible AI
The proxy accident-risk label, corridor coverage, potential segment-level performance differences, governance and sustainability considerations are documented in `responsible_ai_report.md`.
