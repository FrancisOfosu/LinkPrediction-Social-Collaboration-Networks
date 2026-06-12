import pandas as pd

datasets = [
    "facebook",
    "ca-GrQc",
    "ca-HepTh"
]

algorithms = [
    ("common_neighbors", "common_neighbors_score"),
    ("jaccard", "jaccard_score")
]

def normalize_edge(a, b):
    a = int(a)
    b = int(b)
    return tuple(sorted((a, b)))

for dataset in datasets:

    print("\n" + "=" * 70)
    print(f"DATASET: {dataset}")
    print("=" * 70)

    hidden = pd.read_csv(
        f"../results/hidden_edges/{dataset}_hidden_5.csv"
    )

    hidden_links = set()

    for _, row in hidden.iterrows():
        edge = normalize_edge(row["source"], row["target"])
        hidden_links.add(edge)

    for algorithm, score_column in algorithms:

        predictions = pd.read_csv(
            f"../results/predictions/{dataset}_{algorithm}_5.csv"
        )

        best_match = None

        for _, row in predictions.iterrows():
            edge = normalize_edge(row["source"], row["target"])

            if edge in hidden_links:
                best_match = row
                break

        print(f"\nAlgorithm: {algorithm}")

        if best_match is not None:
            print(f"Source: {best_match['source']}")
            print(f"Target: {best_match['target']}")
            print(f"Score: {best_match[score_column]}")
        else:
            print("No recovered hidden link found.")