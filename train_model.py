"""
Train a beginner-friendly AI anomaly detector using synthetic network records.
The model learns common traffic patterns and flags unusual records.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import joblib

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "model"
MODEL_DIR.mkdir(exist_ok=True)

# Reproducible sample data representing ordinary network activity.
rng = np.random.default_rng(42)
normal = pd.DataFrame({
    "duration": rng.uniform(0.1, 8, 500),
    "src_bytes": rng.integers(100, 5000, 500),
    "dst_bytes": rng.integers(100, 7000, 500),
    "packet_count": rng.integers(2, 80, 500),
    "failed_logins": rng.integers(0, 2, 500)
})

# Isolation Forest is an unsupervised ML algorithm for anomaly detection.
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("detector", IsolationForest(
        n_estimators=150,
        contamination=0.06,
        random_state=42
    ))
])

pipeline.fit(normal)
joblib.dump(pipeline, MODEL_DIR / "network_anomaly_model.joblib")
print("Model trained successfully!")
print(f"Saved model to: {MODEL_DIR / 'network_anomaly_model.joblib'}")
