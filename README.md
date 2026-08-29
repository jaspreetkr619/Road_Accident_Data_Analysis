# 🚗 Road Accident Data Analysis using Machine Learning

A professional, multi-page **Streamlit** analytics portal for exploring UK road
accident data and predicting accident severity with a **Random Forest** model.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-WebApp-red) ![ML](https://img.shields.io/badge/ML-Random%20Forest-green)

---

## ✨ Features

| Page | Description |
|------|-------------|
| 🏠 **Home Dashboard** | Dynamic KPI cards, quick insights, dataset snapshot |
| 📊 **Dataset Overview** | Shape, types, missing values, searchable table, statistics |
| 📈 **Interactive Analytics** | Modern charts with insights & recommendations + PNG download |
| 🤖 **Severity Prediction** | Predict Fatal / Serious / Slight with confidence & probabilities |
| 🧠 **Model Performance** | Accuracy, confusion matrix, feature importance, rationale |
| ℹ **About Project** | Objective, workflow, tech stack, future scope |

---

## 🚀 Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **(Optional) Train the model** — generates model artifacts in `outputs/models/`
   ```bash
   python models/train_model.py
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```

Open the printed local URL (usually `http://localhost:8501`).

---

## 📁 Project Structure

```
.
├── app.py                      # Main entry point (sidebar + routing)
├── requirements.txt
├── README.md
├── models/
│   └── train_model.py          # Trains & saves the Random Forest model
├── utils/
│   ├── __init__.py
│   ├── styles.py               # Custom CSS + UI helpers
│   ├── data_loader.py          # Cached dataset loading
│   ├── insights.py             # Auto-generated KPIs & insights
│   ├── charts.py               # Modern matplotlib/seaborn charts
│   └── model_loader.py         # Loads model artifacts & predicts
├── pages/
│   ├── __init__.py
│   ├── home_dashboard.py
│   ├── dataset_overview.py
│   ├── interactive_analytics.py
│   ├── severity_prediction.py
│   ├── model_performance.py
│   └── about_project.py
├── data/
│   ├── raw/                    # Raw dataset
│   └── processed/              # Cleaned dataset (used by the app)
├── outputs/
│   ├── models/                 # Saved model + encoders + metrics
│   └── plots/                  # Pre-generated EDA plots
└── src/                        # Jupyter notebooks (EDA, preprocessing, model)
```

---

## 🤖 Machine Learning Model

- **Algorithm:** Random Forest Classifier (`n_estimators=200`, `class_weight='balanced'`)
- **Baseline:** Decision Tree Classifier
- **Target:** Accident Severity (Fatal / Serious / Slight)
- **Features (14):** Day of Week, Junction Control, Junction Detail, Light Conditions,
  Number of Vehicles, Road Surface, Road Type, Speed Limit, Urban/Rural, Weather,
  Vehicle Type, Month, Hour, Time of Day
- **Train/Test:** 80 / 20 stratified split

Run the model script to regenerate the artifacts:
```bash
python models/train_model.py
```

---

## 🛠️ Technologies

Python · Pandas · NumPy · Matplotlib · Seaborn · Scikit-learn · Streamlit · Joblib

---

## 📄 License

For educational / college project purposes.
