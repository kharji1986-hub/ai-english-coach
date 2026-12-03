import json
import statistics
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent

report = json.loads(
    (BASE_DIR / "results.json").read_text(encoding="utf-8")
)

results = report["results"]

categories = defaultdict(list)

for result in results:
    categories[result["category"]].append(result)

category_metrics = {}

for category, cases in categories.items():
    passed = sum(case["status"] == "PASS" for case in cases)

    category_metrics[category] = {
        "total": len(cases),
        "passed": passed,
        "accuracy_percent": round(passed / len(cases) * 100, 2)
    }

latencies = [
    result["latency_seconds"]
    for result in results
    if result["status"] != "ERROR"
]

latency_metrics = {
    "mean": round(statistics.mean(latencies), 3),
    "median": round(statistics.median(latencies), 3),
    "minimum": min(latencies),
    "maximum": max(latencies),
    "standard_deviation": round(
        statistics.pstdev(latencies), 3
    )
} if latencies else {}

analysis = {
    "overall": report["summary"],
    "category_metrics": category_metrics,
    "latency_statistics": latency_metrics
}

(BASE_DIR / "analysis.json").write_text(
    json.dumps(analysis, indent=4),
    encoding="utf-8"
)

print(json.dumps(analysis, indent=4))
