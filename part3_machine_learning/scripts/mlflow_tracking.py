import logging
logger=logging.getLogger(__name__)
try:
    import mlflow
except ImportError:
    mlflow=None
def main():
    if mlflow is None:
        logger.error("MLflow is not installed. Install it with: pip install mlflow")
        return
    mlflow.set_experiment("smart-city-traffic")
    with mlflow.start_run(run_name="traffic-models"):
        mlflow.log_param("classification_model","random_forest")
        mlflow.log_param("regression_model","random_forest_regressor")
        logger.info("MLflow experiment run recorded")
if __name__=="__main__":
    logging.basicConfig(level=logging.INFO,format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    main()
