"""
Data Management page.
Upload & append data, insert individual records, or reset the dataset used
across the whole app.
"""
import time

import pandas as pd
import streamlit as st

from utils.data_loader import (
    append_data,
    insert_record,
    reset_data,
)
from utils.styles import page_header, section_title, kpi_card, PRIMARY, SUCCESS, WARNING


def run(df):
    """Render the data management page."""
    page_header(
        "🗂️ Data Management",
        "Append data, insert records or restore the dataset powering every dashboard.",
    )

    # ------------------------------------------------------------------
    # Current dataset summary
    # ------------------------------------------------------------------
    section_title("Current Dataset")
    c1, c2, c3 = st.columns(3)
    kpi_card("Rows", f"{len(df):,}", "Total records", "📄", PRIMARY, c1)
    kpi_card("Columns", f"{df.shape[1]}", "Total features", "🧮", SUCCESS, c2)
    kpi_card("Memory", f"{df.memory_usage(deep=True).sum()/1e6:.1f} MB", "Approx. usage", "💾", WARNING, c3)

    st.markdown(
        """
        <div class="card">
        <b>How it works</b><br>
        Upload a CSV or Excel file to <b>append</b> new rows to the current
        dataset, or use the form below to <b>insert a single record</b> directly
        into the table. All KPIs, insights and visualisations across the
        application update automatically because they read from the same cached
        dataset in memory.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------------------
    # Append data (upload)
    # ------------------------------------------------------------------
    section_title("Append Data")
    st.markdown(
        "Upload a CSV or Excel file whose columns match the dataset to append its rows."
    )
    uploaded = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xlsx", "xls"])

    if uploaded is not None:
        if st.button("Append data", width="stretch"):
            with st.spinner("Appending rows..."):
                new_df = append_data(uploaded)
            st.success(f"Appended. Dataset now has {len(new_df):,} rows.")
            st.rerun()

    # ------------------------------------------------------------------
    # Insert a single record
    # ------------------------------------------------------------------
    section_title("Insert a Record")
    st.markdown(
        "Fill in the fields below to add a single accident record directly to the table."
    )

    with st.form("insert_record_form"):
        c1, c2 = st.columns(2)

        with c1:
            accident_date = st.date_input("Accident Date", value=pd.to_datetime("2021-01-01").date())
            day_of_week = st.selectbox(
                "Day of Week",
                ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            )
            junction_control = st.selectbox(
                "Junction Control",
                [
                    "Authorised person", "Auto traffic signal",
                    "Data missing or out of range", "Give way or uncontrolled",
                    "Not at junction or within 20 metres", "Stop sign",
                ],
            )
            junction_detail = st.selectbox(
                "Junction Detail",
                [
                    "Crossroads", "Mini-roundabout", "More than 4 arms (not roundabout)",
                    "Not at junction or within 20 metres", "Other junction",
                    "Private drive or entrance", "Roundabout", "Slip road",
                    "T or staggered junction",
                ],
            )
            accident_severity = st.selectbox(
                "Accident Severity", ["Slight", "Serious", "Fatal"]
            )
            latitude = st.number_input("Latitude", value=51.5, format="%.6f")
            light_conditions = st.selectbox(
                "Light Conditions",
                [
                    "Daylight", "Darkness - lights lit", "Darkness - lights unlit",
                    "Darkness - no lighting", "Darkness - lighting unknown",
                ],
            )
            local_authority = st.text_input("Local Authority (District)", value="Westminster")
            longitude = st.number_input("Longitude", value=-0.12, format="%.6f")
            num_casualties = st.number_input("Number of Casualties", min_value=1, max_value=48, value=1)
            num_vehicles = st.number_input("Number of Vehicles", min_value=1, max_value=32, value=1)

        with c2:
            police_force = st.selectbox(
                "Police Force",
                [
                    "Metropolitan Police", "West Midlands", "Greater Manchester",
                    "West Yorkshire", "Thames Valley", "Kent", "Hertfordshire",
                    "Essex", "Surrey", "Sussex", "Avon and Somerset",
                ],
            )
            road_surface = st.selectbox(
                "Road Surface Conditions",
                ["Dry", "Wet or damp", "Frost or ice", "Snow", "Flood over 3cm. deep"],
            )
            road_type = st.selectbox(
                "Road Type",
                ["Single carriageway", "Dual carriageway", "One way street", "Roundabout", "Slip road"],
            )
            speed_limit = st.selectbox("Speed Limit (mph)", [10, 15, 20, 30, 40, 50, 60, 70])
            accident_time = st.time_input("Time", value=pd.to_datetime("12:00").time())
            urban_rural = st.selectbox("Urban or Rural Area", ["Urban", "Rural"])
            weather = st.selectbox(
                "Weather Conditions",
                [
                    "Fine no high winds", "Fine + high winds", "Raining no high winds",
                    "Raining + high winds", "Snowing no high winds", "Snowing + high winds",
                    "Fog or mist", "Other",
                ],
            )
            vehicle_type = st.selectbox(
                "Vehicle Type",
                [
                    "Car", "Taxi/Private hire car", "Van / Goods 3.5 tonnes mgw or under",
                    "Bus or coach (17 or more pass seats)", "Minibus (8 - 16 passenger seats)",
                    "Motorcycle 125cc and under", "Motorcycle 50cc and under",
                    "Motorcycle over 125cc and up to 500cc", "Motorcycle over 500cc",
                    "Pedal cycle", "Agricultural vehicle", "Other vehicle",
                    "Goods 7.5 tonnes mgw and over", "Goods over 3.5t. and under 7.5t",
                    "Ridden horse",
                ],
            )
            month = st.selectbox(
                "Month",
                [
                    "January", "February", "March", "April", "May", "June",
                    "July", "August", "September", "October", "November", "December",
                ],
            )
            hour = st.number_input("Hour", min_value=0, max_value=23, value=12)
            time_of_day = st.selectbox("Time of Day", ["Morning", "Afternoon", "Evening", "Night"])
            weekend = st.selectbox("Weekend", ["Weekday", "Weekend"])
            high_speed_zone = st.selectbox("High Speed Zone", ["Low", "High"])

        submitted = st.form_submit_button("Insert Record", type="primary", use_container_width=True)

    if submitted:
        record = {
            "Accident Date": pd.to_datetime(accident_date),
            "Day_of_Week": day_of_week,
            "Junction_Control": junction_control,
            "Junction_Detail": junction_detail,
            "Accident_Severity": accident_severity,
            "Latitude": latitude,
            "Light_Conditions": light_conditions,
            "Local_Authority_(District)": local_authority,
            "Longitude": longitude,
            "Number_of_Casualties": num_casualties,
            "Number_of_Vehicles": num_vehicles,
            "Police_Force": police_force,
            "Road_Surface_Conditions": road_surface,
            "Road_Type": road_type,
            "Speed_limit": speed_limit,
            "Time": f"1900-01-01 {accident_time.strftime('%H:%M:%S')}",
            "Urban_or_Rural_Area": urban_rural,
            "Weather_Conditions": weather,
            "Vehicle_Type": vehicle_type,
            "Month": month,
            "Hour": int(hour),
            "Time_of_Day": time_of_day,
            "Weekend": weekend,
            "High_Speed_Zone": high_speed_zone,
        }

        with st.spinner("Inserting record..."):
            new_df = insert_record(record)

        # Persist the success message + inserted record so it survives the rerun
        st.session_state.insert_success_msg = (
            f"✅ Record added! Dataset now has {len(new_df):,} rows."
        )
        st.session_state.inserted_records = new_df.tail(5).copy()
        st.session_state.insert_success_time = time.time()

        st.toast("Record added", icon="✅")
        st.success(st.session_state.insert_success_msg)
        st.rerun()

    # ------------------------------------------------------------------
    # Persistent "Record added" success message (stays ~5 seconds)
    # ------------------------------------------------------------------
    if (
        st.session_state.get("insert_success_msg")
        and time.time() - st.session_state.get("insert_success_time", 0) < 5
    ):
        st.markdown(
            f"""
            <div class="card" style="border-left:4px solid #16A34A;
                background:linear-gradient(135deg,#F0FDF4,#DCFCE7);
                padding:0.9rem 1.2rem;">
                <span style="font-size:1.05rem;color:#166534;">
                    <b>{st.session_state.insert_success_msg}</b>
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Show the inserted record immediately below the form
        st.markdown(
            "<div style='height:0.4rem'></div>",
            unsafe_allow_html=True,
        )
        section_title("🆕 Just Inserted")
        st.dataframe(
            st.session_state.inserted_records,
            width="stretch",
            hide_index=True,
        )
    else:
        # Clear once the message window has passed
        st.session_state.pop("insert_success_msg", None)
        st.session_state.pop("inserted_records", None)
        st.session_state.pop("insert_success_time", None)

    # ------------------------------------------------------------------
    # Reset
    # ------------------------------------------------------------------
    section_title("Restore Default Dataset")
    st.markdown(
        "Reset all changes and reload the original cleaned road accident dataset."
    )
    if st.button("Reset to default dataset", width="stretch"):
        reset_data()
        st.success("Dataset reset to default.")
        st.rerun()

    # ------------------------------------------------------------------
    # Preview of current dataset
    # ------------------------------------------------------------------
    section_title("Current Dataset Preview")
    st.dataframe(df.tail(20).iloc[::-1], width="stretch", hide_index=True)
