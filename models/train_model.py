"""
Model Training Script
=====================
Trains a Random Forest classifier on the cleaned road accident dataset,
evaluates it against a Decision Tree baseline, and persists all artifacts
(model, label encoders, metrics, feature importance) to the `outputs/models`
folder so the Streamlit app can load them.

Run:
    python models/train_model.py
"""

import json
import os
from collections import Counter

import joblib
import pandas as pd
from imblearn.over_sampling import SMOTE
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    ROOT,
    "data",
    "processed",
    "road_accident_cleaned.csv"
)

MODELS_DIR = os.path.join(
    ROOT,
    "outputs",
    "models"
)

os.makedirs(MODELS_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# Columns that are NOT model features
# ---------------------------------------------------------------------------

COLUMNS_TO_DROP = [
    "Accident_Severity",
    "Accident Date",
    "Time",
    "Latitude",
    "Longitude",
    "Local_Authority_(District)",
    "Police_Force",
    "Number_of_Casualties",
    "Weekend",
    "High_Speed_Zone",
]


# ---------------------------------------------------------------------------
# Helper function
# ---------------------------------------------------------------------------

def safe_label_encode(series: pd.Series) -> pd.Series:
    """Convert categorical values to clean strings before encoding."""
    return series.astype(str).str.strip()


# ---------------------------------------------------------------------------
# Main training function
# ---------------------------------------------------------------------------

def main():

    # -----------------------------------------------------------------------
    # 1. Load data and fix severity label
    # -----------------------------------------------------------------------

    print("=" * 70)
    print("LOADING DATA")
    print("=" * 70)

    df = pd.read_csv(DATA_PATH)

    # Correct typo in original dataset
    df["Accident_Severity"] = df["Accident_Severity"].replace(
        {"Fetal": "Fatal"}
    )

    print(f"Dataset shape: {df.shape}")


    # -----------------------------------------------------------------------
    # 2. Build feature matrix X and target y
    # -----------------------------------------------------------------------

    X = df.drop(columns=COLUMNS_TO_DROP)
    y = df["Accident_Severity"]


    # -----------------------------------------------------------------------
    # 3. Encode categorical features
    # -----------------------------------------------------------------------

    categorical_cols = X.select_dtypes(
        include=["object", "string"]
    ).columns.tolist()

    label_encoders = {}

    for col in categorical_cols:

        le = LabelEncoder()

        X[col] = safe_label_encode(X[col])

        X[col] = le.fit_transform(X[col])

        label_encoders[col] = le


    # -----------------------------------------------------------------------
    # 4. Encode target
    # -----------------------------------------------------------------------

    severity_encoder = LabelEncoder()

    y_encoded = severity_encoder.fit_transform(
        safe_label_encode(y)
    )

    print("\nClass mapping:")

    for index, class_name in enumerate(severity_encoder.classes_):
        print(f"  {index} = {class_name}")


    # -----------------------------------------------------------------------
    # 5. Train / test split
    # -----------------------------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.20,
        random_state=42,
        stratify=y_encoded
    )

    print("\nOriginal training class distribution:")

    train_counts = Counter(y_train)

    for class_id, count in sorted(train_counts.items()):
        print(
            f"  {severity_encoder.classes_[class_id]}: {count}"
        )


    # -----------------------------------------------------------------------
    # 6. Apply controlled SMOTE
    #
    # We use SMOTE only on the training set.
    #
    # Fatal:
    #   Oversampled to approximately 5x its original size.
    #
    # Serious:
    #   Oversampled to approximately 2x its original size.
    #
    # Slight:
    #   Kept unchanged.
    #
    # This avoids the extreme overcorrection caused by combining
    # aggressive SMOTE with aggressive class weights.
    # -----------------------------------------------------------------------

    y_counts = Counter(y_train)

    majority_count = max(y_counts.values())

    smote_strategy = {}

    # Fatal = class 0
    if 0 in y_counts:
        fatal_target = min(
            majority_count,
            int(y_counts[0] * 5)
        )

        if fatal_target > y_counts[0]:
            smote_strategy[0] = fatal_target

    # Serious = class 1
    if 1 in y_counts:
        serious_target = min(
            majority_count,
            int(y_counts[1] * 2)
        )

        if serious_target > y_counts[1]:
            smote_strategy[1] = serious_target

    print("\nSMOTE strategy:")

    for class_id, target_count in smote_strategy.items():
        print(
            f"  {severity_encoder.classes_[class_id]}: "
            f"{y_counts[class_id]} -> {target_count}"
        )

    smote = SMOTE(
        random_state=42,
        sampling_strategy=smote_strategy
    )

    X_train_res, y_train_res = smote.fit_resample(
        X_train,
        y_train
    )


    # -----------------------------------------------------------------------
    # 7. Display resampled distribution
    # -----------------------------------------------------------------------

    print("\nResampled training class distribution:")

    resampled_counts = Counter(y_train_res)

    for class_id, count in sorted(resampled_counts.items()):
        print(
            f"  {severity_encoder.classes_[class_id]}: {count}"
        )


    # -----------------------------------------------------------------------
    # 8. Train Decision Tree baseline
    #
    # No custom class weights are used.
    # SMOTE already handles class imbalance.
    # -----------------------------------------------------------------------

    print("\nTraining Decision Tree...")

    decision_tree = DecisionTreeClassifier(
        random_state=42
    )

    decision_tree.fit(
        X_train_res,
        y_train_res
    )

    dt_preds = decision_tree.predict(X_test)

    dt_accuracy = accuracy_score(
        y_test,
        dt_preds
    )


    # -----------------------------------------------------------------------
    # 9. Train Random Forest production model
    #
    # No class_weight is used because SMOTE is already being applied.
    # -----------------------------------------------------------------------

    print("Training Random Forest...")

    random_forest = RandomForestClassifier(
        n_estimators=250,
        random_state=42,
        n_jobs=-1,
        max_features="sqrt"
    )

    random_forest.fit(
        X_train_res,
        y_train_res
    )

    rf_preds = random_forest.predict(
        X_test
    )

    rf_accuracy = accuracy_score(
        y_test,
        rf_preds
    )


    # -----------------------------------------------------------------------
    # 10. Classification report
    # -----------------------------------------------------------------------

    report = classification_report(
        y_test,
        rf_preds,
        target_names=severity_encoder.classes_,
        output_dict=True,
        zero_division=0
    )

    print("\n")
    print("=" * 70)
    print("RANDOM FOREST CLASSIFICATION REPORT")
    print("=" * 70)

    print(
        classification_report(
            y_test,
            rf_preds,
            target_names=severity_encoder.classes_,
            zero_division=0
        )
    )


    # -----------------------------------------------------------------------
    # 11. Confusion matrix
    # -----------------------------------------------------------------------

    cm = confusion_matrix(
        y_test,
        rf_preds
    ).tolist()


    # -----------------------------------------------------------------------
    # 12. ROC-AUC
    # -----------------------------------------------------------------------

    try:

        y_proba = random_forest.predict_proba(
            X_test
        )

        roc_auc = roc_auc_score(
            y_test,
            y_proba,
            multi_class="ovr"
        )

    except Exception:

        roc_auc = None


    # -----------------------------------------------------------------------
    # 13. Metrics
    # -----------------------------------------------------------------------

    metrics = {

        "random_forest_accuracy": round(
            float(rf_accuracy),
            4
        ),

        "decision_tree_accuracy": round(
            float(dt_accuracy),
            4
        ),

        "roc_auc": (
            round(float(roc_auc), 4)
            if roc_auc is not None
            else None
        ),

        "classification_report": report,

        "confusion_matrix": cm,

        "classes": severity_encoder.classes_.tolist(),

        "n_samples_train": int(
            len(X_train_res)
        ),

        "n_samples_test": int(
            len(X_test)
        ),

        "n_features": int(
            X.shape[1]
        )
    }


    # -----------------------------------------------------------------------
    # 14. Feature importance
    # -----------------------------------------------------------------------

    importance = pd.DataFrame(
        {
            "Feature": X.columns,
            "Importance": random_forest.feature_importances_
        }
    ).sort_values(
        "Importance",
        ascending=False
    )


    # -----------------------------------------------------------------------
    # 15. Save model artifacts
    # -----------------------------------------------------------------------

    joblib.dump(
        random_forest,
        os.path.join(
            MODELS_DIR,
            "random_forest_model.pkl"
        )
    )

    joblib.dump(
        decision_tree,
        os.path.join(
            MODELS_DIR,
            "decision_tree_model.pkl"
        )
    )

    joblib.dump(
        severity_encoder,
        os.path.join(
            MODELS_DIR,
            "severity_encoder.pkl"
        )
    )

    joblib.dump(
        label_encoders,
        os.path.join(
            MODELS_DIR,
            "label_encoders.pkl"
        )
    )

    joblib.dump(
        X.columns.tolist(),
        os.path.join(
            MODELS_DIR,
            "feature_columns.pkl"
        )
    )

    importance.to_csv(
        os.path.join(
            MODELS_DIR,
            "feature_importance.csv"
        ),
        index=False
    )


    # -----------------------------------------------------------------------
    # 16. Save metrics
    # -----------------------------------------------------------------------

    with open(
        os.path.join(
            MODELS_DIR,
            "model_metrics.json"
        ),
        "w"
    ) as f:

        json.dump(
            metrics,
            f,
            indent=2
        )


    # -----------------------------------------------------------------------
    # 17. Final results
    # -----------------------------------------------------------------------

    print("=" * 70)
    print("MODEL TRAINING COMPLETE")
    print("=" * 70)

    print(
        f"Original training samples : {len(X_train)}"
    )

    print(
        f"Resampled training samples: {len(X_train_res)}"
    )

    print(
        f"Testing samples           : {len(X_test)}"
    )

    print()

    print(
        f"Decision Tree Accuracy    : "
        f"{dt_accuracy * 100:.2f}%"
    )

    print(
        f"Random Forest Accuracy    : "
        f"{rf_accuracy * 100:.2f}%"
    )

    if roc_auc is not None:

        print(
            f"ROC-AUC (OvR)             : "
            f"{roc_auc:.4f}"
        )

    else:

        print(
            "ROC-AUC (OvR)             : Not available"
        )


    # -----------------------------------------------------------------------
    # 18. Class-wise metrics
    # -----------------------------------------------------------------------

    print("\nClass-wise Random Forest Performance:")

    for class_name in severity_encoder.classes_:

        print(
            f"\n{class_name}:"
        )

        print(
            f"  Precision : "
            f"{report[class_name]['precision'] * 100:.2f}%"
        )

        print(
            f"  Recall    : "
            f"{report[class_name]['recall'] * 100:.2f}%"
        )

        print(
            f"  F1-score  : "
            f"{report[class_name]['f1-score'] * 100:.2f}%"
        )


    # -----------------------------------------------------------------------
    # 19. Overall metrics
    # -----------------------------------------------------------------------

    print("\nOverall Metrics:")

    print(
        f"  Accuracy       : "
        f"{rf_accuracy * 100:.2f}%"
    )

    print(
        f"  Macro Precision: "
        f"{report['macro avg']['precision'] * 100:.2f}%"
    )

    print(
        f"  Macro Recall   : "
        f"{report['macro avg']['recall'] * 100:.2f}%"
    )

    print(
        f"  Macro F1-score : "
        f"{report['macro avg']['f1-score'] * 100:.2f}%"
    )

    print(
        f"  Weighted Precision: "
        f"{report['weighted avg']['precision'] * 100:.2f}%"
    )

    print(
        f"  Weighted Recall   : "
        f"{report['weighted avg']['recall'] * 100:.2f}%"
    )

    print(
        f"  Weighted F1-score : "
        f"{report['weighted avg']['f1-score'] * 100:.2f}%"
    )


    # -----------------------------------------------------------------------
    # 20. Top 5 features
    # -----------------------------------------------------------------------

    print("\nTop 5 Features:")

    print(
        importance.head(5).to_string(
            index=False
        )
    )


    # -----------------------------------------------------------------------
    # 21. Artifact location
    # -----------------------------------------------------------------------

    print(
        f"\nArtifacts saved to: {MODELS_DIR}"
    )

    print("=" * 70)


# ---------------------------------------------------------------------------
# Run script
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    main()