import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load results
df = pd.read_csv("../results/final_tables/comparison_results.csv")

# Pivot data
pivot_df = df.pivot(
    index="Dataset",
    columns="Algorithm",
    values="P@100"
)

# Create chart
plt.figure(figsize=(8, 5))
pivot_df.plot(kind="bar")

plt.title("Precision@100 Comparison")
plt.ylabel("Precision (%)")
plt.xlabel("Dataset")
plt.legend(title="Algorithm")
plt.tight_layout()

# Save chart
output_dir = Path("../results/final_tables")
output_file = output_dir / "precision_at_100.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print(f"Chart saved to: {output_file}")