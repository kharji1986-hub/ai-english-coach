import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent

report = json.loads(
    (BASE / "agreement_results.json").read_text()
)

criteria = report["per_criterion"]

labels = [
    name.replace("_", " ").title()
    for name in criteria
]

human = [
    item["human_average"]
    for item in criteria.values()
]

ai = [
    item["ai_average"]
    for item in criteria.values()
]

positions = list(range(len(labels)))
width = 0.35

fig, ax = plt.subplots(figsize=(12, 6))

bars1 = ax.barh(
    [p - width / 2 for p in positions],
    human,
    height=width,
    label="Human",
    color="#2563eb"
)

bars2 = ax.barh(
    [p + width / 2 for p in positions],
    ai,
    height=width,
    label="AI Judge",
    color="#16a34a"
)

ax.set_yticks(positions, labels)
ax.set_xlim(0, 5.6)
ax.set_xlabel("Average Score (1-5)")
ax.set_title("Human vs AI Response Evaluation")
ax.invert_yaxis()
ax.legend()

ax.bar_label(bars1, fmt="%.2f", padding=4)
ax.bar_label(bars2, fmt="%.2f", padding=4)

plt.tight_layout()

plt.savefig(
    BASE / "agreement_chart.png",
    dpi=200
)

plt.close()

print("Agreement chart generated successfully.")
