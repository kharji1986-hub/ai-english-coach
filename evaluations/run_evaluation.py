import json
import re
import time
from pathlib import Path

from main import GrammarRequest, check_grammar

BASE_DIR = Path(__file__).resolve().parent


def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text.rstrip(".!?")


def run_evaluation():
    dataset = json.loads(
        (BASE_DIR / "dataset.json").read_text(encoding="utf-8")
    )

    results = []

    for case in dataset:
        start = time.perf_counter()

        result = {
            "id": case["id"],
            "category": case["category"],
            "input": case["input"],
            "expected": case["expected"]
        }

        try:
            response = check_grammar(
                GrammarRequest(text=case["input"])
            )

            actual = response["corrected"]

            passed = (
                normalize(actual)
                == normalize(case["expected"])
            )

            result.update({
                "actual": actual,
                "status": "PASS" if passed else "FAIL"
            })

        except Exception as error:
            result.update({
                "actual": None,
                "status": "ERROR",
                "error": type(error).__name__
            })

        result["latency_seconds"] = round(
            time.perf_counter() - start, 3
        )

        results.append(result)

        print(f"{case['id']}: {result['status']}")

    total = len(results)
    passed = sum(r["status"] == "PASS" for r in results)
    failed = sum(r["status"] == "FAIL" for r in results)
    errors = sum(r["status"] == "ERROR" for r in results)

    summary = {
        "total_cases": total,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "accuracy_percent": round(passed / total * 100, 2),
        "average_latency_seconds": round(
            sum(r["latency_seconds"] for r in results) / total, 3
        )
    }

    report = {
        "summary": summary,
        "results": results
    }

    (BASE_DIR / "results.json").write_text(
        json.dumps(report, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\nEvaluation Summary")
    print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    run_evaluation()
