import pandas as pd
from pathlib import Path

# -----------------------------
# CONFIGURATION
# -----------------------------
DATASET_NAME = "ca-HepTh"
HIDE_PERCENTAGE = 5
RANDOM_SEED = 42

INPUT_FILE = f"../datasets/processed/{DATASET_NAME}/relationships.csv"

TRAIN_OUTPUT = f"../results/hidden_edges/{DATASET_NAME}_train_{HIDE_PERCENTAGE}.csv"
HIDDEN_OUTPUT = f"../results/hidden_edges/{DATASET_NAME}_hidden_{HIDE_PERCENTAGE}.csv"

Path("../results/hidden_edges").mkdir(parents=True, exist_ok=True)

# -----------------------------
# READ RELATIONSHIPS
# -----------------------------
edges = pd.read_csv(INPUT_FILE)

# -----------------------------
# SAMPLE HIDDEN EDGES
# -----------------------------
hidden_edges = edges.sample(
    frac=HIDE_PERCENTAGE / 100,
    random_state=RANDOM_SEED
)

# Training graph = original graph minus hidden edges
train_edges = edges.drop(hidden_edges.index)

# -----------------------------
# SAVE OUTPUTS
# -----------------------------
train_edges.to_csv(TRAIN_OUTPUT, index=False)
hidden_edges.to_csv(HIDDEN_OUTPUT, index=False)

print("Edge hiding completed successfully.")
print(f"Dataset: {DATASET_NAME}")
print(f"Original edges: {len(edges)}")
print(f"Training edges: {len(train_edges)}")
print(f"Hidden edges: {len(hidden_edges)}")
print(f"Hidden percentage: {HIDE_PERCENTAGE}%")