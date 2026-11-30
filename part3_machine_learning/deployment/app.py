import logging
from pathlib import Path
import joblib
from fastapi import FastAPI
from pydantic import BaseModel
logger=logging.getLogger(__name__)
app=FastAPI(title="Smart City Traffic Prediction API")
MODEL=joblib.load(Path(__file__).resolve().parents[1]/"models/random_forest_regressor.joblib")
class TrafficInput(BaseModel):
    hour:int; day_of_week:int; is_weekend:int; hour_sin:float; hour_cos:float
    dow_sin:float; dow_cos:float; temp:float; rain_1h:float; snow_1h:float
    clouds_all:float; is_clear:int; is_low_visibility:int; is_holiday:int; is_severe_weather:int
@app.post("/predict")
def predict(p:TrafficInput):
    x=[[p.hour,p.day_of_week,p.is_weekend,p.hour_sin,p.hour_cos,p.dow_sin,p.dow_cos,p.temp,
        p.rain_1h,p.snow_1h,p.clouds_all,p.is_clear,p.is_low_visibility,p.is_holiday,p.is_severe_weather]]
    pred=float(MODEL.predict(x)[0])
    logger.info("Prediction generated: %.2f",pred)
    return {"predicted_traffic_volume":pred}
