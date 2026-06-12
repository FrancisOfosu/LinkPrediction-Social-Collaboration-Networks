import pandas as pd

DATASET_NAME = "facebook"
HIDE_PERCENTAGE = 5

TOP_K_VALUES = [1000, 2500, 50000]

PREDICTIONS_FILE = (
    f"../results/predictions/"
    f"{DATASET_NAME}_jaccard_{HIDE_PERCENTAGE}.csv"
)

HIDDEN_FILE = (
    f"../results/hidden_edges/"
    f"{DATASET_NAME}_hidden_{HIDE_PERCENTAGE}.csv"
)

predictions = pd.read_csv(PREDICTIONS_FILE)
hidden = pd.read_csv(HIDDEN_FILE)

hidden_links = set()

for _, row in hidden.iterrows():
    node1 = str(min(row["source"], row["target"]))
    node2 = str(max(row["source"], row["target"]))
    hidden_links.add((node1, node2))

print("\n===== JACCARD SIMILARITY TOP-K EVALUATION =====")

for k in TOP_K_VALUES:
    top_predictions = predictions.head(k)
    matches = 0

    for _, row in top_predictions.iterrows():
        node1 = str(min(row["source"], row["target"]))
        node2 = str(max(row["source"], row["target"]))

        if (node1, node2) in hidden_links:
            matches += 1

    precision = (matches / k) * 100

    print(
        f"Top {k}: "
        f"{matches} hidden links recovered | "
        f"Precision@{k} = {precision:.2f}%"
    )