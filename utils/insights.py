"""
Automatic insight generation utilities.
All insights are derived dynamically from the dataframe.
"""
import pandas as pd


def _mode(df: pd.DataFrame, col: str):
    """Return the most frequent value of a column (safe)."""
    if col not in df.columns or df[col].dropna().empty:
        return "N/A"
    return df[col].value_counts().idxmax()


def generate_insights(df: pd.DataFrame) -> list:
    """
    Build a list of (text, icon) insight cards automatically from the data.
    """
    insights = []
    insights.append(("📈", f"Most accidents occur during <b>{_mode(df, 'Time_of_Day')}</b>."))
    insights.append((
        "📍",
        f"The most dangerous district is <b>{_mode(df, 'Local_Authority_(District)')}</b>.",
    ))
    insights.append(("🚗", f"The most common vehicle involved is <b>{_mode(df, 'Vehicle_Type')}</b>."))
    insights.append(("🛣️", f"Most accidents occur on <b>{_mode(df, 'Road_Type')}</b> roads."))
    insights.append(("🌦️", f"Most accidents happen during <b>{_mode(df, 'Weather_Conditions')}</b> weather."))
    insights.append(("📅", f"Highest accident month is <b>{_mode(df, 'Month')}</b>."))
    insights.append(("📆", f"Highest accident weekday is <b>{_mode(df, 'Day_of_Week')}</b>."))
    insights.append(("⏰", f"Highest accident time is <b>{_mode(df, 'Time_of_Day')}</b>."))

    # Highest casualties by district
    if "Number_of_Casualties" in df.columns and "Local_Authority_(District)" in df.columns:
        top_cas = (
            df.groupby("Local_Authority_(District)")["Number_of_Casualties"]
            .sum()
            .idxmax()
        )
        insights.append(("🩹", f"Highest casualties occurred in <b>{top_cas}</b>."))

    return insights


def compute_kpis(df: pd.DataFrame) -> dict:
    """Compute all dashboard KPIs dynamically from the dataframe."""
    total = int(len(df))

    def count(cond):
        return int(cond.sum())

    def mode(col):
        return _mode(df, col)

    kpis = {
        "total_accidents": total,
        "total_casualties": int(df["Number_of_Casualties"].sum()),
        "fatal": count(df["Accident_Severity"] == "Fatal"),
        "serious": count(df["Accident_Severity"] == "Serious"),
        "slight": count(df["Accident_Severity"] == "Slight"),
        "peak_month": mode("Month"),
        "peak_day": mode("Day_of_Week"),
        "peak_time": mode("Time_of_Day"),
        "dangerous_district": mode("Local_Authority_(District)"),
        "common_weather": mode("Weather_Conditions"),
        "common_road": mode("Road_Type"),
        "common_vehicle": mode("Vehicle_Type"),
        "avg_speed": round(float(df["Speed_limit"].mean()), 1),
    }

    # Urban vs Rural percentage
    if "Urban_or_Rural_Area" in df.columns:
        urban = count(df["Urban_or_Rural_Area"] == "Urban")
        kpis["urban_pct"] = round(urban / total * 100, 1) if total else 0
        kpis["rural_pct"] = round(100 - kpis["urban_pct"], 1)
    else:
        kpis["urban_pct"] = 0
        kpis["rural_pct"] = 0

    return kpis
