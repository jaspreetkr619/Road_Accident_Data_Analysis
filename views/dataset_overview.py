"""
Dataset Overview page.
Shows dataset shape, types, missing values, statistics, searchable table.
"""
import numpy as np
import pandas as pd
import streamlit as st

from utils.styles import page_header, section_title, kpi_card, PRIMARY, DANGER


def run(df):
    page_header(
        "📊 Dataset Overview",
        "Explore the structure, quality and statistics of the road accident dataset.",
    )

    # ------------------------------------------------------------------
    # Dataset information KPI cards
    # ------------------------------------------------------------------
    section_title("Dataset Information")
    c1, c2, c3, c4 = st.columns(4)
    kpi_card("Rows", f"{df.shape[0]:,}", "Number of records", "📄", PRIMARY, c1)
    kpi_card("Columns", f"{df.shape[1]}", "Number of features", "🧮", "#0EA5E9", c2)
    kpi_card("Memory Usage", f"{df.memory_usage(deep=True).sum()/1e6:.1f} MB", "Approx. memory", "💾", "#8B5CF6", c3)
    kpi_card("Duplicate Records", f"{int(df.duplicated().sum()):,}", "Exact duplicates", "🔁", DANGER, c4)

    # ------------------------------------------------------------------
    # Data quality tabs
    # ------------------------------------------------------------------
    tab1, tab2, tab3, tab4 = st.tabs(
        ["📋 Missing Values", "🔍 Feature Types", "🔢 Numerical Features", "🏷️ Categorical Features"]
    )

    with tab1:
        with st.expander("View missing values per column", expanded=True):
            missing = pd.DataFrame(
                {
                    "Column": df.columns,
                    "Missing": df.isnull().sum().values,
                    "Missing %": (df.isnull().mean() * 100).map(lambda x: f"{x:.2f}%"),
                }
            )
            st.dataframe(missing, width="stretch", hide_index=True)
            st.info(f"There are **{int(df.isnull().sum().sum()):,}** missing values in total.")

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    with tab2:
        types = pd.DataFrame(
            {
                "Column": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Non-Null": df.notnull().sum().values,
            }
        )
        st.dataframe(types, width="stretch", hide_index=True)

    with tab3:
        st.markdown("**Numerical Features**")
        st.write(", ".join(numeric_cols))
        st.dataframe(df[numeric_cols].describe().T, width="stretch")

    with tab4:
        st.markdown("**Categorical Features**")
        st.write(", ".join(categorical_cols))
        st.dataframe(
            df[categorical_cols].nunique().rename("Unique Values").to_frame(),
            width="stretch",
        )

    # ------------------------------------------------------------------
    # Dataframe preview with search
    # ------------------------------------------------------------------
    section_title("Data Preview")
    st.markdown(
        "<p style='color:#64748B;font-size:0.85rem'>Search, filter and sort the dataset interactively.</p>",
        unsafe_allow_html=True,
    )

    search = st.text_input("🔎 Search across all columns", "")
    if search:
        mask = df.astype(str).apply(
            lambda col: col.str.contains(search, case=False, na=False)
        ).any(axis=1)
        preview = df[mask]
    else:
        preview = df

    st.dataframe(preview, width="stretch", hide_index=True)
    st.caption(f"Showing {len(preview):,} of {len(df):,} rows")

    # ------------------------------------------------------------------
    # Categorical distributions (clean, functional)
    # ------------------------------------------------------------------
    section_title("Categorical Distributions")
    st.markdown(
        "<p style='color:#64748B;font-size:0.85rem'>Top categories for the most important columns.</p>",
        unsafe_allow_html=True,
    )

    important_cols = [
        "Accident_Severity",
        "Day_of_Week",
        "Time_of_Day",
        "Urban_or_Rural_Area",
    ]

    # Two-column grid of value-count tables
    cols_grid = st.columns(2)
    for i, col in enumerate(important_cols):
        if col not in df.columns:
            continue
        with cols_grid[i % 2]:
            vc = df[col].value_counts().reset_index()
            vc.columns = [col, "Count"]
            vc["Share %"] = (vc["Count"] / len(df) * 100).round(1)
            st.markdown(f"**{col}**")
            st.dataframe(vc, hide_index=True, width="stretch")
            st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
