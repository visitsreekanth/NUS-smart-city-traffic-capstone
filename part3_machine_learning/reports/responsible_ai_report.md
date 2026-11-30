# Responsible and Sustainable AI Report

## Bias and fairness
The dataset represents a specific traffic corridor and historical observation period. It does not directly measure every road user, route, weather scenario or accident outcome. This creates coverage and sampling limitations.

The classification task uses a proxy accident-risk label because the assignment provides no accident dataset. The proxy combines high/severe congestion with severe or low-visibility weather. It demonstrates a machine-learning workflow but is not evidence of actual accident likelihood.

Errors may vary by hour, weekday/weekend and weather condition. Monitoring should therefore evaluate performance across meaningful traffic and weather segments rather than relying only on an overall metric.

## Governance
Before a mobility model is used operationally, model owners should document data provenance, target definitions, validation results, known limitations, model versions, monitoring thresholds and human approval responsibilities. The proxy target should not be used for safety-critical decisions without validated accident data.

## Sustainability
Model complexity should be proportionate to business value. Tree ensembles and neural networks can improve predictive performance but require additional compute and maintenance. Experiment tracking, model versioning and retraining should be used to avoid unnecessary repeated training and to support reproducibility.
