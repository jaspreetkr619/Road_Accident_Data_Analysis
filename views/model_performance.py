"""
Model Performance page.
Shows accuracy, classification report, confusion matrix, feature importance,
and detailed explanations of the Random Forest model.
"""
import io

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from utils.model_loader import load_model_artifacts, load_model_metrics, load_feature_importance
from utils.styles import page_header, section_title, kpi_card, PRIMARY, SUCCESS


def _download_png(fig, filename):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
    buf.seek(0)
    st.download_button("⬇️ Download PNG", data=buf, file_name=filename, mime="image/png", key=filename)


def run(df):
    page_header(
        "🧠 Model Performance",
        "Evaluation of the Random Forest classifier used for severity prediction.",
    )

    metrics = load_model_metrics()
    artifacts = load_model_artifacts()
    feature_importance = load_feature_importance()

    if not metrics:
        st.warning("Model metrics not found. Run `python models/train_model.py` first.")
        return

    # ------------------------------------------------------------------
    # Accuracy KPI cards
    # ------------------------------------------------------------------
    section_title("Model Accuracy")
    rf_acc = metrics.get("random_forest_accuracy", 0) * 100
    dt_acc = metrics.get("decision_tree_accuracy", 0) * 100
    c1, c2 = st.columns(2)
    kpi_card("Random Forest Accuracy", f"{rf_acc:.2f}%", "200 decision trees", "🌲", PRIMARY, c1)
    kpi_card("Decision Tree Accuracy", f"{dt_acc:.2f}%", "Baseline model", "🌳", "#0EA5E9", c2)

    # ------------------------------------------------------------------
    # Confusion matrix (smaller)
    # ------------------------------------------------------------------
    section_title("Confusion Matrix")
    cm = np.array(metrics.get("confusion_matrix", []))
    classes = metrics.get("classes", [])
    if cm.size:
        fig, ax = plt.subplots(figsize=(4.5, 4))
        sns.heatmap(
            cm, annot=True, fmt="d", cmap="Blues", ax=ax,
            xticklabels=classes, yticklabels=classes,
            annot_kws={"size": 10},
            cbar=False,
        )
        ax.set_xlabel("Predicted")
        ax.set_ylabel("Actual")
        ax.set_title("Random Forest Confusion Matrix")
        fig.tight_layout()
        st.pyplot(fig, width="stretch")
        _download_png(fig, "confusion_matrix.png")
        plt.close(fig)

    # ------------------------------------------------------------------
    # Classification report
    # ------------------------------------------------------------------
    section_title("Classification Report")
    report = metrics.get("classification_report", {})
    report_df = pd.DataFrame(report).T
    st.dataframe(report_df, width="stretch")

    # ------------------------------------------------------------------
    # Feature importance
    # ------------------------------------------------------------------
    section_title("Feature Importance")
    if not feature_importance.empty:
        col1, col2 = st.columns(2)
        with col1:
            top = feature_importance.head(10).sort_values("Importance")
            fig, ax = plt.subplots(figsize=(6, 4))
            sns.barplot(x="Importance", y="Feature", data=top, hue="Feature", palette="viridis", ax=ax, legend=False)
            ax.set_title("Top 10 Features by Importance")
            ax.set_xlabel("Importance")
            fig.tight_layout()
            st.pyplot(fig, width="stretch")
            _download_png(fig, "feature_importance.png")
            plt.close(fig)
        with col2:
            st.markdown(
                """
                <div class="card">
                <b>Why these features matter</b><br><br>
                The most influential predictors of accident severity are the
                <b>time-related</b> features (Month, Hour, Day of Week), the
                <b>vehicle type</b>, and the <b>speed limit</b>. Temporal patterns
                capture rush-hour and seasonal risk, while vehicle type and speed
                reflect the physical force involved in a collision.
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ------------------------------------------------------------------
    # Model rationale
    # ------------------------------------------------------------------
    section_title("Why Random Forest?")
    with st.expander("Why Random Forest was selected", expanded=True):
        st.markdown(
            """
            - **Ensemble learning** — combines many decision trees to reduce variance and overfitting.
            - **Handles mixed data** — works natively with both categorical and numerical features.
            - **Feature importance** — provides interpretable insights into which factors drive severity.
            - **Robust & accurate** — consistently outperforms the single Decision Tree baseline.
            - **Class-imbalance friendly** — supports `class_weight='balanced'` to handle rare fatal cases.
            """
        )

    with st.expander("Why it performs better than a Decision Tree"):
        st.markdown(
            """
            A single Decision Tree tends to **overfit** the training data, capturing noise rather than
            general patterns. Random Forest uses **bagging** (bootstrap aggregation) over many trees and
            averages their predictions, which:
            - Reduces variance and overfitting.
            - Stabilises predictions across the dataset.
            - Improves generalisation on unseen test data.
            """
        )

    with st.expander("Strengths & Weaknesses"):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Strengths**")
            st.markdown(
                "- High accuracy & robustness\n"
                "- Handles non-linear relationships\n"
                "- Provides feature importance\n"
                "- Resists overfitting\n"
                "- Works well with imbalanced classes"
            )
        with c2:
            st.markdown("**Weaknesses**")
            st.markdown(
                "- Lower interpretability than a single tree\n"
                "- More computationally expensive\n"
                "- Memory intensive for large datasets\n"
                "- Can overfit noisy data if not tuned\n"
                "- Limited extrapolation beyond seen ranges"
            )

    with st.expander("Model Limitations & Future Improvements"):
        st.markdown(
            """
            **Limitations**
            - Accuracy is ~79%, leaving room for improvement.
            - The dataset is heavily imbalanced (Slight dominates); fatal cases are rare.
            - Uses label encoding which implies ordinal relationships for categorical features.
            - Confounding factors (road layout, driver behaviour) are not fully captured.

            **Future Improvements**
            - Use **SMOTE** or other resampling to further balance the classes.
            - Try **Gradient Boosting** (XGBoost / LightGBM) or stacking ensembles.
            - Apply **one-hot encoding** and feature engineering (e.g., weather-risk scores).
            - Tune hyperparameters via **GridSearchCV / Optuna**.
            - Incorporate additional datasets (traffic volume, weather severity).
            """
        )
