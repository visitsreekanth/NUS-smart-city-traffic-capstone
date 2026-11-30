import logging
logger=logging.getLogger(__name__)
def recommend(df,day_type="Weekday",top_n=3):
    x=df.copy()
    x["day_type"]=x.date_time.dt.dayofweek.map(lambda d:"Weekend" if d>=5 else "Weekday")
    x["hour"]=x.date_time.dt.hour
    result=x[x.day_type==day_type].groupby("hour").traffic_volume.mean().sort_values().head(top_n)
    logger.info("Generated %d recommendations",len(result))
    return result
