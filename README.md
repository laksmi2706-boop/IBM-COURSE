# AI Network Security Monitor (Sentinel AI)

A beginner-friendly defensive cybersecurity project. It uses a machine-learning model to identify unusual network-traffic records and displays the results in a web dashboard.

## Features
- Frontend dashboard built with HTML, CSS and JavaScript.
- Python Flask backend with JSON API.
- AI anomaly detection using Scikit-learn Isolation Forest.
- Summary cards for total, normal and suspicious records.
- Per-record risk labels and anomaly scores in the API response.
- Synthetic sample traffic for safe testing.

> This is an educational prototype. It does not capture live packets or block traffic. The training and demo records are synthetic. An anomaly is not proof of malicious activity.

## 1. Requirements
- Python 3.10 or newer
- VS Code or another code editor
- Internet connection for installing Python packages

## 2. Open the project
Extract the ZIP file. Open the `AI_Network_Security_Project` folder in VS Code.

## 3. Create a virtual environment

Windows PowerShell:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, use Command Prompt:
```bat
venv\Scripts\activate.bat
```

macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Install packages
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Train the AI model
Run this once:
```bash
python train_model.py
```
It creates `model/network_anomaly_model.joblib`.

## 6. Start the backend
```bash
python app.py
```
Keep this terminal open. Flask runs at `http://127.0.0.1:5000`.

## 7. Open the frontend
Open `http://127.0.0.1:5000` in your browser. Click **Analyze sample traffic**.

## 8. Sample output
Your exact result can vary slightly by package version, but the dashboard should show:
- Total Records: 5
- Normal Traffic: a count
- Suspicious Traffic: a count
- A table with each record labelled Normal or Suspicious.

The extreme byte/packet counts and repeated failed logins in the demo are deliberately unusual. The AI model decides the final label.

## 9. API example
The frontend sends a POST request to `/api/analyze`:
```json
{
  "records": [
    {
      "duration": 1.2,
      "src_bytes": 1200,
      "dst_bytes": 2400,
      "packet_count": 24,
      "failed_logins": 0
    }
  ]
}
```
Required fields for every record:
- `duration`
- `src_bytes`
- `dst_bytes`
- `packet_count`
- `failed_logins`

You can also check `http://127.0.0.1:5000/api/status`.

## 10. Possible errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `python is not recognized` | Python is not installed or PATH is missing | Install Python and enable “Add Python to PATH”, then reopen terminal |
| `No module named flask` | Packages were not installed in the active environment | Activate `venv`, then run `pip install -r requirements.txt` |
| `Model not found` | Training step was skipped | Run `python train_model.py` |
| `Address already in use` | Port 5000 is being used | Close the other server or change port 5000 in `app.py` and API URL in `script.js` |
| Backend offline in dashboard | Flask server is not running | Start `python app.py` and refresh browser |
| `Missing fields` | Request does not contain all required features | Add all five fields listed above |
| PowerShell activation blocked | Execution policy prevents script activation | Use Command Prompt activation shown above |

## Project structure
```text
AI_Network_Security_Project/
├── app.py
├── train_model.py
├── generate_sample.py
├── requirements.txt
├── README.md
├── model/                 # created after training
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

## How each part works
1. `train_model.py`: creates example normal traffic and trains an Isolation Forest model.
2. `app.py`: accepts traffic records, applies the saved model and returns predictions.
3. `index.html`: defines the dashboard structure.
4. `style.css`: styles the dashboard.
5. `script.js`: calls the backend and displays the returned results.
6. `generate_sample.py`: optionally creates a JSON file containing sample records.

## Future improvements
- Train on a properly labelled public intrusion-detection dataset.
- Add authentication and audit logs.
- Add charts and historical trend storage.
- Connect to a permissioned network-flow source such as Zeek.
- Add analyst review and alert workflows.

Use only on networks and data you are authorized to monitor.
