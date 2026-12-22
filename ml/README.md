# Intelligent Customer Churn Prediction & Retention System (ChurnGuard)
## Machine Learning & MLOps Pipeline (`ml/`)

This directory provides the production-grade Machine Learning model training, evaluation, and MLOps experiment tracking components for the **ChurnGuard Telecom** project. It is specifically structured for college project demonstrations, technical viva presentations, and reproducible ML workflows.

---

### Directory Contents

| File | Purpose |
|---|---|
| `train.py` | Complete training pipeline: loads CSV, cleans data, builds Scikit-learn Pipeline (OneHotEncoder + StandardScaler + Logistic Regression), evaluates metrics, logs parameters/metrics/artifacts to MLflow, and exports `model.pkl`. |
| `predict.py` | Real-time inference engine: loads `model.pkl`, scores customer records, calculates churn risk probability (%), classifies into High/Medium/Low tiers, and explains key churn drivers. |
| `requirements.txt` | Python dependencies: `pandas`, `numpy`, `scikit-learn`, `mlflow`, `joblib`. |
| `sample_telecom_dataset.csv` | Telecom customer dataset with standard Telco attributes (`tenure`, `Contract`, `InternetService`, `PaymentMethod`, `MonthlyCharges`, `TotalCharges`, `Churn`, etc.). |
| `model.pkl` | Trained model artifact bundle containing preprocessors, trained model, and benchmark metrics. |

---

### Quick Start Guide (For Viva & Presentation)

#### 1. Setup Virtual Environment (Recommended)
```bash
# Navigate to the ml directory
cd ml

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 2. Run Model Training & MLOps Tracking
Train the Logistic Regression pipeline and log metrics/artifacts to MLflow:
```bash
python train.py
```

**Expected Console Output:**
- Dataset shape, attribute distributions, and class balance.
- Training progress with stratified 80/20 train/test split.
- Model Evaluation Metrics:
  - **Accuracy** (~80.4%)
  - **Precision** (~65.5%)
  - **Recall** (~79.2% - prioritizes catching true churners)
  - **F1 Score** (~71.7%)
  - **ROC-AUC** (~0.849)
- Confusion Matrix & Full Scikit-learn Classification Report.
- MLflow experiment run registration under experiment `ChurnGuard-Telecom`.
- Generation of serialized `model.pkl`.

#### 3. Run Inference & Churn Risk Prediction
Score sample telecom customer profiles and inspect risk tiers:
```bash
python predict.py
```

**Sample Prediction Output:**
- **Sample Subscriber A (High Vulnerability Profile)**:
  - Churn Risk: **>90%** (High Risk - Critical Action Required)
  - Drivers: Month-to-month contract, Fiber optic without Tech Support, Electronic check payment.
- **Sample Subscriber B (Moderate Risk Profile)**:
  - Churn Risk: **~24%** (Low Risk)
- **Sample Subscriber C (Loyal Long-Tenure Profile)**:
  - Churn Risk: **<5%** (Low Risk)
- Formatted JSON response demonstration for API integration.

#### 4. Launch MLflow Experiment Tracking Dashboard
To inspect logged model parameters, evaluation curves, and artifacts in a web browser:
```bash
mlflow ui
```
Open your browser and navigate to:
```
http://localhost:5000
```
Inside the MLflow UI:
1. Select the **`ChurnGuard-Telecom`** experiment.
2. View run parameters (`C`, `solver`, `max_iter`, `class_weight="balanced"`).
3. View logged metric cards (`roc_auc`, `accuracy`, `precision`, `recall`, `f1_score`).
4. Inspect the saved model artifact bundle under `churn_model/`.

---

### College Project Viva Talking Points

1. **Why Logistic Regression as the Baseline Classifier?**
   - Provides well-calibrated probabilities for risk segmentation.
   - Transparent coefficient weights that map directly into business explainability (e.g., month-to-month contract has the highest positive log-odds weight).
   - Low latency inference (<5ms per subscriber) suitable for real-time customer care decision support.

2. **Why Prioritize Recall & ROC-AUC over Accuracy?**
   - Telecom churn datasets have an inherent class imbalance (~26% churn rate).
   - In telecom business economics, the cost of a **False Negative** (missing a defection that costs $800 in Lifetime Value) is 5x to 10x higher than a **False Positive** (offering a $15 retention discount to a loyal customer).
   - Using `class_weight="balanced"` optimizes the decision boundary for maximum Recall and high ROC-AUC (~0.85).

3. **What is the Role of MLflow in this Architecture?**
   - Ensures experiment reproducibility across model iterations.
   - Tracks metrics, hyperparameters, and model artifacts in a unified registry.
   - Prevents silent model decay by pairing with drift metrics (PSI > 0.20 triggers retraining).
