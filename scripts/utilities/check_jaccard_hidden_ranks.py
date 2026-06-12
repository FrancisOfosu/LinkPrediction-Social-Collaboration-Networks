import pandas as pd

DATASET_NAME = "facebook"
HIDE_PERCENTAGE = 5

PREDICTIONS_FILE = f"../results/predictions/{DATASET_NAME}_jaccard_{HIDE_PERCENTAGE}.csv"
HIDDEN_FILE = f"../results/hidden_edges/{DATASET_NAME}_hidden_{HIDE_PERCENTAGE}.csv"

predictions = pd.read_csv(PREDICTIONS_FILE)
hidden = pd.read_csv(HIDDEN_FILE)

def normalize_edge(a, b):
    a = int(a)
    b = int(b)
    return tuple(sorted((a, b)))

hidden_links = set(
    normalize_edge(row["source"], row["target"])
    for _, row in hidden.iterrows()
)

hidden_ranks = []

for index, row in predictions.iterrows():
    edge = normalize_edge(row["source"], row["target"])

    if edge in hidden_links:
        hidden_ranks.append(index + 1)

print("\n===== JACCARD HIDDEN LINK RANK CHECK =====")
print(f"Total hidden links: {len(hidden_links)}")
print(f"Hidden links found anywhere in predictions: {len(hidden_ranks)}")

if hidden_ranks:
    print(f"First hidden link appears at rank: {min(hidden_ranks)}")
    print(f"Median hidden link rank: {pd.Series(hidden_ranks).median()}")
    print(f"Last hidden link appears at rank: {max(hidden_ranks)}")
else:
    print("No hidden links found in Jaccard predictions.")