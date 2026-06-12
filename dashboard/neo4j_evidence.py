import streamlit as st
from pathlib import Path


ASSETS = Path("results/dashboard_assets")


def show_neo4j_evidence():

    st.header("Neo4j Visual Evidence")

    st.markdown("""
    These screenshots were generated directly from Neo4j and provide
    visual validation of the predicted links and their surrounding
    network context.
    """)

    prediction_images = [
        "facebook_common_neighbors_predicted_link.jpg",
        "facebook_jaccard_predicted_link.jpg",
        "grqc_common_neighbors_predicted_link.jpg",
        "grqc_jaccard_predicted_link.jpg",
        "hepth_common_neighbors_predicted_link.jpg",
        "hepth_jaccard_predicted_link.jpg"
    ]

    context_images = [
        "facebook_common_neighbors_context_graph.jpg",
        "facebook_jaccard_context_graph.jpg",
        "grqc_common_neighbors_context_graph.jpg",
        "grqc_jaccard_context_graph.jpg",
        "hepth_common_neighbors_context_graph.jpg",
        "hepth_jaccard_context_graph.jpg"
    ]

    st.subheader("Predicted Links")

    for img in prediction_images:
        path = ASSETS / img

        if path.exists():
            st.image(
                str(path),
                caption=img,
                use_container_width=True
            )

    st.subheader("Prediction Context Graphs")

    for img in context_images:
        path = ASSETS / img

        if path.exists():
            st.image(
                str(path),
                caption=img,
                use_container_width=True
            )

    st.subheader("Combined Context Graphs")

    combined = [
        "grqc_all_predictions_context_graph.jpg",
        "hepth_all_predictions_context_graph.jpg"
    ]

    for img in combined:
        path = ASSETS / img

        if path.exists():
            st.image(
                str(path),
                caption=img,
                use_container_width=True
            )