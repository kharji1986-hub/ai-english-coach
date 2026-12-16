import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

report = json.loads(
    (BASE_DIR / "chat_results.json").read_text()
)

scores = report["summary"]["criterion_scores"]

labels = [
    name.replace("_", " ").title()
    for name in scores
]

values = list(scores.values())

fig, ax = plt.subplots(figsize=(11, 6))

bars = ax.barh(labels, values, color="#2563eb")

ax.set_xlim(0, 5.5)
ax.set_xlabel("Evaluation Score (1-5)")
ax.set_title("AI English Coach - LLM Response Quality")
ax.invert_yaxis()

ax.bar_label(
    bars,
    labels=[f"{value:.2f}/5" for value in values],
    padding=5
)

plt.tight_layout()

plt.savefig(
    BASE_DIR / "chat_quality_chart.png",
    dpi=200
)

plt.close()

print("Chat quality chart generated successfully.")
