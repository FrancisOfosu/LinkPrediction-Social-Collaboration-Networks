import streamlit as st
import pandas as pd
from pathlib import Path

PREDICTIONS_FOLDER = Path("results/predictions")
HIDDEN_FOLDER = Path("results/hidden_edges")


def normalize_edge(a, b):
    return tuple(sorted((int(a), int(b))))


def show_live_demo():

    st.header("Live Link Prediction Demonstration")

    dataset = st.selectbox(
        "Dataset",
        ["facebook", "ca-GrQc", "ca-HepTh"]
    )

    algorithm = st.selectbox(
        "Algorithm",
        ["common_neighbors", "jaccard"]
    )

    k = st.selectbox(
        "Top K",
        [100, 500, 1000, 5000]
    )

    prediction_file = (
        PREDICTIONS_FOLDER /
        f"{dataset}_{algorithm}_5.csv"
    )

    hidden_file = (
        HIDDEN_FOLDER /
        f"{dataset}_hidden_5.csv"
    )

    if not prediction_file.exists():
        st.error(f"Missing {prediction_file}")
        return

    if not hidden_file.exists():
        st.error(f"Missing {hidden_file}")
        return

    predictions = pd.read_csv(prediction_file)
    hidden = pd.read_csv(hidden_file)

    hidden_links = set(
        normalize_edge(row["source"], row["target"])
        for _, row in hidden.iterrows()
    )

    top_predictions = predictions.head(k)

    recovered = []

    for _, row in top_predictions.iterrows():

        edge = normalize_edge(
            row["source"],
            row["target"]
        )

        if edge in hidden_links:
            recovered.append(row)

    recovered_count = len(recovered)

    precision = (
        recovered_count / k
    ) * 100

    recall = (
        recovered_count /
        len(hidden_links)
    ) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Recovered Hidden Links",
        recovered_count
    )

    col2.metric(
        "Precision",
        f"{precision:.2f}%"
    )

    col3.metric(
        "Recall",
        f"{recall:.2f}%"
    )

    st.subheader("Top Predictions")

    st.dataframe(
        top_predictions.head(20),
        use_container_width=True
    )

    if recovered:

        first = recovered[0]

        st.subheader(
            "Example Recovered Hidden Link"
        )

        st.write(
            f"Source: {int(first['source'])}"
        )

        st.write(
            f"Target: {int(first['target'])}"
        )

        score_column = (
            "score"
            if "score" in first.index
            else top_predictions.columns[-1]
        )

        st.write(
            f"Score: {first[score_column]}"
        )