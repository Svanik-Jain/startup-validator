import streamlit as st
from components.shared import section_heading


def render_input_panel():
    section_heading(
        "Start with your idea",
        "Describe the problem you're solving and who you're solving it for."
    )

    with st.container(border=True):
        startup_idea = st.text_area(
            "Startup Idea",
            value=st.session_state.get("startup_idea", ""),
            placeholder=(
                "Example: An AI-powered platform that helps "
                "college students find internships based on "
                "their skills, interests and career goals."
            ),
            height=130
        )

        col1, col2 = st.columns([2, 1])
        with col1:
            target_market = st.text_input(
                "Target Market",
                value=st.session_state.get("target_market", "India")
            )

        with col2:
            st.write("")
            st.write("")
            analyse_button = st.button(
                "🚀 Analyse Startup",
                type="primary",
                use_container_width=True
            )

    return startup_idea, target_market, analyse_button
