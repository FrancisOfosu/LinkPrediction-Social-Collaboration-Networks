import pandas as pd

# -----------------------------
# CONFIGURATION
# -----------------------------
DATASET_NAME = "ca-HepTh"
HIDE_PERCENTAGE = 5

TOP_K_VALUES = [100, 500, 1000, 5000]

PREDICTIONS_FILE = (
    f"../results/predictions/"
    f"{DATASET_NAME}_common_neighbors_{HIDE_PERCENTAGE}.csv"
)

HIDDEN_FILE = (
    f"../results/hidden_edges/"
    f"{DATASET_NAME}_hidden_{HIDE_PERCENTAGE}.csv"
)

# -----------------------------
# LOAD DATA
# -----------------------------
predictions = pd.read_csv(PREDICTIONS_FILE)

hidden = pd.read_csv(HIDDEN_FILE)

# -----------------------------
# NORMALIZE HIDDEN LINKS
# -----------------------------
hidden_links = set()

for _, row in hidden.iterrows():

    node1 = str(min(row["source"], row["target"]))
    node2 = str(max(row["source"], row["target"]))

    hidden_links.add((node1, node2))

# -----------------------------
# EVALUATE TOP-K
# -----------------------------
print("\n===== COMMON NEIGHBORS TOP-K EVALUATION =====")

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