"""
Home Dashboard page.
Displays dynamic KPI cards and a dataset snapshot.
"""
import streamlit as st

from utils.insights import compute_kpis
from utils.styles import (
    DANGER,
    PRIMARY,
    WARNING,
    SUCCESS,
    kpi_card,
    section_title,
    page_header,
)


def run(df):
    """Render the executive home dashboard with live KPI cards."""
    page_header(
        "🏠 Home Dashboard",
        "A consolidated executive overview of UK road accident statistics.",
    )

    kpis = compute_kpis(df)

    # ------------------------------------------------------------------
    # Primary KPI cards (row 1)
    # ------------------------------------------------------------------
    section_title("Key Performance Indicators")
    c1, c2, c3, c4 = st.columns(4)
    kpi_card("Total Accidents", f"{kpis['total_accidents']:,}", "All recorded incidents", "🚧", PRIMARY, c1)
    kpi_card("Total Casualties", f"{kpis['total_casualties']:,}", "People affected", "🩹", "#0EA5E9", c2)
    kpi_card("Fatal Accidents", f"{kpis['fatal']:,}", f"{kpis['fatal']/kpis['total_accidents']*100:.1f}% of total", "⚠️", DANGER, c3)
    kpi_card("Serious Accidents", f"{kpis['serious']:,}", f"{kpis['serious']/kpis['total_accidents']*100:.1f}% of total", "🚨", WARNING, c4)

    # Row 2
    c5, c6, c7, c8 = st.columns(4)
    kpi_card("Slight Accidents", f"{kpis['slight']:,}", f"{kpis['slight']/kpis['total_accidents']*100:.1f}% of total", "🟢", SUCCESS, c5)
    kpi_card("Peak Month", kpis["peak_month"], "Highest accident month", "📅", PRIMARY, c6)
    kpi_card("Peak Day", kpis["peak_day"], "Highest accident weekday", "📆", "#0EA5E9", c7)
    kpi_card("Peak Time", kpis["peak_time"], "Most active period", "⏰", "#8B5CF6", c8)

    # Row 3
    c9, c10, c11, c12 = st.columns(4)
    kpi_card("Most Dangerous District", kpis["dangerous_district"], "Highest-risk area", "📍", DANGER, c9)
    kpi_card("Common Weather", kpis["common_weather"], "Most frequent condition", "🌦️", WARNING, c10)
    kpi_card("Common Road Type", kpis["common_road"], "Most involved road type", "🛣️", PRIMARY, c11)
    kpi_card("Common Vehicle", kpis["common_vehicle"], "Most involved vehicle", "🚗", "#0EA5E9", c12)

    # Row 4
    c13, c14, c15 = st.columns(3)
    kpi_card("Average Speed Limit", f"{kpis['avg_speed']} mph", "Mean of recorded limits", "🚦", "#8B5CF6", c13)
    kpi_card("Urban Accidents", f"{kpis['urban_pct']}%", "Share of urban accidents", "🏙️", PRIMARY, c14)
    kpi_card("Rural Accidents", f"{kpis['rural_pct']}%", "Share of rural accidents", "🌄", SUCCESS, c15)

    # ------------------------------------------------------------------
    # Recent Dataset Snapshot
    # ------------------------------------------------------------------
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    section_title("Recent Dataset Snapshot")
    st.markdown("<p style='color:#64748B;font-size:0.85rem'>First 8 rows of the cleaned dataset</p>", unsafe_allow_html=True)
    st.dataframe(df.head(8), width="stretch", hide_index=True)

    # ------------------------------------------------------------------
    # Footer note
    # ------------------------------------------------------------------
    st.markdown(
        "<p style='text-align:center;color:#94A3B8;font-size:0.75rem;margin-top:1.5rem'>"
        "All KPIs are computed live from the dataset. "
        "Switch datasets and these values update automatically.</p>",
        unsafe_allow_html=True,
    )
