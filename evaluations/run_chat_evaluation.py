import json
import time
import statistics
from pathlib import Path
from datetime import datetime, timezone

from main import ChatRequest, chat
from evaluations.chat_judge import judge_response, CRITERIA

BASE_DIR = Path(__file__).resolve().parent


def run_chat_evaluation():
    dataset = json.loads(
        (BASE_DIR / "chat_dataset.json").read_text()
    )

    results = []

    for case in dataset:
        start = time.perf_counter()

        result = {
            "id": case["id"],
            "category": case["category"],
            "level": case["level"],
            "message": case["message"],
            "expected_behavior": case["expected_behavior"]
        }

        try:
            response = chat(
                ChatRequest(
                    level=case["level"],
                    message=case["message"],
                    history=case["history"]
                )
            )

            reply = response["reply"]
            result["reply"] = reply

            scores = judge_response(case, reply)

            for criterion in CRITERIA:
                score = scores[criterion]
                if type(score) is not int or not 1 <= score <= 5:
                    raise ValueError("Invalid evaluation score")

            average = statistics.mean(
                scores[c] for c in CRITERIA
            )

            result.update({
                "scores": scores,
                "average_score": round(average, 2),
                "status": "SUCCESS"
            })

            print(f"{case['id']}: {average:.2f}/5")

        except Exception as error:
            result.update({
                "status": "ERROR",
                "error": type(error).__name__
            })

            print(f"{case['id']}: ERROR")

        result["latency_seconds"] = round(
            time.perf_counter() - start, 3
        )

        results.append(result)

    successful = [
        r for r in results
        if r["status"] == "SUCCESS"
    ]

    summary = {
        "total_cases": len(results),
        "evaluated_cases": len(successful),
        "errors": len(results) - len(successful),
        "average_quality_score": round(
            statistics.mean(
                r["average_score"] for r in successful
            ), 2
        ) if successful else None,
        "criterion_scores": {
            criterion: round(
                statistics.mean(
                    r["scores"][criterion]
                    for r in successful
                ), 2
            )
            for criterion in CRITERIA
        } if successful else {}
    }

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "judge_model": "gpt-4.1-mini",
        "summary": summary,
        "results": results
    }

    (BASE_DIR / "chat_results.json").write_text(
        json.dumps(report, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\nChat Evaluation Summary")
    print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    run_chat_evaluation()
