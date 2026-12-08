import streamlit as st
import plotly.graph_objects as go

from components.shared import safe_list, section_heading


def render_overview(reports):
    final_report = reports.get("Final Report", {})
    market_report = reports.get("Market Research", {})

    # Category score radar chart
    st.subheader("Startup Scorecard")
    startup_scores = safe_list(final_report, "startup_scores")

    chart_items = [
        item for item in startup_scores
        if isinstance(item, dict)
        and item.get("category")
        and isinstance(item.get("score"), (int, float))
    ]

    if chart_items:
        labels = [item["category"] for item in chart_items]
        values = [max(0, min(100, item["score"])) for item in chart_items]

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values + [values[0]],
            theta=labels + [labels[0]],
            fill="toself",
            name="Startup Score",
            hovertemplate="%{theta}: %{r}/100<extra></extra>"
        ))
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    tickvals=[20, 40, 60, 80, 100]
                )
            ),
            showlegend=False,
            height=430,
            margin=dict(l=65, r=65, t=35, b=35)
        )
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Individual Category Scores")
        cols = st.columns(len(chart_items))
        for col, item in zip(cols, chart_items):
            with col:
                st.metric(item["category"], f'{item["score"]}/100')
                with st.expander("Why this score?"):
                    st.write(item.get("reasoning", "No explanation available."))
    else:
        st.info("No individual category scores are available.")

    st.divider()
    section_heading(
        "Startup Overview",
        "Your startup's overall assessment at a glance."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        score = final_report.get("overall_score", "N/A")
        st.metric("Overall Score", f"{score}/100" if score != "N/A" else "N/A")
    with col2:
        st.metric("Confidence", final_report.get("confidence_level", "N/A"))
    with col3:
        st.metric("Target Market", market_report.get("target_market", "N/A"))

    verdict = final_report.get("startup_verdict", "No verdict available")
    st.markdown(
        f"""
        <div class="verdict">
            <div style="font-size:13px;color:#64748b;">
                FINAL STARTUP VERDICT
            </div>
            <div style="font-size:25px;font-weight:700;color:#1e40af;">
                {verdict}
            </div>
            <div style="color:#334155;margin-top:8px;">
                {final_report.get('verdict_explanation', '')}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    section_heading("Executive Summary")
    st.write(final_report.get("executive_summary", ""))

    col1, col2 = st.columns(2)
    with col1:
        section_heading("Major Strengths")
        for item in safe_list(final_report, "major_strengths"):
            st.success(item)
    with col2:
        section_heading("Major Weaknesses")
        for item in safe_list(final_report, "major_weaknesses"):
            st.warning(item)
