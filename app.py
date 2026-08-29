"""
Road Accident Analysis Portal
=============================
Multi-page Streamlit application for exploring the UK road accident
dataset, viewing analytical dashboards, and predicting accident severity
using a trained Random Forest model.

Run:
    streamlit run app.py
"""
import os

import streamlit as st

# Must be the first Streamlit call
st.set_page_config(
    page_title="Road Accident Analytics Portal",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

from utils.styles import inject_custom_css  # noqa: E402
from utils.data_loader import load_data  # noqa: E402


def _render_sidebar():
    """Render a clean, professional sidebar for navigation."""
    # Brand
    st.sidebar.markdown(
        """
        <div class="sidebar-brand">
            <div class="brand-mark">🚗</div>
            <div class="brand-title">RoadSense</div>
            <div class="brand-sub">Accident Analytics Portal</div>
        </div>
        <div class="sidebar-divider"></div>
        """,
        unsafe_allow_html=True,
    )

# Navigation labels (plain text, no icons)
    pages = {
        "Home Dashboard": "home_dashboard.py",
        "Dataset Overview": "dataset_overview.py",
        "Interactive Analytics": "interactive_analytics.py",
        "Severity Prediction": "severity_prediction.py",
        "Model Performance": "model_performance.py",
        "Data Management": "data_management.py",
        "Generate Report": "report_generation.py",
    }

    st.sidebar.markdown(
        '<div class="sidebar-label">MAIN MENU</div>',
        unsafe_allow_html=True,
    )

    # Track the active page across reruns
    if "nav_selection" not in st.session_state:
        st.session_state.nav_selection = "Home Dashboard"

    # Render navigation as plain buttons (no radio circles)
    for label, module in pages.items():
        active = st.session_state.nav_selection == label
        if st.sidebar.button(
            label,
            key=f"nav_{label}",
            use_container_width=True,
            type="primary" if active else "secondary",
        ):
            st.session_state.nav_selection = label

    return st.session_state.nav_selection, pages


def main():
    inject_custom_css()

    selection, pages = _render_sidebar()

    # Load the active dataset
    df = load_data()

    # ------------------------------------------------------------------
    # Render selected page
    # ------------------------------------------------------------------
    page_module = pages[selection]
    page_fn = getattr(__import__(f"views.{page_module[:-3]}", fromlist=["run"]), "run")
    page_fn(df)


if __name__ == "__main__":
    main()
