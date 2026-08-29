"""
Report Generation page.
Assembles a downloadable summary report of KPIs, insights and key
visualisations from the current dataset.
"""
import io

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from utils.insights import compute_kpis, generate_insights
from utils.model_loader import load_model_metrics
from utils.styles import page_header, section_title


def _kpi_text(kpis: dict) -> str:
    """Build a human-readable KPI summary block."""
    lines = [
        f"Total Accidents: {kpis['total_accidents']:,}",
        f"Total Casualties: {kpis['total_casualties']:,}",
        f"Fatal: {kpis['fatal']:,} | Serious: {kpis['serious']:,} | Slight: {kpis['slight']:,}",
        f"Peak Month: {kpis['peak_month']}",
        f"Peak Day: {kpis['peak_day']}",
        f"Peak Time: {kpis['peak_time']}",
        f"Dangerous District: {kpis['dangerous_district']}",
        f"Common Weather: {kpis['common_weather']}",
        f"Common Road: {kpis['common_road']}",
        f"Common Vehicle: {kpis['common_vehicle']}",
        f"Average Speed Limit: {kpis['avg_speed']} mph",
        f"Urban: {kpis['urban_pct']}% | Rural: {kpis['rural_pct']}%",
    ]
    return "\n".join(lines)


def _build_txt_report(df: pd.DataFrame) -> str:
    """Return a plain-text report string."""
    kpis = compute_kpis(df)
    insights = generate_insights(df)

    report = []
    report.append("=" * 60)
    report.append("ROAD ACCIDENT ANALYTICS REPORT")
    report.append("=" * 60)
    report.append(f"Generated rows      : {len(df):,}")
    report.append(f"Columns             : {df.shape[1]}")
    report.append("")
    report.append("--- KEY PERFORMANCE INDICATORS ---")
    report.append(_kpi_text(kpis))
    report.append("")
    report.append("--- QUICK INSIGHTS ---")
    for icon, text in insights:
        report.append(f"* {text}")
    report.append("")
    report.append("--- MODEL METRICS ---")
    metrics = load_model_metrics()
    if metrics:
        report.append(f"Random Forest Accuracy : {metrics.get('random_forest_accuracy', 0) * 100:.2f}%")
        report.append(f"Decision Tree Accuracy : {metrics.get('decision_tree_accuracy', 0) * 100:.2f}%")
    else:
        report.append("Model metrics not available. Run `python models/train_model.py`.")
    report.append("")
    report.append("=" * 60)
    return "\n".join(report)


def _build_chart_summary(df: pd.DataFrame):
    """Build a single figure combining several key charts."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    axes = axes.flatten()

    severity = df["Accident_Severity"].value_counts()
    axes[0].pie(
        severity.values, labels=severity.index, autopct="%1.1f%%",
        startangle=90, colors=["#DC2626", "#F59E0B", "#16A34A"],
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    axes[0].set_title("Accident Severity")

    urban = df["Urban_or_Rural_Area"].value_counts()
    axes[1].pie(
        urban.values, labels=urban.index, autopct="%1.1f%%",
        startangle=90, colors=["#2563EB", "#0EA5E9"],
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    axes[1].set_title("Urban vs Rural")

    order_tod = ["Morning", "Afternoon", "Evening", "Night"]
    tod = df["Time_of_Day"].value_counts().reindex(order_tod).fillna(0)
    axes[2].bar(tod.index, tod.values, color="#2563EB")
    axes[2].set_title("Time of Day")
    axes[2].set_ylabel("Accidents")

    weather = df["Weather_Conditions"].value_counts().head(6)
    axes[3].barh(weather.index, weather.values, color="#0EA5E9")
    axes[3].invert_yaxis()
    axes[3].set_title("Weather Conditions")
    axes[3].set_xlabel("Accidents")

    fig.suptitle("Road Accident Analytics Dashboard", fontsize=16, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    return fig


def run(df):
    """Render the report generation page."""
    page_header(
        "📄 Generate Report",
        "Create a downloadable, self-contained summary report of the analysis.",
    )

    # ------------------------------------------------------------------
    # Report configuration
    # ------------------------------------------------------------------
    section_title("Report Configuration")
    c1, c2 = st.columns(2)
    with c1:
        include_txt = st.checkbox("Include text summary (KPIs & insights)", value=True)
    with c2:
        include_charts = st.checkbox("Include key charts", value=True)

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # Live preview
    # ------------------------------------------------------------------
    section_title("Report Preview")
    report_text = _build_txt_report(df)
    st.code(report_text[:2000], language="text")
    st.caption(f"Full report is {len(report_text):,} characters.")

    # ------------------------------------------------------------------
    # Download actions
    # ------------------------------------------------------------------
    section_title("Download")
    col_dl, col_note = st.columns([1, 2])

    with col_dl:
        if include_txt:
            st.download_button(
                "⬇️ Download .txt Report",
                data=report_text,
                file_name="road_accident_report.txt",
                mime="text/plain",
                key="dl_txt",
            )

        if include_charts:
            buf = io.BytesIO()
            fig_all = _build_chart_summary(df)
            fig_all.savefig(buf, format="png", dpi=150, bbox_inches="tight")
            buf.seek(0)
            st.download_button(
                "⬇️ Download Charts (PNG)",
                data=buf,
                file_name="road_accident_charts.png",
                mime="image/png",
                key="dl_charts",
            )
            plt.close(fig_all)

    with col_note:
        st.markdown(
            """
            <div class="card">
            <b>About this report</b><br>
            The text report is always generated live from the current dataset and
            model metrics. The chart image bundles the most important visualizations
            into a single PNG for quick sharing.
            </div>
            """,
            unsafe_allow_html=True,
        )
