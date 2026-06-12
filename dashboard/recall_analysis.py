import streamlit as st
import pandas as pd
from pathlib import Path

RECALL_FILE = Path(
    "results/dashboard_assets/recall_results.csv"
)

CHART_FOLDER = Path(
    "results/dashboard_assets"
)


def show_recall_analysis():

    st.header("Recall Analysis")

    if not RECALL_FILE.exists():
        st.error(f"Missing file: {RECALL_FILE}")
        return

    df = pd.read_csv(RECALL_FILE)

    st.subheader("Recall Results Table")
    st.dataframe(df, use_container_width=True)

    dataset = st.selectbox(
        "Select Dataset",
        df["Dataset"].unique(),
        key="recall_dataset"
    )

    filtered = df[df["Dataset"] == dataset]

    st.subheader(f"{dataset} Results")
    st.dataframe(filtered, use_container_width=True)

    st.subheader("Recall Charts")

    charts = [
        "recall_at_100.png",
        "recall_at_500.png",
        "recall_at_1000.png",
        "recall_at_5000.png"
    ]

    for chart in charts:

        chart_path = CHART_FOLDER / chart

        if chart_path.exists():
            st.image(
                str(chart_path),
                caption=chart,
                use_container_width=True
            )