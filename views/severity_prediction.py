"""
AI Accident Severity Prediction page.
Interactive form using the trained Random Forest model.
"""
import pandas as pd
import streamlit as st

from utils.model_loader import load_model_artifacts, load_feature_importance, predict_severity
from utils.styles import (
    SEVERITY_COLORS,
    page_header,
    section_title,
    probability_bar,
)


def _build_form(df):
    """Build a simplified input form using only the main features."""
    def options(col):
        return sorted(df[col].dropna().unique().tolist())

    st.markdown("### 🧾 Accident Details")
    c1, c2 = st.columns(2)

    with c1:
        day_of_week = st.selectbox("Day of Week", options("Day_of_Week"))
        time_of_day = st.selectbox("Time of Day", options("Time_of_Day"))
        road_type = st.selectbox("Road Type", options("Road_Type"))
        road_surface = st.selectbox("Road Surface Conditions", options("Road_Surface_Conditions"))

    with c2:
        weather = st.selectbox("Weather Conditions", options("Weather_Conditions"))
        urban_rural = st.selectbox("Urban / Rural", options("Urban_or_Rural_Area"))
        vehicle_type = st.selectbox("Vehicle Type", options("Vehicle_Type"))
        speed_limit = st.slider("Speed Limit (mph)", 10, 70, 30, step=5)

    hour = st.slider("Hour of Day", 0, 23, 12, step=1)

    # --------------------------------------------------------------
    # Derive the remaining model features from the main inputs so the
    # model receives all of its expected columns.
    # --------------------------------------------------------------
    if "Month" in df.columns:
        # Default to the most common month in the data
        month = df["Month"].value_counts().idxmax()
    else:
        month = "January"

    if "Number_of_Vehicles" in df.columns:
        num_vehicles = int(df["Number_of_Vehicles"].median())
    else:
        num_vehicles = 2

    if "Junction_Control" in df.columns:
        junction_control = df["Junction_Control"].value_counts().idxmax()
    else:
        junction_control = "Data missing or out of range"

    if "Junction_Detail" in df.columns:
        junction_detail = df["Junction_Detail"].value_counts().idxmax()
    else:
        junction_detail = "Not at junction or within 20 metres"

    if "Light_Conditions" in df.columns:
        light_conditions = df["Light_Conditions"].value_counts().idxmax()
    else:
        light_conditions = "Daylight"

    return {
        "Day_of_Week": day_of_week,
        "Junction_Control": junction_control,
        "Junction_Detail": junction_detail,
        "Light_Conditions": light_conditions,
        "Number_of_Vehicles": int(num_vehicles),
        "Road_Surface_Conditions": road_surface,
        "Road_Type": road_type,
        "Speed_limit": int(speed_limit),
        "Urban_or_Rural_Area": urban_rural,
        "Weather_Conditions": weather,
        "Vehicle_Type": vehicle_type,
        "Month": month,
        "Hour": int(hour),
        "Time_of_Day": time_of_day,
    }


def run(df):
    page_header(
        "🤖 Accident Severity Prediction",
        "Predict the likely severity of an accident using the trained Random Forest model.",
    )

    # Load model artifacts and feature importance
    try:
        artifacts = load_model_artifacts()
    except Exception as exc:
        st.error(f"Model artifacts could not be loaded: {exc}")
        st.info("Run `python models/train_model.py` to generate the model first.")
        return

    feature_importance = load_feature_importance()

    # ------------------------------------------------------------------
    # Layout: form on left, results on right
    # ------------------------------------------------------------------
    left, right = st.columns([3, 2])

    with left:
        with st.container():
            features = _build_form(df)

            st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
            predict_clicked = st.button("🔮 Predict Accident Severity", width="stretch")

    if predict_clicked:
        with right:
            result = predict_severity(features)
            pred = result["prediction"]
            conf = result["confidence"]
            color = SEVERITY_COLORS.get(pred, "#2563EB")

            st.markdown(
                f"""
                <div class="pred-box">
                    <div class="small">Predicted Accident Severity</div>
                    <div class="big">{pred}</div>
                    <div class="conf">Confidence: {conf*100:.1f}%</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
            section_title("Prediction Probabilities")
            for cls, prob in result["probabilities"].items():
                probability_bar(cls, prob, SEVERITY_COLORS.get(cls, "#2563EB"))

            # ------------------------------------------------------------------
            # Explanation
            # ------------------------------------------------------------------
            st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
            section_title("Why this prediction?")
            top_features = feature_importance.head(3)["Feature"].tolist()
            explanation = (
                f"This accident is predicted as <b>{pred}</b> because it occurred on a "
                f"<b>{features['Day_of_Week']}</b> during <b>{features['Time_of_Day']}</b>, "
                f"on a <b>{features['Road_Type']}</b> with <b>{features['Road_Surface_Conditions']}</b> "
                f"surface and a <b>{features['Speed_limit']} mph</b> speed limit."
            )
            st.markdown(
                f'<div class="insight-card">{explanation}</div>',
                unsafe_allow_html=True,
            )
            st.caption(
                f"Driving factors: {', '.join(top_features)}"
            )

    # ------------------------------------------------------------------
    # Feature importance (always visible)
    # ------------------------------------------------------------------
    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
    section_title("Top Features Used by the Model")
    if not feature_importance.empty:
        top = feature_importance.head(10).sort_values("Importance")
        st.bar_chart(
            top.set_index("Feature")["Importance"],
            width="stretch",
        )
    else:
        st.info("Feature importance not available.")
