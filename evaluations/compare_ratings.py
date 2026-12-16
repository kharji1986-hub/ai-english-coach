import json
import statistics
from pathlib import Path

BASE = Path(__file__).resolve().parent


def calculate_metrics(human, ai):
    n = len(human)

    if n == 0 or n != len(ai):
        raise ValueError("Invalid rating pairs.")

    exact = sum(
        h == a for h, a in zip(human, ai)
    ) / n

    mae = statistics.mean(
        abs(h - a) for h, a in zip(human, ai)
    )

    observed = sum(
        ((h - a) / 4) ** 2
        for h, a in zip(human, ai)
    ) / n

    expected = sum(
        ((i - j) / 4) ** 2
        * (human.count(i) / n)
        * (ai.count(j) / n)
        for i in range(1, 6)
        for j in range(1, 6)
    )

    kappa = (
        1 - observed / expected
        if expected > 0 else None
    )

    return {
        "rating_pairs": n,
        "exact_agreement_percent": round(exact * 100, 2),
        "mean_absolute_error": round(mae, 4),
        "quadratic_weighted_kappa": (
            round(kappa, 4)
            if kappa is not None else None
        ),
        "human_average": round(statistics.mean(human), 2),
        "ai_average": round(statistics.mean(ai), 2)
    }


def main():
    human_path = BASE / "human_ratings.json"

    if not human_path.exists():
        raise SystemExit(
            "Complete and export human ratings first."
        )

    human_cases = json.loads(human_path.read_text())

    ai_report = json.loads(
        (BASE / "chat_results.json").read_text()
    )

    rubric = json.loads(
        (BASE / "chat_rubric.json").read_text()
    )

    criteria = list(rubric["criteria"])

    ai_cases = {
        case["id"]: case
        for case in ai_report["results"]
        if case["status"] == "SUCCESS"
    }

    human_ids = [case["id"] for case in human_cases]

    if len(human_ids) != len(set(human_ids)):
        raise ValueError("Duplicate human case IDs.")

    if set(human_ids) != set(ai_cases):
        raise ValueError("Evaluation cases do not match.")

    pairs = {
        criterion: {"human": [], "ai": []}
        for criterion in criteria
    }

    for case in human_cases:
        ai_case = ai_cases[case["id"]]

        if case["reply"] != ai_case["reply"]:
            raise ValueError("Response mismatch.")

        for criterion in criteria:
            h = case["scores"][criterion]
            a = ai_case["scores"][criterion]

            if any(
                type(s) is not int or not 1 <= s <= 5
                for s in (h, a)
            ):
                raise ValueError("Invalid rating.")

            pairs[criterion]["human"].append(h)
            pairs[criterion]["ai"].append(a)

    all_human = []
    all_ai = []

    per_criterion = {}

    for criterion, values in pairs.items():
        per_criterion[criterion] = calculate_metrics(
            values["human"], values["ai"]
        )

        all_human.extend(values["human"])
        all_ai.extend(values["ai"])

    report = {
        "total_cases": len(human_cases),
        "overall": calculate_metrics(all_human, all_ai),
        "per_criterion": per_criterion
    }

    (BASE / "agreement_results.json").write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=4))


if __name__ == "__main__":
    main()
