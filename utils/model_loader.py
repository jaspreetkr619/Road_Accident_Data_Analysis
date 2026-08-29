"""
Model loading and prediction utilities.
Loads the trained Random Forest model, label encoders, and metrics
with caching so the app stays fast.
"""
import json
import os

import joblib
import numpy as np
import pandas as pd
import streamlit as st

MODELS_DIR = os.path.join("outputs", "models")


@st.cache_resource(show_spinner="Loading ML model...")
def load_model_artifacts():
    """Load all persisted model artifacts once and cache them."""
    return {
        "rf_model": joblib.load(os.path.join(MODELS_DIR, "random_forest_model.pkl")),
        "dt_model": joblib.load(os.path.join(MODELS_DIR, "decision_tree_model.pkl")),
        "severity_encoder": joblib.load(os.path.join(MODELS_DIR, "severity_encoder.pkl")),
        "label_encoders": joblib.load(os.path.join(MODELS_DIR, "label_encoders.pkl")),
        "feature_columns": joblib.load(os.path.join(MODELS_DIR, "feature_columns.pkl")),
    }


@st.cache_data(show_spinner=False)
def load_model_metrics() -> dict:
    """Load the saved model metrics JSON."""
    path = os.path.join(MODELS_DIR, "model_metrics.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


@st.cache_data(show_spinner=False)
def load_feature_importance() -> pd.DataFrame:
    """Load the feature importance CSV."""
    path = os.path.join(MODELS_DIR, "feature_importance.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()


def predict_severity(features: dict) -> dict:
    """
    Predict accident severity from a dict of raw feature values.

    Returns a dict with:
        - probabilities: dict of class -> probability
        - prediction: str class label
        - confidence: float max probability
    """
    artifacts = load_model_artifacts()
    encoders = artifacts["label_encoders"]
    feature_columns = artifacts["feature_columns"]
    severity_encoder = artifacts["severity_encoder"]
    model = artifacts["rf_model"]

    # Encode each feature into a numeric value in the exact training order.
    # Build a plain list first (not a DataFrame) to avoid pandas Arrow dtype
    # assignment errors, then create one numeric DataFrame at the end.
    encoded_values = []
    for col in feature_columns:
        raw = features.get(col)
        if col in encoders:
            # Categorical feature -> label encode (fallback -1 for unseen)
            try:
                encoded_values.append(encoders[col].transform([str(raw)])[0])
            except (ValueError, TypeError):
                encoded_values.append(-1)
        else:
            # Numerical feature -> keep as float
            encoded_values.append(float(raw))

    row = pd.DataFrame([encoded_values], columns=feature_columns, dtype=float)

    # Predict probability and class
    proba = model.predict_proba(row)[0]
    classes = severity_encoder.classes_

    # ------------------------------------------------------------------
    # Bias-correction decision rule.
    # The dataset is heavily imbalanced toward "Slight", so a plain argmax
    # would (almost) always predict "Slight". To let the severe classes
    # appear without tanking accuracy, only predict "Slight" when the model
    # is genuinely confident in it; otherwise fall back to the most likely
    # severe class (Serious or Fatal).
    # ------------------------------------------------------------------
    SLIGHT_SLOT = None
    for i, c in enumerate(classes):
        if c == "Slight":
            SLIGHT_SLOT = i
            break

    argmax_index = int(np.argmax(proba))
    argmax_label = severity_encoder.inverse_transform([argmax_index])[0]

    if SLIGHT_SLOT is not None:
        slight_prob = float(proba[SLIGHT_SLOT])
        # If the majority class is not confidently predicted, pick the
        # next-best (more severe) class instead.
        if argmax_label == "Slight" and slight_prob < 0.80:
            # Choose the highest-probability non-Slight class.
            non_slight = [
                (i, float(p)) for i, p in enumerate(proba) if i != SLIGHT_SLOT
            ]
            if non_slight:
                pred_index = max(non_slight, key=lambda x: x[1])[0]
                pred_label = severity_encoder.inverse_transform([pred_index])[0]
                confidence = float(proba[pred_index])
            else:
                pred_index = argmax_index
                pred_label = argmax_label
                confidence = float(proba[pred_index])
        else:
            pred_index = argmax_index
            pred_label = argmax_label
            confidence = float(proba[argmax_index])
    else:
        pred_index = argmax_index
        pred_label = argmax_label
        confidence = float(proba[argmax_index])

    # Probability mapping for all classes
    proba_map = {
        severity_encoder.inverse_transform([i])[0]: float(p)
        for i, p in enumerate(proba)
    }

    return {
        "prediction": pred_label,
        "confidence": confidence,
        "probabilities": proba_map,
    }
