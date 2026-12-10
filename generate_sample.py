"""Create sample network traffic data for testing the dashboard."""
import json
from pathlib import Path

records = [
    {"duration": 1.2, "src_bytes": 1200, "dst_bytes": 2400, "packet_count": 24, "failed_logins": 0},
    {"duration": 2.4, "src_bytes": 900, "dst_bytes": 1800, "packet_count": 18, "failed_logins": 0},
    {"duration": 0.2, "src_bytes": 950000, "dst_bytes": 120, "packet_count": 9000, "failed_logins": 18},
    {"duration": 3.1, "src_bytes": 1800, "dst_bytes": 3100, "packet_count": 32, "failed_logins": 1},
    {"duration": 0.1, "src_bytes": 800000, "dst_bytes": 80, "packet_count": 7500, "failed_logins": 25}
]
Path("sample_traffic.json").write_text(json.dumps({"records": records}, indent=2))
print("Created sample_traffic.json")
