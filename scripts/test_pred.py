import warnings
warnings.filterwarnings("ignore")

from utils.data_loader import load_data, get_feature_columns
from utils.insights import compute_kpis, generate_insights
from utils.model_loader import load_model_artifacts, predict_severity

out = []

df = load_data()
out.append("Loaded %s" % (df.shape,))
out.append("Features %d" % len(get_feature_columns()))

kp = compute_kpis(df)
out.append("KPI total %s" % kp["total_accidents"])
out.append("Insights %d" % len(generate_insights(df)))

art = load_model_artifacts()
out.append("Model classes: %s" % list(art["severity_encoder"].classes_))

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
out.append("PRED: %s conf=%.3f probs=%s" % (r["prediction"], r["confidence"], r["probabilities"]))

with open("scripts/test_pred_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out))
