import pandas as pd
import random
from pathlib import Path

# Ensures the same synthetic profiles are generated every time
random.seed(42)

# --------------------------------
# DATASETS
# --------------------------------
datasets = {
    "facebook": "../datasets/facebook_combined.txt",
    "ca-GrQc": "../datasets/ca-GrQc.txt",
    "ca-HepTh": "../datasets/ca-HepTh.txt"
}

interest_pool = ["Sports", "Music", "Science"]

# --------------------------------
# PROCESS EACH DATASET
# --------------------------------
for dataset_name, dataset_file in datasets.items():

    print(f"\nProcessing {dataset_name}...")

    # Read SNAP edge list
    edges = pd.read_csv(
        dataset_file,
        sep=r"\s+",
        comment="#",
        header=None,
        names=["source", "target"]
    )

    # Remove self-loops
    edges = edges[edges["source"] != edges["target"]]

    # Normalize undirected edges:
    # for example, (10, 5) becomes (5, 10)
    edges["node1"] = edges[["source", "target"]].min(axis=1)
    edges["node2"] = edges[["source", "target"]].max(axis=1)

    # Remove duplicate reverse edges
    edges = edges[["node1", "node2"]].drop_duplicates()

    # Rename columns for Neo4j import
    edges = edges.rename(columns={
        "node1": "source",
        "node2": "target"
    })

    # Extract unique users/nodes
    users = pd.unique(
        pd.concat([edges["source"], edges["target"]])
    )

    # Generate synthetic user profiles
    user_records = []

    for user in users:
        num_interests = random.randint(1, 2)
        interests = random.sample(interest_pool, num_interests)

        user_records.append({
            "userId": user,
            "interests": ";".join(interests)
        })

    users_df = pd.DataFrame(user_records)

    # Create output folder
    output_folder = Path(
        f"../datasets/processed/{dataset_name}"
    )

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    # Export users and relationships
    users_df.to_csv(
        output_folder / "users.csv",
        index=False
    )

    edges.to_csv(
        output_folder / "relationships.csv",
        index=False
    )

    print(
        f"Users: {len(users_df)} | "
        f"Relationships: {len(edges)}"
    )

print("\nAll datasets processed successfully.")