from flask import Flask, request, jsonify, send_from_directoyr
from flask_cors import CORS
import pandas as pd
import joblib
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "network_anomaly_model.joblib"
app = Flask(__name__, static_folder="frontend", static_url_path="")
CORS(app)

model = None
if MODEL_PATH.exists():
    model = joblib.load(MODEL_PATH)

FEATURES = ["duration", "src_bytes", "dst_bytes", "packet_count", "failed_logins"]

@app.route("/")
def home():
    return send_from_directory("frontend", "index.html")

@app.route("/api/status")
def status():
    return jsonify({
        "status": "running",
        "model_loaded": model is not None,
        "message": "AI Network Security Monitor is ready."
    })

@app.route("/api/analyze", methods=["POST"])
def analyze():
    global model
    if model is None:
        return jsonify({"error": "Model not found. Run train_model.py first."}), 500

    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({"error": "Please provide network traffic data as JSON."}), 400

    try:
        rows = payload.get("records", [])
        if not rows:
            return jsonify({"error": "Add at least one traffic record."}), 400

        df = pd.DataFrame(rows)
        missing = [col for col in FEATURES if col not in df.columns]
        if missing:
            return jsonify({"error": "Missing fields: " + ", ".join(missing)}), 400

        df = df[FEATURES].apply(pd.to_numeric, errors="raise")
        predictions = model.predict(df)
        scores = model.decision_function(df)

        results = []
        for i, row in df.iterrows():
            suspicious = int(predictions[i]) == -1
            results.append({
                "record": i + 1,
                "duration": float(row["duration"]),
                "src_bytes": int(row["src_bytes"]),
                "dst_bytes": int(row["dst_bytes"]),
                "packet_count": int(row["packet_count"]),
                "failed_logins": int(row["failed_logins"]),
                "status": "Suspicious" if suspicious else "Normal",
                "risk": "High" if suspicious else "Low",
                "anomaly_score": round(float(scores[i]), 4)
            })

        suspicious_count = sum(1 for item in results if item["status"] == "Suspicious")
        return jsonify({
            "summary": {
                "total": len(results),
                "suspicious": suspicious_count,
                "normal": len(results) - suspicious_count
            },
            "results": results
        })
    except (ValueError, TypeError) as exc:
        return jsonify({"error": f"Invalid numeric data: {exc}"}), 400
    except Exception as exc:
        return jsonify({"error": f"Analysis failed: {exc}"}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
