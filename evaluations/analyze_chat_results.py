import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

report = json.loads(
    (BASE_DIR / "chat_results.json").read_text()
)

summary = report["summary"]

weak_cases = []

for result in report["results"]:
    if result["status"] != "SUCCESS":
        continue

    scores = result["scores"]

    weaknesses = {
        criterion: score
        for criterion, score in scores.items()
        if type(score) is int and score < 5
    }

    if weaknesses:
        weak_cases.append({
            "id": result["id"],
            "category": result["category"],
            "message": result["message"],
            "reply": result["reply"],
            "average_score": result["average_score"],
            "weaknesses": weaknesses,
            "reasoning": scores["reasoning"]
        })

analysis = {
    "summary": summary,
    "weak_cases": weak_cases,
    "cases_needing_review": len(weak_cases),
    "judge_model": report["judge_model"],
    "timestamp": report["timestamp"]
}

(BASE_DIR / "chat_analysis.json").write_text(
    json.dumps(analysis, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

print(json.dumps(analysis, indent=4, ensure_ascii=False))
