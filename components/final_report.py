import streamlit as st
from components.shared import safe_list, section_heading

def display_structured_items(items, title_key, description_key):
    if not items:
        st.info("No information available.")
        return

    for index, item in enumerate(items, start=1):
        if isinstance(item, dict):
            title = item.get(title_key, f"Item {index}")
            description = item.get(description_key, "")

            with st.container(border=True):
                st.markdown(f"**{index}. {title}**")

                if description:
                    st.write(description)

                # Display any additional fields
                for key, value in item.items():
                    if key not in [title_key, description_key]:
                        st.markdown(
                            f"**{key.replace('_', ' ').title()}:** {value}"
                        )
        else:
            st.markdown(f"- {item}")


def render_final_report(reports):
    report = reports.get("Final Report", {})

    st.subheader("Final Recommendation")
    st.write(report.get("verdict_explanation", ""))

    sections = [
        ("Market Opportunity", "market_opportunity"),
        ("Competitive Position", "competitive_position"),
        ("Customer Demand", "customer_demand"),
        ("Business Feasibility", "business_feasibility"),
        ("Validation Readiness", "validation_readiness"),
    ]

    for title, key in sections:
        st.subheader(title)
        st.write(report.get(key, ""))

    st.subheader("Major Risks")

    display_structured_items(
        report.get("major_risks", []),
        title_key="risk",
        description_key="explanation"
    )

    st.subheader("Recommended Actions")

    display_structured_items(
        report.get("recommended_actions", []),
        title_key="action",
        description_key="explanation"
    )

    st.subheader("Short-Term Plan")
    for item in safe_list(report, "short_term_plan"):
        st.write(f"- {item}")

    st.subheader("Long-Term Opportunities")
    for item in safe_list(report, "long_term_opportunities"):
        st.write(f"- {item}")

    st.subheader("Evidence Limitations")
    for item in safe_list(report, "evidence_limitations"):
        st.write(f"- {item}")
