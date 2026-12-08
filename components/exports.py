import streamlit as st
from components.shared import download_json, section_heading


def render_exports(reports):
    final_report = reports.get("Final Report", {})

    st.divider()
    section_heading(
        "Export Your Research",
        "Download individual agent reports or the complete assessment."
    )

    col1, col2 = st.columns(2)
    with col1:
        download_json(
            final_report,
            "final_startup_report.json",
            "⬇ Download Final Report"
        )
    with col2:
        download_json(
            reports,
            "complete_startup_analysis.json",
            "⬇ Download All Research"
        )

    st.caption(
        "AI-generated research is a starting point for validation. "
        "Scores, assumptions and proposed experiment thresholds should "
        "be checked against real-world evidence."
    )
