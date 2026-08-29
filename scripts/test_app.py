import warnings
warnings.filterwarnings("ignore")

from utils.data_loader import load_data, get_feature_columns
from utils.insights import compute_kpis, generate_insights
from utils.model_loader import load_model_artifacts, predict_severity

df = load_data()
print("Loaded", df.shape)
print("Features", len(get_feature_columns()))

kp = compute_kpis(df)
print("KPI total", kp["total_accidents"])
print("Insights", len(generate_insights(df)))

art = load_model_artifacts()
print("Model classes:", list(art["severity_encoder"].classes_))

feats = {
    "Day_of_Week": "Monday",
    "Junction_Control": "Give way or uncontrolled",
    "Junction_Detail": "T or staggered junction",
    "Light_Conditions": "Daylight",
    "Number_of_Vehicles": 2,
    "Road_Surface_Conditions": "Dry",
    "Road_Type": "Single carriageway",
    "Speed_limit": 30,
    "Urban_or_Rural_Area": "Urban",
    "Weather_Conditions": "Fine no high winds",
    "Vehicle_Type": "Car",
    "Month": "January",
    "Hour": 12,
    "Time_of_Day": "Afternoon",
}
r = predict_severity(feats)
print("PRED:", r["prediction"], round(r["confidence"], 3), r["probabilities"])
print("ALL GOOD")
