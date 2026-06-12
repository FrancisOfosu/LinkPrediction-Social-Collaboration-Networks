import streamlit as st

from dashboard.overview import show_overview
from dashboard.dataset_explorer import show_dataset_explorer
from dashboard.precision_analysis import show_precision_analysis
from dashboard.recall_analysis import show_recall_analysis
from dashboard.live_demo import show_live_demo
from dashboard.network_visualization import show_network_visualization
from dashboard.neo4j_evidence import show_neo4j_evidence
from dashboard.profiles import show_profiles
from dashboard.conclusions import show_conclusions
from dashboard.algorithm_comparison import show_algorithm_comparison

st.set_page_config(
    page_title="Link Prediction Dashboard",
    page_icon="🔗",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Overview",
        "Dataset Explorer",
        "Precision Analysis",
        "Recall Analysis",
        "Live Prediction Demo",
        "Network Visualization",
        "Neo4j Evidence",
        "User Profiles",
        "Algorithm Comparison",
        "Conclusions"
    ]
)

st.title("Link Prediction Dashboard")

if page == "Overview":
    show_overview()

elif page == "Dataset Explorer":
    show_dataset_explorer()
    
elif page == "Precision Analysis":
    show_precision_analysis()

elif page == "Recall Analysis":
    show_recall_analysis()
    
elif page == "Live Prediction Demo":
    show_live_demo()
    
elif page == "Network Visualization":
    show_network_visualization()

elif page == "Neo4j Evidence":
    show_neo4j_evidence()

elif page == "User Profiles":
    show_profiles()

elif page == "Conclusions":
    show_conclusions()

elif page == "Algorithm Comparison":
    show_algorithm_comparison()