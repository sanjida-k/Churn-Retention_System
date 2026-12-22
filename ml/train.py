"""
Intelligent Customer Churn Prediction & Retention System (ChurnGuard)
Module: Machine Learning Model Training & MLOps Pipeline
Model: Logistic Regression Baseline with Standardized Preprocessing & MLflow Tracking
"""

import os
import sys
import joblib
import pandas as pd
import numpy as np

# Scikit-learn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
)

# MLflow for MLOps Tracking
try:
    import mlflow
    import mlflow.sklearn
    MLFLOW_AVAILABLE = True
except ImportError:
    MLFLOW_AVAILABLE = False


def load_dataset(csv_path: str) -> pd.DataFrame:
    """Load telecom customer dataset from CSV."""
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset not found at: {csv_path}")
    
    df = pd.read_csv(csv_path)
    print(f"[INFO] Dataset loaded successfully from {csv_path}")
    print(f"[INFO] Total Records: {df.shape[0]}, Total Attributes: {df.shape[1]}")
    return df


def preprocess_data(df: pd.DataFrame):
    """
    Clean, validate, and identify feature columns.
    Converts TotalCharges to numeric, handles missing values, and binarizes Churn.
    """
    df = df.copy()

    # Drop Customer ID if present
    if "customerID" in df.columns:
        df = df.drop(columns=["customerID"])

    # Clean numeric columns (handling blank spaces in TotalCharges)
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce")
        df["TotalCharges"] = df["TotalCharges"].fillna(df["MonthlyCharges"])

    # Target column validation & binarization
    if "Churn" not in df.columns:
        raise ValueError("Target column 'Churn' missing from dataset.")

    y = df["Churn"].apply(lambda x: 1 if str(x).strip().lower() in ["yes", "1", "true", "churned"] else 0)
    X = df.drop(columns=["Churn"])

    # Identify numerical and categorical columns
    numerical_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categorical_cols = X.select_dtypes(include=["object", "category"]).columns.tolist()

    print(f"[INFO] Identified {len(numerical_cols)} numerical features: {numerical_cols}")
    print(f"[INFO] Identified {len(categorical_cols)} categorical features: {categorical_cols}")

    return X, y, numerical_cols, categorical_cols


def build_pipeline(numerical_cols, categorical_cols):
    """
    Create a robust Scikit-learn Pipeline with ColumnTransformer:
    - StandardScaler for numerical columns
    - OneHotEncoder for categorical columns (handle_unknown='ignore')
    - LogisticRegression classifier
    """
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numerical_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical_cols),
        ],
        remainder="drop",
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                LogisticRegression(
                    max_iter=1000,
                    C=1.0,
                    solver="lbfgs",
                    random_state=42,
                    class_weight="balanced",
                ),
            ),
        ]
    )

    return pipeline


def main():
    print("=" * 70)
    print("   CHURNGUARD TELECOM - ML TRAINING & MLOPS PIPELINE")
    print("=" * 70)

    # 1. Determine Paths
    current_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(current_dir, "sample_telecom_dataset.csv")
    model_output_path = os.path.join(current_dir, "model.pkl")

    # 2. Load and Preprocess Data
    df = load_dataset(dataset_path)
    X, y, numerical_cols, categorical_cols = preprocess_data(df)

    # 3. Train/Test Split (80% Train, 20% Test)
    test_size = 0.2
    random_state = 42
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    print(f"[INFO] Training Samples: {len(X_train)}, Testing Samples: {len(X_test)}")
    print(f"[INFO] Train Target Balance -> Churn: {y_train.sum()}, Non-Churn: {len(y_train) - y_train.sum()}")

    # 4. Build Model Pipeline
    pipeline = build_pipeline(numerical_cols, categorical_cols)

    # 5. MLOps Experiment Tracking with MLflow
    experiment_name = "ChurnGuard-Telecom"
    run_name = "LogisticRegression_Baseline"

    if MLFLOW_AVAILABLE:
        try:
            mlflow.set_experiment(experiment_name)
            print(f"[MLOPS] MLflow experiment set to: '{experiment_name}'")
        except Exception as e:
            print(f"[WARN] MLflow setup notice: {e}")

    # Start Training & Logging
    print("\n[TRAINING] Fitting Logistic Regression with balanced weights...")
    pipeline.fit(X_train, y_train)
    print("[TRAINING] Model fitting complete!")

    # 6. Evaluate Model on Test Set
    y_pred = pipeline.predict(X_test)
    y_proba = pipeline.predict_proba(X_test)[:, 1]

    accuracy = float(accuracy_score(y_test, y_pred))
    precision = float(precision_score(y_test, y_pred, zero_division=0))
    recall = float(recall_score(y_test, y_pred, zero_division=0))
    f1 = float(f1_score(y_test, y_pred, zero_division=0))
    roc_auc = float(roc_auc_score(y_test, y_proba))

    # 7. Print Metrics Clearly for Viva Presentation
    print("\n" + "=" * 70)
    print("   MODEL EVALUATION METRICS (TEST DATASET)")
    print("=" * 70)
    print(f"   * Accuracy:   {accuracy * 100:.2f}%  (Overall classification correctness)")
    print(f"   * Precision:  {precision * 100:.2f}%  (Proportion of flagged churners who actually churn)")
    print(f"   * Recall:     {recall * 100:.2f}%  (Proportion of actual churners successfully detected)")
    print(f"   * F1 Score:   {f1 * 100:.2f}%  (Harmonic mean of precision and recall)")
    print(f"   * ROC-AUC:    {roc_auc:.4f}   (Area under receiver operating characteristic curve)")
    print("=" * 70)

    print("\n[CONFUSION MATRIX]")
    cm = confusion_matrix(y_test, y_pred)
    print(f"   True Negatives (Retained):   {cm[0][0]:<4} | False Positives (False Alarm): {cm[0][1]}")
    print(f"   False Negatives (Missed):     {cm[1][0]:<4} | True Positives (Detected):      {cm[1][1]}")

    print("\n[CLASSIFICATION REPORT]")
    print(classification_report(y_test, y_pred, target_names=["Retained (0)", "Churned (1)"]))

    # 8. Log Run to MLflow
    if MLFLOW_AVAILABLE:
        try:
            with mlflow.start_run(run_name=run_name):
                # Log Hyperparameters
                mlflow.log_params({
                    "model_type": "LogisticRegression",
                    "solver": "lbfgs",
                    "max_iter": 1000,
                    "C": 1.0,
                    "class_weight": "balanced",
                    "test_size": test_size,
                    "random_state": random_state,
                    "total_features": X.shape[1],
                    "numerical_features_count": len(numerical_cols),
                    "categorical_features_count": len(categorical_cols),
                })

                # Log Evaluation Metrics
                mlflow.log_metrics({
                    "accuracy": accuracy,
                    "precision": precision,
                    "recall": recall,
                    "f1_score": f1,
                    "roc_auc": roc_auc,
                })

                # Log Model Artifact
                mlflow.sklearn.log_model(pipeline, artifact_path="churn_model")
                print(f"[MLOPS] Metrics and model artifact logged to MLflow under run '{run_name}'.")
        except Exception as e:
            print(f"[WARN] MLflow run logging skipped or noticed: {e}")
    else:
        print("[INFO] MLflow not installed in current env; skipping MLflow logging. (Install via requirements.txt)")

    # 9. Save Trained Model to model.pkl
    # We save a dictionary with the pipeline and column schema for bulletproof prediction
    model_payload = {
        "pipeline": pipeline,
        "numerical_cols": numerical_cols,
        "categorical_cols": categorical_cols,
        "all_feature_cols": list(X.columns),
        "metrics": {
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "roc_auc": roc_auc,
        },
        "version": "1.0.0",
    }

    joblib.dump(model_payload, model_output_path)
    print(f"\n[INFO] Model and preprocessor saved successfully to:")
    print(f"       -> {model_output_path}")
    print("\n[SUCCESS] Pipeline execution finished. Ready for inference with 'python predict.py'.")


if __name__ == "__main__":
    main()
