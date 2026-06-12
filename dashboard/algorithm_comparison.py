import streamlit as st
import pandas as pd
from pathlib import Path


PRECISION_FILE = Path("results/dashboard_assets/comparison_results.csv")
RECALL_FILE = Path("results/dashboard_assets/recall_results.csv")


DATASET_NAME_MAP = {
    "facebook": "Facebook",
    "ca-GrQc": "CA-GrQc",
    "ca-HepTh": "CA-HepTh"
}


def normalize_dataset_name(name):
    return DATASET_NAME_MAP.get(name, name)


def show_algorithm_comparison():

    st.header("Algorithm Comparison")

    if not PRECISION_FILE.exists():
        st.error(f"Missing file: {PRECISION_FILE}")
        return

    if not RECALL_FILE.exists():
        st.error(f"Missing file: {RECALL_FILE}")
        return

    precision_df = pd.read_csv(PRECISION_FILE)
    recall_df = pd.read_csv(RECALL_FILE)

    precision_df["Dataset"] = precision_df["Dataset"].apply(normalize_dataset_name)
    recall_df["Dataset"] = recall_df["Dataset"].apply(normalize_dataset_name)

    dataset = st.selectbox(
        "Select Dataset",
        sorted(precision_df["Dataset"].unique()),
        key="comparison_dataset"
    )

    precision_selected = precision_df[
        precision_df["Dataset"] == dataset
    ]

    recall_selected = recall_df[
        recall_df["Dataset"] == dataset
    ]

    st.subheader(f"{dataset}: Precision@K")

    precision_table = precision_selected.set_index("Algorithm")[
        ["P@100", "P@500", "P@1000", "P@5000"]
    ]

    st.dataframe(
        precision_table,
        use_container_width=True
    )

    st.subheader(f"{dataset}: Recall@K")

    recall_table = recall_selected.set_index("Algorithm")[
        ["Recall@100", "Recall@500", "Recall@1000", "Recall@5000"]
    ]

    st.dataframe(
        recall_table,
        use_container_width=True
    )

    if recall_selected.empty or precision_selected.empty:
        st.warning("No matching precision or recall data found for this dataset.")
        return

    st.subheader("Best Algorithm Summary")

    best_precision_100 = precision_selected.loc[
        precision_selected["P@100"].idxmax()
    ]

    best_recall_5000 = recall_selected.loc[
        recall_selected["Recall@5000"].idxmax()
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Best Precision@100",
        best_precision_100["Algorithm"],
        f"{best_precision_100['P@100']}%"
    )

    col2.metric(
        "Best Recall@5000",
        best_recall_5000["Algorithm"],
        f"{best_recall_5000['Recall@5000']}%"
    )

    st.markdown("""
    ### Interpretation

    - **Precision@K** shows how many of the top predictions were correct.
    - **Recall@K** shows how many hidden links were recovered overall.
    - Common Neighbors is usually stronger for highly ranked recommendations.
    - Jaccard Similarity may become competitive when larger candidate sets are considered.
    """)