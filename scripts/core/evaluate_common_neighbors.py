import pandas as pd

# -----------------------------
# CONFIGURATION
# -----------------------------
DATASET_NAME = "facebook"
HIDE_PERCENTAGE = 5

PREDICTIONS_FILE = (
    f"../results/predictions/"
    f"{DATASET_NAME}_common_neighbors_{HIDE_PERCENTAGE}.csv"
)

HIDDEN_FILE = (
    f"../results/hidden_edges/"
    f"{DATASET_NAME}_hidden_{HIDE_PERCENTAGE}.csv"
)

# -----------------------------
# LOAD FILES
# -----------------------------
predictions = pd.read_csv(PREDICTIONS_FILE)
hidden = pd.read_csv(HIDDEN_FILE)

# -----------------------------
# NORMALIZE EDGE REPRESENTATION
# -----------------------------
hidden_edges = set()

for _, row in hidden.iterrows():

    node1 = str(min(row["source"], row["target"]))
    node2 = str(max(row["source"], row["target"]))

    hidden_edges.add((node1, node2))

# -----------------------------
# CHECK RECOVERY
# -----------------------------
recovered = 0

for _, row in predictions.iterrows():

    node1 = str(min(row["source"], row["target"]))
    node2 = str(max(row["source"], row["target"]))

    if (node1, node2) in hidden_edges:
        recovered += 1

# -----------------------------
# RESULTS
# -----------------------------
total_hidden = len(hidden_edges)

recovery_rate = (
    recovered / total_hidden * 100
)

print("\n===== COMMON NEIGHBORS EVALUATION =====")
print(f"Hidden links: {total_hidden}")
print(f"Recovered hidden links: {recovered}")
print(f"Recovery Rate: {recovery_rate:.2f}%")