"""
Charting utilities using matplotlib / seaborn with a modern, consistent look.
Every chart function returns a figure and can be downloaded as PNG.
"""
import io
import uuid

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from utils.styles import CHART_PALETTE, SEVERITY_COLORS, GRAY, DARK

# ---------------------------------------------------------------------------
# Global matplotlib styling
# ---------------------------------------------------------------------------
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#E2E8F0",
        "axes.linewidth": 1.0,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.labelcolor": DARK,
        "xtick.color": GRAY,
        "ytick.color": GRAY,
        "grid.color": "#EDF2F7",
        "grid.alpha": 0.7,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
    }
)

sns.set_style("whitegrid")


def _finalize(fig):
    """Apply consistent final style to a figure with tighter (smaller) layout."""
    fig.tight_layout()
    return fig


def _download_button(fig, filename, caption="Download chart as PNG"):
    """Provide a Streamlit download button for a matplotlib figure (unique key)."""
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
    buf.seek(0)
    st.download_button(
        label=f"⬇️ {caption}",
        data=buf,
        file_name=filename,
        mime="image/png",
        key=f"{filename}_{uuid.uuid4().hex[:8]}",
    )


def _bar_labels(ax, data, offset=0.5):
    """Place value labels on top of vertical bars."""
    for p, v in zip(ax.patches, data):
        ax.text(p.get_x() + p.get_width() / 2, v + offset, f"{v:,}", ha="center", fontsize=8)


def _chart_block(title, insight, recommendation, fig, filename):
    """Render a chart with download button plus insight/recommendation (~50% width)."""
    # Center the chart in a constrained column so it renders at ~50% of the
    # previous full-width size.
    center_col, _ = st.columns([1, 1], gap="large")
    with center_col:
        st.pyplot(fig, width="stretch")
        _download_button(fig, filename)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f"""
            <div class="insight-card" style="border-left-color:#2563EB;">
                <b>💡 Insight:</b> {insight}
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="insight-card" style="border-left-color:#0EA5E9;">
                <b>🎯 Recommendation:</b> {recommendation}
            </div>
            """,
            unsafe_allow_html=True,
        )
    plt.close(fig)


# ---------------------------------------------------------------------------
# Chart generators
# ---------------------------------------------------------------------------


def severity_distribution(df):
    counts = df["Accident_Severity"].value_counts()
    colors = [SEVERITY_COLORS["Fatal"], SEVERITY_COLORS["Serious"], SEVERITY_COLORS["Slight"]]
    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    wedges, _, autotexts = ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=colors,
        startangle=90,
        textprops={"fontsize": 9},
        wedgeprops={"edgecolor": "white", "linewidth": 2},
        explode=(0.03, 0.03, 0.03),
    )
    for at in autotexts:
        at.set_color("white")
        at.set_fontweight("bold")
    fig = _finalize(fig)
    insight = f"{counts.idxmax()} is the most common severity level ({counts.max()/len(df)*100:.1f}%)."
    recommendation = "Focus accident-prevention campaigns on reducing serious and fatal collisions."
    _chart_block("Accident Severity", insight, recommendation, fig, "severity_distribution.png")


def time_of_day(df):
    order = ["Morning", "Afternoon", "Evening", "Night"]
    data = df["Time_of_Day"].value_counts().reindex(order)
    fig, ax = plt.subplots(figsize=(5.5, 3.5))
    bars = sns.barplot(x=data.index, y=data.values, hue=data.index, palette=CHART_PALETTE, ax=ax, legend=False)
    _bar_labels(ax, data.values)
    ax.set_title("Accidents by Time of Day")
    ax.set_xlabel("Time of Day")
    ax.set_ylabel("Number of Accidents")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} has the highest number of accidents ({data.max():,})."
    recommendation = "Increase surveillance and speed enforcement during the peak time period."
    _chart_block("Time of Day", insight, recommendation, fig, "time_of_day.png")


def weather_conditions(df):
    data = df["Weather_Conditions"].value_counts().head(8)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=data.values, y=data.index, hue=data.index, palette="magma", ax=ax, legend=False)
    ax.set_title("Weather Conditions During Accidents")
    ax.set_xlabel("Number of Accidents")
    ax.set_ylabel("Weather Condition")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} is the most common weather during accidents ({data.max():,})."
    recommendation = "Issue weather-aware driving alerts during adverse conditions."
    _chart_block("Weather Conditions", insight, recommendation, fig, "weather_conditions.png")


def road_surface(df):
    data = df["Road_Surface_Conditions"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 3.5))
    sns.barplot(x=data.values, y=data.index, hue=data.index, palette="husl", ax=ax, legend=False)
    ax.set_title("Accidents by Road Surface Condition")
    ax.set_xlabel("Number of Accidents")
    ax.set_ylabel("Road Surface")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} road surfaces account for the most accidents ({data.max():,})."
    recommendation = "Improve drainage and road maintenance on high-accident surfaces."
    _chart_block("Road Surface", insight, recommendation, fig, "road_surface.png")


def road_type(df):
    data = df["Road_Type"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 3.5))
    sns.barplot(x=data.values, y=data.index, hue=data.index, palette="crest", ax=ax, legend=False)
    ax.set_title("Accidents by Road Type")
    ax.set_xlabel("Number of Accidents")
    ax.set_ylabel("Road Type")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} is the road type with the most accidents ({data.max():,})."
    recommendation = "Prioritize safety upgrades on this road type (lighting, signage, crossings)."
    _chart_block("Road Type", insight, recommendation, fig, "road_type.png")


def speed_limit(df):
    data = df["Speed_limit"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(5.5, 3.5))
    bars = sns.barplot(x=data.index.astype(str), y=data.values, hue=data.index.astype(str), palette="plasma", ax=ax, legend=False)
    _bar_labels(ax, data.values)
    ax.set_title("Accidents by Speed Limit")
    ax.set_xlabel("Speed Limit (mph)")
    ax.set_ylabel("Number of Accidents")
    fig = _finalize(fig)
    peak = data.idxmax()
    insight = f"{peak} mph is the most common speed limit in accidents ({data.max():,})."
    recommendation = f"Review speed limit enforcement around {peak} mph zones."
    _chart_block("Speed Limit", insight, recommendation, fig, "speed_limit.png")


def vehicle_type(df):
    data = df["Vehicle_Type"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=data.values, y=data.index, hue=data.index, palette="viridis", ax=ax, legend=False)
    ax.set_title("Top Vehicle Types in Accidents")
    ax.set_xlabel("Number of Accidents")
    ax.set_ylabel("Vehicle Type")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} is the vehicle most involved in accidents ({data.max():,})."
    recommendation = "Target safety messaging toward the most accident-prone vehicle category."
    _chart_block("Vehicle Type", insight, recommendation, fig, "vehicle_type.png")


def urban_rural(df):
    data = df["Urban_or_Rural_Area"].value_counts()
    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    colors = ["#2563EB", "#0EA5E9"]
    wedges, _, autotexts = ax.pie(
        data.values, labels=data.index, autopct="%1.1f%%",
        colors=colors, startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    for at in autotexts:
        at.set_color("white"); at.set_fontweight("bold")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} areas account for {data.max()/len(df)*100:.1f}% of accidents."
    recommendation = "Concentrate road-safety resources in the dominant area type."
    _chart_block("Urban vs Rural", insight, recommendation, fig, "urban_rural.png")


def monthly_trend(df):
    order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    data = df["Month"].value_counts().reindex(order).fillna(0)
    fig, ax = plt.subplots(figsize=(7, 3.5))
    sns.lineplot(x=data.index, y=data.values, marker="o", color="#2563EB", linewidth=2.5, ax=ax)
    ax.fill_between(range(len(data)), data.values, color="#BFDBFE", alpha=0.5)
    ax.set_title("Monthly Accident Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Accidents")
    ax.tick_params(axis="x", rotation=45)
    fig = _finalize(fig)
    peak = data.idxmax()
    insight = f"Accidents peak in {peak} ({data.max():,} accidents)."
    recommendation = "Plan seasonal awareness campaigns ahead of the peak month."
    _chart_block("Monthly Trend", insight, recommendation, fig, "monthly_trend.png")


def weekday_analysis(df):
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    data = df["Day_of_Week"].value_counts().reindex(order)
    fig, ax = plt.subplots(figsize=(6, 3.5))
    bars = sns.barplot(x=data.index, y=data.values, hue=data.index, palette="flare", ax=ax, legend=False)
    _bar_labels(ax, data.values)
    ax.set_title("Accidents by Day of Week")
    ax.set_xlabel("Day of Week")
    ax.set_ylabel("Number of Accidents")
    fig = _finalize(fig)
    peak = data.idxmax()
    insight = f"{peak} sees the most accidents ({data.max():,})."
    recommendation = f"Heighten enforcement and public awareness on {peak}."
    _chart_block("Weekday Analysis", insight, recommendation, fig, "weekday.png")


def light_conditions(df):
    data = df["Light_Conditions"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 3.5))
    sns.barplot(x=data.values, y=data.index, hue=data.index, palette="twilight", ax=ax, legend=False)
    ax.set_title("Accidents by Light Condition")
    ax.set_xlabel("Number of Accidents")
    ax.set_ylabel("Light Condition")
    fig = _finalize(fig)
    insight = f"Most accidents happen in {data.idxmax().lower()} ({data.max():,})."
    recommendation = "Improve street lighting and visibility infrastructure in high-risk periods."
    _chart_block("Light Conditions", insight, recommendation, fig, "light_conditions.png")


def junction_analysis(df):
    data = df["Junction_Detail"].value_counts().head(8)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=data.values, y=data.index, hue=data.index, palette="mako", ax=ax, legend=False)
    ax.set_title("Accidents by Junction Type")
    ax.set_xlabel("Number of Accidents")
    ax.set_ylabel("Junction Type")
    fig = _finalize(fig)
    insight = f"{data.idxmax()} junctions see the most accidents ({data.max():,})."
    recommendation = "Audit high-risk junctions for signal timing and sight-line improvements."
    _chart_block("Junction Analysis", insight, recommendation, fig, "junction.png")


def correlation_heatmap(df):
    cols = ["Latitude", "Longitude", "Speed_limit", "Number_of_Vehicles", "Number_of_Casualties"]
    numeric = df[cols].corr()
    fig, ax = plt.subplots(figsize=(5.5, 4))
    sns.heatmap(numeric, annot=True, fmt=".2f", cmap="coolwarm", ax=ax, linewidths=0.5, annot_kws={"size": 8})
    ax.set_title("Correlation Heatmap")
    fig = _finalize(fig)
    insight = "Correlations among numeric accident attributes are generally weak."
    recommendation = "Use categorical features and interactions for richer predictive signals."
    _chart_block("Correlation Heatmap", insight, recommendation, fig, "correlation_heatmap.png")


def severity_by_hour(df):
    pivot = df.groupby(["Hour", "Accident_Severity"]).size().unstack(fill_value=0)
    fig, ax = plt.subplots(figsize=(7, 3.5))
    pivot.plot(kind="bar", stacked=True, colormap="Set2", ax=ax)
    ax.set_title("Accident Severity by Hour")
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Number of Accidents")
    ax.legend(title="Severity", fontsize=8)
    ax.tick_params(axis="x", labelsize=8)
    fig = _finalize(fig)
    peak = pivot.sum(axis=1).idxmax()
    insight = f"Accident frequency is highest around {peak}:00."
    recommendation = "Deploy additional patrols during the highest-activity hours."
    _chart_block("Severity by Hour", insight, recommendation, fig, "severity_by_hour.png")


# Map of chart name -> function
CHARTS = {
    "Accident Severity": severity_distribution,
    "Time of Day": time_of_day,
    "Weather Conditions": weather_conditions,
    "Road Surface Conditions": road_surface,
    "Road Type": road_type,
    "Speed Limit": speed_limit,
    "Vehicle Type": vehicle_type,
    "Urban vs Rural": urban_rural,
    "Monthly Trend": monthly_trend,
    "Weekday Analysis": weekday_analysis,
    "Light Conditions": light_conditions,
    "Junction Analysis": junction_analysis,
    "Correlation Heatmap": correlation_heatmap,
    "Severity by Hour": severity_by_hour,
}
