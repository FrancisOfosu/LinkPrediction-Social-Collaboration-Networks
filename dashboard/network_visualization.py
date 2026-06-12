import streamlit as st
import pandas as pd
import networkx as nx

from pathlib import Path
from pyvis.network import Network
import streamlit.components.v1 as components


PREDICTIONS_FOLDER = Path("results/predictions")
TRAINING_FOLDER = Path("results/hidden_edges")


def get_score_column(predictions: pd.DataFrame, algorithm: str) -> str:
    if algorithm == "common_neighbors":
        return "common_neighbors_score"
    return "jaccard_score"


def show_network_visualization():

    st.header("Interactive Network Visualization")

    st.markdown("""
    This page builds a live graph from the saved project files.

    - Gray edges show real training links.
    - Red edge shows the predicted link.
    - Orange nodes show shared neighbors.
    """)

    dataset = st.selectbox(
        "Dataset",
        ["facebook", "ca-GrQc", "ca-HepTh"],
        key="network_dataset"
    )

    algorithm = st.selectbox(
        "Algorithm",
        ["common_neighbors", "jaccard"],
        key="network_algorithm"
    )

    prediction_file = (
        PREDICTIONS_FOLDER /
        f"{dataset}_{algorithm}_5.csv"
    )

    training_file = (
        TRAINING_FOLDER /
        f"{dataset}_train_5.csv"
    )

    if not prediction_file.exists():
        st.error(f"Missing {prediction_file}")
        return

    if not training_file.exists():
        st.error(f"Missing {training_file}")
        return

    predictions = pd.read_csv(prediction_file)
    training = pd.read_csv(training_file)

    score_column = get_score_column(predictions, algorithm)

    top_prediction = predictions.iloc[0]

    source = str(int(top_prediction["source"]))
    target = str(int(top_prediction["target"]))
    score = top_prediction[score_column]

    G_train = nx.Graph()

    for _, row in training.iterrows():
        G_train.add_edge(
            str(int(row["source"])),
            str(int(row["target"]))
        )

    if source not in G_train or target not in G_train:
        st.warning("Prediction nodes not found in the training graph.")
        return

    mutual_neighbors = list(
        nx.common_neighbors(
            G_train,
            source,
            target
        )
    )

    st.subheader("Prediction Details")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Source", source)
    col2.metric("Target", target)
    col3.metric("Score", round(float(score), 4))
    col4.metric("Mutual Neighbors", len(mutual_neighbors))

    st.subheader("Interactive Graph")

    net = Network(
        height="700px",
        width="100%",
        bgcolor="#ffffff",
        font_color="black",
        directed=False
    )

    net.barnes_hut()

    net.add_node(
        source,
        label=f"Source\n{source}",
        color="#1f77b4",
        size=35
    )

    net.add_node(
        target,
        label=f"Target\n{target}",
        color="#2ca02c",
        size=35
    )

    net.add_edge(
        source,
        target,
        color="#d62728",
        width=5,
        title=f"Predicted Link | Score: {score}",
        label="PREDICTED"
    )

    for m in mutual_neighbors[:20]:

        net.add_node(
            m,
            label=m,
            color="#ffcc00",
            size=22
        )

        net.add_edge(
            source,
            m,
            color="#999999",
            width=1,
            title="Training link"
        )

        net.add_edge(
            target,
            m,
            color="#999999",
            width=1,
            title="Training link"
        )

    temp_file = "temp_network.html"

    net.save_graph(temp_file)

    with open(temp_file, "r", encoding="utf-8") as html_file:
        components.html(
            html_file.read(),
            height=750
        )

    st.caption(
        "Note: The visualization uses the training graph created after hiding 5% of edges."
    )

    st.subheader("Shared Neighbors Used in the Visualization")

    if mutual_neighbors:
        st.write(mutual_neighbors[:20])
    else:
        st.info("No mutual neighbors found for this top prediction.")