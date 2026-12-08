import streamlit as st
from components.shared import load_saved_reports


def render_sidebar():
    with st.sidebar:
        st.markdown("## 🚀 Idea Validator")
        st.caption("AI-powered startup research")
        st.divider()

        st.markdown("### Research Pipeline")
        pipeline = [
            "01  Market Research",
            "02  Competitor Analysis",
            "03  Customer Research",
            "04  Business Analysis",
            "05  Validation Strategy",
            "06  Final Report",
        ]
        for item in pipeline:
            st.markdown(f"✓ {item}")

        st.divider()
        st.markdown("### Technology")
        st.caption("Python · OpenRouter · Tavily")
        st.caption("Pydantic · Streamlit · Plotly")

        st.divider()
        st.subheader("Testing Mode")

        if st.button(
            "Load Previously Generated Reports",
            use_container_width=True
        ):
            try:
                st.session_state.reports = load_saved_reports()
                st.session_state.load_error = None
                st.success("Saved reports loaded successfully!")
            except Exception as error:
                st.session_state.load_error = str(error)
                st.error(str(error))

        if st.session_state.get("load_error"):
            st.error(st.session_state.load_error)
