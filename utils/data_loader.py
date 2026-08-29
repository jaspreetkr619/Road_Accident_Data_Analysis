"""
Data loading utilities with caching.
Loads the cleaned road accident dataset once and caches it.
Supports data upload, append and reset via session state so that all
KPIs, insights and visuals update dynamically.
"""
import os

import pandas as pd
import streamlit as st


@st.cache_data(show_spinner="Loading road accident dataset...")
def _load_cached(path: str) -> pd.DataFrame:
    """Read CSV and perform light type normalization."""
    df = pd.read_csv(path)

    # Normalize severity label typo present in raw data
    df["Accident_Severity"] = df["Accident_Severity"].replace({"Fetal": "Fatal"})

    # Ensure date column is datetime if present
    if "Accident Date" in df.columns:
        try:
            df["Accident Date"] = pd.to_datetime(df["Accident Date"])
        except Exception:
            pass

    return df


def _normalize(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize a user-provided dataframe to match expected schema."""
    df = df.copy()
    if "Accident_Severity" in df.columns:
        df["Accident_Severity"] = df["Accident_Severity"].replace({"Fetal": "Fatal"})
    if "Accident Date" in df.columns:
        try:
            df["Accident Date"] = pd.to_datetime(df["Accident Date"])
        except Exception:
            pass
    return df


def _expected_columns() -> list:
    """Return the expected columns of the cleaned dataset."""
    return [
        "Accident Date", "Day_of_Week", "Junction_Control", "Junction_Detail",
        "Accident_Severity", "Latitude", "Light_Conditions",
        "Local_Authority_(District)", "Longitude", "Number_of_Casualties",
        "Number_of_Vehicles", "Police_Force", "Road_Surface_Conditions",
        "Road_Type", "Speed_limit", "Time", "Urban_or_Rural_Area",
        "Weather_Conditions", "Vehicle_Type", "Month", "Hour",
        "Time_of_Day", "Weekend", "High_Speed_Zone",
    ]


def load_data() -> pd.DataFrame:
    """Load the dataset, honouring any user-uploaded/append session state."""
    # If the user has already built a custom dataframe this session, return it.
    if "app_df" in st.session_state and isinstance(st.session_state.app_df, pd.DataFrame):
        return st.session_state.app_df

    # Otherwise load the default cached dataset.
    path = os.path.join("data", "processed", "road_accident_cleaned.csv")
    if not os.path.exists(path):
        st.error(f"Dataset not found at {path}. Please check the file location.")
        return pd.DataFrame()
    df = _load_cached(path)
    st.session_state.app_df = df
    return df


def reset_data():
    """Clear any user-loaded data and reload the default dataset."""
    if "app_df" in st.session_state:
        st.session_state.app_df = None
    _load_cached.clear()


def upload_data(uploaded_file) -> pd.DataFrame:
    """Load a user-uploaded CSV/Excel into session state (replaces current)."""
    if uploaded_file is None:
        return load_data()
    try:
        if uploaded_file.name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)
        else:
            df = pd.read_csv(uploaded_file)
        df = _normalize(df)
        st.session_state.app_df = df
        return df
    except Exception as exc:
        st.warning(f"Could not parse the uploaded file: {exc}")
        return load_data()


def append_data(uploaded_file) -> pd.DataFrame:
    """Append rows from a user-uploaded file to the current dataset."""
    current = load_data()
    if uploaded_file is None:
        return current
    try:
        if uploaded_file.name.endswith((".xlsx", ".xls")):
            new = pd.read_excel(uploaded_file)
        else:
            new = pd.read_csv(uploaded_file)
        new = _normalize(new)

        # Align columns: append only common columns, fill missing with NaN
        common = list(current.columns.intersection(new.columns))
        if not common:
            st.warning("Uploaded file has no overlapping columns with the dataset.")
            return current
        new = new[common]
        combined = pd.concat([current, new], ignore_index=True, sort=False)
        st.session_state.app_df = combined
        return combined
    except Exception as exc:
        st.warning(f"Could not append the uploaded file: {exc}")
        return current


def insert_record(record: dict) -> pd.DataFrame:
    """Insert a single new record (dict) into the current dataset."""
    current = load_data()
    try:
        new = pd.DataFrame([record])
        # Cast numeric columns to the correct types
        for col in ["Latitude", "Longitude"]:
            if col in new.columns:
                new[col] = pd.to_numeric(new[col], errors="coerce")
        for col in ["Number_of_Casualties", "Number_of_Vehicles", "Speed_limit", "Hour"]:
            if col in new.columns:
                new[col] = pd.to_numeric(new[col], errors="coerce").astype("Int64")
        new = _normalize(new)

        # Align columns to the current dataset
        common = list(current.columns.intersection(new.columns))
        missing = list(set(current.columns) - set(new.columns))
        for col in missing:
            new[col] = pd.NA
        new = new[current.columns]

        combined = pd.concat([current, new], ignore_index=True, sort=False)
        st.session_state.app_df = combined
        return combined
    except Exception as exc:
        st.warning(f"Could not insert the record: {exc}")
        return current


def get_feature_columns() -> list:
    """Return the ordered list of model feature columns (matches training)."""
    return [
        "Day_of_Week",
        "Junction_Control",
        "Junction_Detail",
        "Light_Conditions",
        "Number_of_Vehicles",
        "Road_Surface_Conditions",
        "Road_Type",
        "Speed_limit",
        "Urban_or_Rural_Area",
        "Weather_Conditions",
        "Vehicle_Type",
        "Month",
        "Hour",
        "Time_of_Day",
    ]
