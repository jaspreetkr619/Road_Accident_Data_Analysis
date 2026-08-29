"""
About Project page.
Project objective, workflow, dataset info, technologies, future scope,
limitations and developer information.
"""
import streamlit as st

from utils.styles import page_header, section_title


def _chip(text):
    st.markdown(f'<span class="info-chip">{text}</span>', unsafe_allow_html=True)


def run(df):
    page_header(
        "ℹ About Project",
        "Road Accident Data Analysis using Machine Learning.",
    )

    # ------------------------------------------------------------------
    # Objective
    # ------------------------------------------------------------------
    section_title("Project Objective")
    st.markdown(
        """
        <div class="card">
        The goal of this project is to perform a comprehensive analysis of road accidents
        in the UK between <b>2021 and 2022</b> and to build a machine learning model that
        can predict the <b>severity</b> of an accident (Fatal, Serious or Slight) from
        contextual factors such as weather, road type, time, speed limit and vehicle type.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------------------
    # Workflow diagram
    # ------------------------------------------------------------------
    section_title("Workflow Diagram")
    steps = [
        ("📥", "Data Collection", "Raw road accident dataset (STATS19)"),
        ("🧹", "Data Preprocessing", "Clean, convert dates, engineer features"),
        ("🔍", "EDA", "Visualise patterns & distributions"),
        ("⚙️", "Feature Engineering", "Encode categorical variables"),
        ("🤖", "Model Building", "Random Forest & Decision Tree"),
        ("📊", "Evaluation", "Accuracy, confusion matrix, feature importance"),
        ("🚀", "Deployment", "Interactive Streamlit analytics portal"),
    ]
    cols = st.columns(len(steps))
    for col, (icon, title, desc) in zip(cols, steps):
        with col:
            st.markdown(
                f"""
                <div class="card" style="text-align:center;height:100%;">
                    <div style="font-size:1.8rem">{icon}</div>
                    <div style="font-weight:700;margin:0.3rem 0">{title}</div>
                    <div style="font-size:0.75rem;color:#64748B">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ------------------------------------------------------------------
    # Dataset information
    # ------------------------------------------------------------------
    section_title("Dataset Information")
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Records", f"{df.shape[0]:,}")
    c2.metric("Features", f"{df.shape[1]}")
    c3.metric("Time Period", "2021 – 2022")
    st.caption("Source: UK Department for Transport STATS19 road safety data.")

    # ------------------------------------------------------------------
    # Technologies used
    # ------------------------------------------------------------------
    section_title("Technologies Used")
    techs = [
        "Python", "Pandas", "NumPy", "Matplotlib", "Seaborn",
        "Scikit-learn", "Streamlit", "Random Forest", "Joblib",
    ]
    st.markdown("<div style='margin-bottom:0.5rem'>", unsafe_allow_html=True)
    for t in techs:
        _chip(t)
    st.markdown("</div>", unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # Future scope & limitations
    # ------------------------------------------------------------------
    section_title("Future Scope")
    st.markdown(
        """
        <div class="card">
        - Integrate real-time traffic and weather feeds for live risk scoring.
        - Deploy as a cloud web application with user authentication.
        - Add map-based visualisation of accident hotspots (geospatial analytics).
        - Expand the model to predict casualty counts and economic impact.
        - Incorporate deep learning and gradient boosting for higher accuracy.
        </div>
        """,
        unsafe_allow_html=True,
    )

    section_title("Limitations")
    st.markdown(
        """
        <div class="card">
        - The model predicts severity with ~79% accuracy; scope for improvement.
        - Imbalanced classes make fatal-accident prediction challenging.
        - Label encoding may imply artificial ordering for categorical features.
        - External factors (driver behaviour, vehicle condition) are not captured.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------------------
    # Developer information
    # ------------------------------------------------------------------
    section_title("Developer Information")
    st.markdown(
        """
        <div class="card">
        <b>Road Accident Analytics Portal</b> was developed as a college major project
        using Python and Streamlit. It demonstrates the full data science lifecycle —
        from data cleaning and exploratory analysis to machine learning and interactive
        dashboard deployment.
        <br><br>
        <b>Built with:</b> Streamlit • Pandas • Scikit-learn • Matplotlib • Seaborn
        </div>
        """,
        unsafe_allow_html=True,
    )
