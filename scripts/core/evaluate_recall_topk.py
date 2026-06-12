import pandas as pd
from pathlib import Path

# -----------------------------
# CONFIGURATION
# -----------------------------
DATASETS = ["facebook", "ca-GrQc", "ca-HepTh"]

ALGORITHMS = {
    "common_neighbors": "Common Neighbors",
    "jaccard": "Jaccard Similarity"
}

TOP_K_VALUES = [100, 500, 1000, 5000]

HIDE_PERCENTAGE = 5

OUTPUT_FILE = "../results/final_tables/recall_results.csv"


# -----------------------------
# HELPER FUNCTION
# -----------------------------
def normalize_edge(a, b):
    a = int(a)
    b = int(b)
    return tuple(sorted((a, b)))


# -----------------------------
# EVALUATION
# -----------------------------
results = []

for dataset in DATASETS:
    hidden_file = f"../results/hidden_edges/{dataset}_hidden_{HIDE_PERCENTAGE}.csv"
    hidden = pd.read_csv(hidden_file)

    hidden_links = set(
        normalize_edge(row["source"], row["target"])
        for _, row in hidden.iterrows()
    )

    total_hidden = len(hidden_links)

    for algorithm_key, algorithm_name in ALGORITHMS.items():
        prediction_file = (
            f"../results/predictions/"
            f"{dataset}_{algorithm_key}_{HIDE_PERCENTAGE}.csv"
        )

        predictions = pd.read_csv(prediction_file)

        row_result = {
            "Dataset": dataset,
            "Algorithm": algorithm_name,
            "Hidden Links": total_hidden
        }

        for k in TOP_K_VALUES:
            top_predictions = predictions.head(k)

            recovered = 0

            for _, row in top_predictions.iterrows():
                edge = normalize_edge(row["source"], row["target"])

                if edge in hidden_links:
                    recovered += 1

            recall = (recovered / total_hidden) * 100

            row_result[f"Recovered@{k}"] = recovered
            row_result[f"Recall@{k}"] = round(recall, 2)

        results.append(row_result)


# -----------------------------
# SAVE RESULTS
# -----------------------------
df = pd.DataFrame(results)

output_path = Path(OUTPUT_FILE)
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\n===== RECALL@K RESULTS =====")
print(df)
print(f"\nSaved to: {output_path}")