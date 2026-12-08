import pandas as pd
import streamlit as st

from components.shared import safe_list


def render_competitor_dashboard(reports):
    report = reports.get("Competitor Analysis", {})
    st.subheader("Industry Overview")
    st.write(report.get("industry_overview", ""))

    direct = safe_list(report, "direct_competitors")
    indirect = safe_list(report, "indirect_competitors")

    st.subheader("Competitor Landscape")
    all_competitors = []

    for competitor in direct:
        all_competitors.append({
            "Competitor": competitor.get("name", "Unknown"),
            "Type": "Direct",
            "Pricing": competitor.get("pricing_model", "Unknown"),
            "Target Customers": competitor.get("target_customers", ""),
            "Key Features": ", ".join(competitor.get("key_features", [])),
            "Strengths": ", ".join(competitor.get("strengths", [])),
            "Weaknesses": ", ".join(competitor.get("weaknesses", [])),
            "Website": competitor.get("website", "")
        })

    for competitor in indirect:
        all_competitors.append({
            "Competitor": competitor.get("name", "Unknown"),
            "Type": "Indirect",
            "Pricing": competitor.get("pricing_model", "Unknown"),
            "Target Customers": competitor.get("target_customers", ""),
            "Key Features": ", ".join(competitor.get("key_features", [])),
            "Strengths": ", ".join(competitor.get("strengths", [])),
            "Weaknesses": ", ".join(competitor.get("weaknesses", [])),
            "Website": competitor.get("website", "")
        })

    if all_competitors:
        comparison_df = pd.DataFrame(all_competitors)
        competitor_type = st.selectbox(
            "Filter competitors",
            ["All", "Direct", "Indirect"],
            key="competitor_type_filter"
        )
        if competitor_type != "All":
            comparison_df = comparison_df[
                comparison_df["Type"] == competitor_type
            ]

        st.dataframe(
            comparison_df.drop(columns=["Website"]),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("#### Competitor Websites")
        for competitor in all_competitors:
            website = competitor["Website"]
            if website:
                st.markdown(f"- [{competitor['Competitor']}]({website})")
    else:
        st.info("No competitor information available.")

    st.subheader("Direct Competitors")
    for competitor in direct:
        with st.expander(competitor.get("name", "Competitor")):
            st.write(competitor.get("description", ""))
            st.write("**Target Customers:**", competitor.get("target_customers", ""))
            st.write("**Pricing:**", competitor.get("pricing_model", ""))

            for heading, key in [
                ("Key Features", "key_features"),
                ("Strengths", "strengths"),
                ("Weaknesses", "weaknesses")
            ]:
                st.markdown(f"**{heading}**")
                for item in competitor.get(key, []):
                    st.write(f"- {item}")

            for url in competitor.get("source_urls", []):
                st.markdown(f"[Source]({url})")

    st.subheader("Indirect Competitors")
    for competitor in indirect:
        with st.expander(competitor.get("name", "Competitor")):
            st.write(competitor.get("description", ""))
            st.write("**Pricing:**", competitor.get("pricing_model", ""))

    st.subheader("Competitive Gaps")
    for gap in safe_list(report, "competitive_gaps"):
        with st.expander(gap.get("gap", "Gap")):
            st.write(gap.get("explanation", ""))
            st.write("**Opportunity**")
            st.write(gap.get("opportunity_for_startup", ""))
            for url in gap.get("supporting_sources", []):
                st.markdown(f"[Source]({url})")

    st.subheader("Differentiation Strategies")
    for item in safe_list(report, "differentiation_strategies"):
        st.write(f"- {item}")

    st.subheader("Competitive Threats")
    for item in safe_list(report, "competitive_threats"):
        st.write(f"- {item}")
