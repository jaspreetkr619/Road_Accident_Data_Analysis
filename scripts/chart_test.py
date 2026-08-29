"""Direct chart validation without the Streamlit runtime."""
import warnings
warnings.filterwarnings("ignore")
import matplotlib
matplotlib.use("Agg")
import sys, io
sys.path.insert(0, ".")

import pandas as pd
import streamlit as st
import utils.charts as cm

from utils.data_loader import _load_cached

# No-op streamlit calls so chart functions run headless
st.pyplot = lambda *a, **k: None
st.download_button = lambda *a, **k: None

pd_df = _load_cached("data/processed/road_accident_cleaned.csv")

results = []
for name, fn in cm.CHARTS.items():
    try:
        fn(pd_df)
        results.append("OK  : " + name)
    except Exception as e:
        results.append("FAIL: " + name + " -> " + repr(e))

with open("scripts/chart_out.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(results))
print("done", len(results))
