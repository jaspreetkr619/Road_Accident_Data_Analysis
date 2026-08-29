"""
Interactive Analytics page.
An analytics portal with selectable charts and auto-generated insights.
"""
import streamlit as st

from utils.charts import CHARTS
from utils.styles import page_header, section_title


def run(df):
    page_header(
        "📈 Interactive Analytics",
        "Explore accident patterns with modern, colourful, downloadable visualizations.",
    )

    # ------------------------------------------------------------------
    # Chart selection
    # ------------------------------------------------------------------
    section_title("Select a Visualization")

    # Option to show all charts at once
    show_all = st.toggle(
        "Show all visualizations at once",
        value=False,
        help="Toggle to render every chart on the page instead of selecting one.",
    )

    if show_all:
        st.markdown(
            """
            <div class="card">
            <b>📊 All Visualizations</b><br>
            Every analysis view is rendered below. Scroll through to explore the
            full set of charts, insights and recommendations.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        for name, chart_fn in CHARTS.items():
            st.markdown(
                f"<h3 style='margin-top:1.2rem;'>{name}</h3>",
                unsafe_allow_html=True,
            )
            chart_fn(df)
            st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    else:
        chart_names = list(CHARTS.keys())
        selected = st.selectbox(
            "Choose an analysis view",
            chart_names,
            label_visibility="collapsed",
        )

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        # Render the selected chart with its insight & recommendation
        chart_fn = CHARTS[selected]
        chart_fn(df)
