import pandas as pd

hidden = pd.read_csv(
    "../results/hidden_edges/facebook_hidden_5.csv"
)

predictions = pd.read_csv(
    "../results/predictions/facebook_common_neighbors_5.csv"
)

hidden_links = set()

for _, row in hidden.iterrows():
    edge = tuple(
        sorted([str(row["source"]), str(row["target"])])
    )
    hidden_links.add(edge)

print("\n===== TOP RECOVERED HIDDEN LINKS =====\n")

count = 0

for _, row in predictions.iterrows():
    edge = tuple(
        sorted([str(row["source"]), str(row["target"])])
    )

    if edge in hidden_links:
        print(
            f"Source={row['source']} | "
            f"Target={row['target']} | "
            f"Score={row['common_neighbors_score']}"
        )

        count += 1

        if count == 10:
            break