import streamlit as st


def show_conclusions():

    st.header("Project Conclusions")

    st.markdown("""
    ## Key Findings

    ### Common Neighbors

    - Produced the strongest top-ranked predictions.
    - Achieved the highest Precision@100 on most datasets.
    - Particularly effective for recommendation-style predictions.

    ### Jaccard Similarity

    - Recovered a larger proportion of hidden links in some cases.
    - Performed competitively at larger K values.
    - Particularly strong on CA-GrQc at Recall@5000.

    ### Overall

    - Common Neighbors is better when highly accurate predictions are required.
    - Jaccard Similarity is useful when broader link recovery is desired.
    - Neo4j successfully visualized predicted links and their network context.
    - Streamlit provided an interactive environment for exploration and analysis.
    """)