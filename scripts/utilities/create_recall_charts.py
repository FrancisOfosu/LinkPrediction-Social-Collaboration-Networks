import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# LOAD RECALL RESULTS
# -----------------------------
df = pd.read_csv("../results/final_tables/recall_results.csv")

# -----------------------------
# OUTPUT DIRECTORY
# -----------------------------
output_dir = Path("../results/final_tables")
output_dir.mkdir(parents=True, exist_ok=True)

# -----------------------------
# RECALL METRICS
# -----------------------------
metrics = [
    "Recall@100",
    "Recall@500",
    "Recall@1000",
    "Recall@5000"
]

# -----------------------------
# CREATE CHARTS
# -----------------------------
for metric in metrics:
    pivot_df = df.pivot(
        index="Dataset",
        columns="Algorithm",
        values=metric
    )

    plt.figure(figsize=(8, 5))
    pivot_df.plot(kind="bar")

    plt.title(f"{metric} Comparison")
    plt.ylabel("Recall (%)")
    plt.xlabel("Dataset")
    plt.legend(title="Algorithm")
    plt.tight_layout()

    filename = metric.lower().replace("@", "_at_") + ".png"
    output_file = output_dir / filename

    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Chart saved to: {output_file}")