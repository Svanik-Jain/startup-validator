import pandas as pd
import streamlit as st

from components.shared import safe_list


def render_market_dashboard(reports):
    report = reports.get("Market Research", {})

    st.subheader("Market Intelligence Overview")
    trends = safe_list(report, "market_trends")
    demand_signals = safe_list(report, "demand_signals")
    market_sizes = safe_list(report, "market_size_estimates")
    opportunities = safe_list(report, "growth_opportunities")
    challenges = safe_list(report, "market_challenges")
    research_gaps = safe_list(report, "research_gaps")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Market Trends", len(trends))
    col2.metric("Demand Signals", len(demand_signals))
    col3.metric("Market Estimates", len(market_sizes))
    col4.metric("Research Gaps", len(research_gaps))

    st.divider()
    st.subheader("Market Overview")
    st.write(report.get("market_overview", "No market overview available."))

    st.subheader("Market Size Analysis")
    if market_sizes:
        rows = []
        for item in market_sizes:
            rows.append({
                "Metric": item.get("metric", "N/A"),
                "Value": item.get("value", "N/A"),
                "Geography": item.get("geography", "N/A"),
                "Year": item.get("year", "N/A"),
                "Confidence": item.get("confidence", "N/A"),
                "Source": item.get("source_url", ""),
                "Caveat": item.get("caveat", "N/A")
            })
        st.dataframe(
            pd.DataFrame(rows),
            use_container_width=True,
            hide_index=True,
            column_config={
                "Source": st.column_config.LinkColumn(
                    "Source", display_text="View source"
                )
            }
        )
    else:
        st.info("No reliable market size estimates were found.")

    st.subheader("Market Trends")
    if trends:
        for trend in trends:
            with st.expander(trend.get("trend", "Market trend")):
                st.write(trend.get("explanation", ""))
                if trend.get("source_url"):
                    st.markdown(f"[Source]({trend['source_url']})")
    else:
        st.info("No market trends available.")

    st.subheader("Demand Signals")
    if demand_signals:
        for signal in demand_signals:
            with st.expander(signal.get("signal", "Demand signal")):
                st.write(signal.get("evidence", ""))
                if signal.get("source_url"):
                    st.markdown(f"[View source]({signal['source_url']})")
    else:
        st.info("No demand signals available.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Growth Opportunities")
        if opportunities:
            for item in opportunities:
                st.markdown(f"- {item}")
        else:
            st.info("No opportunities identified.")
    with col2:
        st.subheader("Market Challenges")
        if challenges:
            for item in challenges:
                st.markdown(f"- {item}")
        else:
            st.info("No major challenges identified.")

    st.subheader("Research Gaps")
    if research_gaps:
        for item in research_gaps:
            st.markdown(f"- {item}")
    else:
        st.info("No research gaps reported.")
