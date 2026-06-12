import streamlit as st


def show_overview():

    st.header("Project Overview")

    # KPI SECTION
    st.subheader("Project Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Datasets",
        "3"
    )

    col2.metric(
        "Algorithms",
        "2"
    )

    col3.metric(
        "Total Nodes",
        "19,155"
    )

    col4.metric(
        "Total Relationships",
        "128,691"
    )

    st.divider()

    st.markdown("""
    ## Link Prediction in Social and Collaboration Networks

    This project compares two neighborhood-based link prediction algorithms:

    - **Common Neighbors**
    - **Jaccard Similarity**

    using three SNAP datasets:

    - **Facebook**
    - **CA-GrQc**
    - **CA-HepTh**

    ### Project Objective

    Predict missing links in social and collaboration networks and evaluate
    algorithm performance using Precision@K and Recall@K metrics.

    ### Methodology

    1. Import graph datasets.
    2. Generate synthetic user profiles.
    3. Hide 5% of existing edges.
    4. Run Common Neighbors.
    5. Run Jaccard Similarity.
    6. Evaluate predictions using Precision@K.
    7. Evaluate predictions using Recall@K.
    8. Visualize results in Neo4j.
    9. Present findings through Streamlit.
    """)

    st.divider()

    st.subheader("Technologies Used")

    st.markdown("""
    - Python
    - Pandas
    - NetworkX
    - Neo4j
    - Streamlit
    - SNAP Datasets
    """)

    st.divider()

    st.subheader("Datasets Used")

    st.markdown("""
    | Dataset | Nodes | Relationships |
    |----------|--------:|--------:|
    | Facebook | 4,039 | 88,234 |
    | CA-GrQc | 5,241 | 14,484 |
    | CA-HepTh | 9,875 | 25,973 |
    | **TOTAL** | **19,155** | **128,691** |
    """)