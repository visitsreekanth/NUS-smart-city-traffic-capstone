
import logging
from pathlib import Path

import joblib
import numpy as np
import streamlit as st

# --------------------------------------------------
# Application configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Smart City Traffic Prediction",
    page_icon="🚦",
    layout="wide"
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CONGESTION_THRESHOLD = 5500

# --------------------------------------------------
# Load trained Random Forest model
# --------------------------------------------------

@st.cache_resource
def load_model():
    model_path = (
        Path(__file__).resolve().parents[1]
        / "models"
        / "random_forest_regressor.joblib"
    )

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model file not found: {model_path}"
        )

    return joblib.load(model_path)


try:
    model = load_model()
except Exception as error:
    st.error(f"Unable to load the prediction model: {error}")
    st.stop()

# --------------------------------------------------
# Dashboard heading
# --------------------------------------------------

st.title("🚦 Smart City Traffic Prediction")
st.write(
    "Predict traffic volume using weather conditions "
    "and time-related information."
)

st.divider()

# --------------------------------------------------
# Input form
# --------------------------------------------------

st.subheader("Enter Traffic and Weather Conditions")

with st.form("traffic_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Time Information")

        hour = st.slider(
            "Hour of the day",
            min_value=0,
            max_value=23,
            value=8
        )

        day_name = st.selectbox(
            "Day of the week",
            [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday",
                "Sunday"
            ]
        )

        is_holiday = st.checkbox("Is it a public holiday?")

    with col2:
        st.markdown("### Weather Information")

        temp = st.number_input(
            "Temperature (Kelvin)",
            min_value=250.0,
            max_value=330.0,
            value=288.28,
            step=0.1
        )

        rain_1h = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.1
        )

        snow_1h = st.number_input(
            "Snowfall",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.1
        )

        clouds_all = st.slider(
            "Cloud coverage (%)",
            min_value=0,
            max_value=100,
            value=40
        )

    st.markdown("### Additional Weather Indicators")

    weather_col1, weather_col2, weather_col3 = st.columns(3)

    with weather_col1:
        is_clear = st.checkbox("Clear weather", value=True)

    with weather_col2:
        is_low_visibility = st.checkbox("Low visibility")

    with weather_col3:
        is_severe_weather = st.checkbox("Severe weather")

    predict_button = st.form_submit_button(
        "🔍 Predict Traffic",
        use_container_width=True
    )

# --------------------------------------------------
# Prediction
# --------------------------------------------------

if predict_button:

    day_of_week = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday",
        "Sunday"
    ].index(day_name)

    is_weekend = int(day_of_week >= 5)

    # Cyclical time features
    hour_sin = np.sin(2 * np.pi * hour / 24)
    hour_cos = np.cos(2 * np.pi * hour / 24)

    dow_sin = np.sin(2 * np.pi * day_of_week / 7)
    dow_cos = np.cos(2 * np.pi * day_of_week / 7)

    # Keep the feature order consistent with model training
    input_data = [[
        hour,
        day_of_week,
        is_weekend,
        hour_sin,
        hour_cos,
        dow_sin,
        dow_cos,
        temp,
        rain_1h,
        snow_1h,
        clouds_all,
        int(is_clear),
        int(is_low_visibility),
        int(is_holiday),
        int(is_severe_weather)
    ]]

    try:
        prediction = float(model.predict(input_data)[0])

        logger.info(
            "Traffic prediction generated: %.2f",
            prediction
        )

        st.divider()
        st.subheader("Traffic Prediction Results")

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.metric(
                "Predicted Traffic Volume",
                f"{prediction:,.0f} vehicles"
            )

        with result_col2:
            if prediction > CONGESTION_THRESHOLD:
                st.metric("Traffic Status", "Congestion")
                st.warning(
                    "⚠️ High traffic congestion is predicted."
                )
            else:
                st.metric("Traffic Status", "Normal")
                st.success(
                    "✅ Traffic is predicted to be within "
                    "the normal range."
                )

        st.caption(
            f"Congestion threshold: "
            f"{CONGESTION_THRESHOLD:,} vehicles"
        )

    except Exception as error:
        logger.exception("Prediction failed")
        st.error(f"Prediction failed: {error}")

st.divider()

st.caption(
    "Smart City Traffic Analytics | NUS Capstone Project"
)
