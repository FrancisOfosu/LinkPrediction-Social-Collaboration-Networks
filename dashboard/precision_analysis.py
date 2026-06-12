import streamlit as st
import pandas as pd
from pathlib import Path

PRECISION_FILE = Path(
    "results/dashboard_assets/comparison_results.csv"
)

CHART_FOLDER = Path(
    "results/dashboard_assets"
)


def show_precision_analysis():

    st.header("Precision Analysis")

    if not PRECISION_FILE.exists():
        st.error(f"Missing file: {PRECISION_FILE}")
        return

    df = pd.read_csv(PRECISION_FILE)

    st.subheader("Precision Results Table")
    st.dataframe(df, use_container_width=True)

    dataset = st.selectbox(
        "Select Dataset",
        df["Dataset"].unique(),
        key="precision_dataset"
    )

    filtered = df[df["Dataset"] == dataset]

    st.subheader(f"{dataset} Results")
    st.dataframe(filtered, use_container_width=True)

    st.subheader("Precision Charts")

    charts = [
        "precision_at_100.png",
        "precision_at_500.png",
        "precision_at_1000.png",
        "precision_at_5000.png"
    ]

    for chart in charts:

        chart_path = CHART_FOLDER / chart

        if chart_path.exists():
            st.image(
                str(chart_path),
                caption=chart,
                use_container_width=True
            )