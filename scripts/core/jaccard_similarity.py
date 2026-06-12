import pandas as pd
from collections import defaultdict
from pathlib import Path

# -----------------------------
# CONFIGURATION
# -----------------------------
DATASET_NAME = "ca-HepTh"
HIDE_PERCENTAGE = 5

TRAIN_FILE = f"../results/hidden_edges/{DATASET_NAME}_train_{HIDE_PERCENTAGE}.csv"
OUTPUT_FILE = f"../results/predictions/{DATASET_NAME}_jaccard_{HIDE_PERCENTAGE}.csv"

Path("../results/predictions").mkdir(parents=True, exist_ok=True)

# -----------------------------
# LOAD TRAINING EDGES
# -----------------------------
edges = pd.read_csv(TRAIN_FILE)

# -----------------------------
# BUILD UNDIRECTED GRAPH
# -----------------------------
neighbors = defaultdict(set)

for _, row in edges.iterrows():
    source = str(row["source"])
    target = str(row["target"])

    neighbors[source].add(target)
    neighbors[target].add(source)

# -----------------------------
# JACCARD SIMILARITY LINK PREDICTION
# -----------------------------
predictions = {}

for user in neighbors:
    user_neighbors = neighbors[user]

    # Candidate links are friends-of-friends
    candidates = set()

    for friend in user_neighbors:
        candidates.update(neighbors[friend])

    # Remove self and already-connected users
    candidates.discard(user)
    candidates = candidates - user_neighbors

    for candidate in candidates:
        node1, node2 = sorted([user, candidate])
        pair = (node1, node2)

        if pair not in predictions:
            n1 = neighbors[node1]
            n2 = neighbors[node2]

            intersection = n1.intersection(n2)
            union = n1.union(n2)

            if len(union) > 0:
                score = len(intersection) / len(union)

                if score > 0:
                    predictions[pair] = score

# -----------------------------
# SAVE RANKED PREDICTIONS
# -----------------------------
prediction_records = []

for (node1, node2), score in predictions.items():
    prediction_records.append({
        "source": node1,
        "target": node2,
        "jaccard_score": score
    })

predictions_df = pd.DataFrame(prediction_records)

predictions_df = predictions_df.sort_values(
    by="jaccard_score",
    ascending=False
)

predictions_df.to_csv(OUTPUT_FILE, index=False)

print("Jaccard Similarity prediction completed successfully.")
print(f"Dataset: {DATASET_NAME}")
print(f"Training edges: {len(edges)}")
print(f"Predicted candidate links: {len(predictions_df)}")
print(f"Output file: {OUTPUT_FILE}")