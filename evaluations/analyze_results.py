import json
import statistics
from difflib import SequenceMatcher
import math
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
    "p95": round(statistics.quantiles(latencies, n=100, method="inclusive")[94], 3) if len(latencies) > 1 else latencies[0],
    "minimum": min(latencies),
    "maximum": max(latencies),
    "standard_deviation": round(
        statistics.pstdev(latencies), 3
    )
} if latencies else {}


def wilson_interval(passed, total):
    if total == 0:
        return None

    z = 1.959964
    p = passed / total
    denominator = 1 + z**2 / total

    center = (p + z**2 / (2 * total)) / denominator

    margin = (
        z * math.sqrt(
            p * (1 - p) / total
            + z**2 / (4 * total**2)
        ) / denominator
    )

    return {
        "confidence_level": 95,
        "lower_percent": round(max(0, center - margin) * 100, 2),
        "upper_percent": round(min(1, center + margin) * 100, 2)
    }



def advanced_metrics(results):
    incorrect = [
        r for r in results
        if r["category"] != "correct_sentence"
    ]

    correct = [
        r for r in results
        if r["category"] == "correct_sentence"
    ]

    similarities = [
        SequenceMatcher(
            None,
            r["expected"].lower(),
            r["actual"].lower()
        ).ratio()
        for r in results
        if isinstance(r.get("actual"), str)
    ]

    def pass_rate(cases):
        if not cases:
            return None
        return round(
            sum(r["status"] == "PASS" for r in cases)
            / len(cases) * 100, 2
        )

    return {
        "correction_success_rate": pass_rate(incorrect),
        "correct_sentence_preservation_rate": pass_rate(correct),
        "api_success_rate": round(
            sum(r["status"] != "ERROR" for r in results)
            / len(results) * 100, 2
        ) if results else None,
        "average_text_similarity_percent": round(
            statistics.mean(similarities) * 100, 2
        ) if similarities else None
    }


analysis = {
    "advanced_metrics": advanced_metrics(results),
    "confidence_interval": wilson_interval(
        report["summary"]["passed"],
        report["summary"]["total_cases"]
    ),
    "overall": report["summary"],
    "category_metrics": category_metrics,
    "latency_statistics": latency_metrics
}

(BASE_DIR / "analysis.json").write_text(
    json.dumps(analysis, indent=4),
    encoding="utf-8"
)

print(json.dumps(analysis, indent=4))
