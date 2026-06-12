import pandas as pd
from pathlib import Path

# -----------------------------
# RESULTS DATA
# -----------------------------
results = [
    ["Facebook", "Common Neighbors", 91.00, 66.40, 47.80, 22.26],
    ["Facebook", "Jaccard Similarity", 2.00, 15.60, 33.50, 20.62],

    ["CA-GrQc", "Common Neighbors", 95.00, 46.00, 26.80, 7.74],
    ["CA-GrQc", "Jaccard Similarity", 12.00, 11.80, 27.90, 7.90],

    ["CA-HepTh", "Common Neighbors", 85.00, 34.60, 21.40, 8.64],
    ["CA-HepTh", "Jaccard Similarity", 10.00, 6.60, 14.60, 5.16]
]

# -----------------------------
# CREATE DATAFRAME
# -----------------------------
df = pd.DataFrame(
    results,
    columns=[
        "Dataset",
        "Algorithm",
        "P@100",
        "P@500",
        "P@1000",
        "P@5000"
    ]
)

# -----------------------------
# SAVE FILE
# -----------------------------
output_dir = Path("../results/final_tables")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "comparison_results.csv"

df.to_csv(output_file, index=False)

# -----------------------------
# DISPLAY RESULTS
# -----------------------------
print("\n===== COMPARISON TABLE CREATED =====")
print(df)
print(f"\nSaved to: {output_file}")