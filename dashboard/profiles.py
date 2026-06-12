import streamlit as st
from pathlib import Path


ASSETS = Path("results/dashboard_assets")


def show_profiles():

    st.header("Synthetic User Profiles")

    st.markdown("""
    According to the project requirements,
    synthetic user profiles were generated
    with interests in:

    - Sports
    - Music
    - Science

    Some users were assigned multiple interests
    to simulate realistic social profiles.
    """)

    image_path = ASSETS / "multi_interest_users.jpg"

    if image_path.exists():

        st.image(
            str(image_path),
            caption="Sample Multi-Interest Users",
            use_container_width=True
        )