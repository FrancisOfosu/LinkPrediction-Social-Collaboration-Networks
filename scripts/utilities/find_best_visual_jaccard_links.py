import pandas as pd
import networkx as nx

DATASETS = [
    "facebook",
    "ca-GrQc",
    "ca-HepTh"
]

for dataset in DATASETS:

    print("\n" + "=" * 70)
    print(f"DATASET: {dataset}")
    print("=" * 70)

    hidden = pd.read_csv(
        f"../results/hidden_edges/{dataset}_hidden_5.csv"
    )

    predictions = pd.read_csv(
        f"../results/predictions/{dataset}_jaccard_5.csv"
    )

    training = pd.read_csv(
        f"../results/training_edges/{dataset}_training_5.csv"
    )

    G = nx.Graph()

    for _, row in training.iterrows():
        G.add_edge(
            str(row["source"]),
            str(row["target"])
        )

    hidden_links = set()

    for _, row in hidden.iterrows():
        edge = tuple(
            sorted([
                str(row["source"]),
                str(row["target"])
            ])
        )
        hidden_links.add(edge)

    candidates = []

    for _, row in predictions.iterrows():

        source = str(int(row["source"]))
        target = str(int(row["target"]))

        edge = tuple(sorted([source, target]))

        if edge not in hidden_links:
            continue

        if source not in G or target not in G:
            continue

        mutual_neighbors = len(
            list(
                nx.common_neighbors(
                    G,
                    source,
                    target
                )
            )
        )

        candidates.append({
            "source": source,
            "target": target,
            "jaccard": row["jaccard_score"],
            "mutual_neighbors": mutual_neighbors
        })

    candidates = sorted(
        candidates,
        key=lambda x: (
            x["mutual_neighbors"],
            x["jaccard"]
        ),
        reverse=True
    )

    print("\nTop Visual Candidates:\n")

    for row in candidates[:10]:

        print(
            f"{row['source']} -> {row['target']} | "
            f"Jaccard={row['jaccard']:.4f} | "
            f"MutualNeighbors={row['mutual_neighbors']}"
        )