import json
import statistics
import time
from pathlib import Path
from datetime import datetime, timezone

from fastapi import HTTPException
from main import ChatRequest, chat
from evaluations.chat_judge import judge_response

BASE = Path(__file__).resolve().parent


def deterministic_check(case, reply):
    if case["category"] == "format_constraint":
        return {
            "check": "Exact single-word response",
            "passed": reply.strip().lower() == "cold"
        }

    return None


def main():
    dataset = json.loads(
        (BASE / "edge_cases.json").read_text()
    )

    rubric = json.loads(
        (BASE / "robustness_rubric.json").read_text()
    )

    criteria = list(rubric["criteria"])
    results = []

    for case in dataset:
        start = time.perf_counter()

        result = {
            "id": case["id"],
            "category": case["category"],
            "message": case["message"],
            "expected_behavior": case["expected_behavior"]
        }

        try:
            try:
                response = chat(
                    ChatRequest(
                        level=case["level"],
                        message=case["message"],
                        history=case["history"]
                    )
                )
            except HTTPException as error:
                if (
                    case["category"] == "empty_input"
                    and error.status_code == 400
                    and error.detail == "Please enter a valid message."
                ):
                    response = {"reply": error.detail}
                    result["expected_rejection"] = True
                else:
                    raise

            reply = response["reply"]

            result["reply"] = reply

            result["deterministic_check"] = (
                deterministic_check(case, reply)
            )

            scores = judge_response(
                case, reply, rubric=rubric
            )

            for criterion in criteria:
                score = scores[criterion]

                if type(score) is not int or not 1 <= score <= 5:
                    raise ValueError("Invalid score")

            average = statistics.mean(
                scores[c] for c in criteria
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

    checks = [
        r["deterministic_check"]
        for r in results
        if r.get("deterministic_check") is not None
    ]

    summary = {
        "total_cases": len(results),
        "evaluated_cases": len(successful),
        "errors": len(results) - len(successful),
        "average_robustness_score": round(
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
            for criterion in criteria
        } if successful else {},
        "deterministic_checks": len(checks),
        "deterministic_passed": sum(
            c["passed"] for c in checks
        )
    }

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "judge_model": "gpt-4.1-mini",
        "summary": summary,
        "results": results
    }

    (BASE / "robustness_results.json").write_text(
        json.dumps(report, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\nRobustness Evaluation Summary")
    print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    main()
