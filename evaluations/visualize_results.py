import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

analysis = json.loads(
    (BASE_DIR / "analysis.json").read_text(encoding="utf-8")
)

metrics = analysis["category_metrics"]

categories = list(metrics.keys())
accuracy = [
    metrics[category]["accuracy_percent"]
    for category in categories
]

plt.figure(figsize=(12, 7))
plt.barh(categories, accuracy)
plt.xlim(0, 105)
plt.xlabel("Exact Match Accuracy (%)")
plt.title("AI English Coach - Evaluation by Category")
plt.tight_layout()
plt.savefig(BASE_DIR / "accuracy_chart.png", dpi=200)
plt.close()

report = json.loads(
    (BASE_DIR / "results.json").read_text(encoding="utf-8")
)

results = [
    result for result in report["results"]
    if result["status"] != "ERROR"
]

ids = [result["id"] for result in results]
latencies = [result["latency_seconds"] for result in results]

plt.figure(figsize=(12, 6))
plt.bar(ids, latencies)
plt.ylabel("Response Time (Seconds)")
plt.title("AI English Coach - Response Latency")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(BASE_DIR / "latency_chart.png", dpi=200)
plt.close()

print("Evaluation charts generated successfully.")
