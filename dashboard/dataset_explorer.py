import streamlit as st
import pandas as pd
from pathlib import Path


DATASET_SUMMARY = Path("results/dashboard_assets/dataset_summary.csv")


def show_dataset_explorer():
    st.header("Dataset Explorer")

    if not DATASET_SUMMARY.exists():
        st.error(f"Missing file: {DATASET_SUMMARY}")
        return

    df = pd.read_csv(DATASET_SUMMARY)

    st.subheader("Dataset Summary")
    st.dataframe(df, use_container_width=True)

    dataset = st.selectbox(
        "Select dataset",
        df["Dataset"].tolist()
    )

    selected = df[df["Dataset"] == dataset].iloc[0]

    st.subheader(f"{dataset} Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Nodes", int(selected["Nodes"]))
    col2.metric("Edges", int(selected["Edges"]))
    col3.metric("Hidden Edges", int(selected["Hidden_Edges"]))
    col4.metric("Training Edges", int(selected["Training_Edges"]))