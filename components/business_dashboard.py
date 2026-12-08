import pandas as pd
import streamlit as st
from components.shared import safe_list


def render_business_dashboard(reports):
    report = reports.get("Business Analysis", {})

    st.subheader("Recommended Business Model")
    st.info(report.get("recommended_business_model", ""))

    st.subheader("Business Model Options")
    for model in safe_list(report, "business_model_options"):
        with st.expander(model.get("model_name", "Business model")):
            st.write(model.get("description", ""))
            st.markdown("**Advantages**")
            for item in model.get("advantages", []):
                st.write(f"- {item}")
            st.markdown("**Disadvantages**")
            for item in model.get("disadvantages", []):
                st.write(f"- {item}")
            st.write("**Suitability:**", model.get("suitability", ""))

    st.subheader("Revenue Streams")
    revenue = safe_list(report, "revenue_streams")
    if revenue:
        st.dataframe(pd.DataFrame(revenue), use_container_width=True, hide_index=True)
    else:
        st.info("No revenue streams available.")

    st.subheader("Pricing Strategies")
    for pricing in safe_list(report, "pricing_strategies"):
        with st.expander(pricing.get("strategy_name", "Pricing")):
            st.write("**Suggested Price:**", pricing.get("suggested_price", ""))
            st.write(pricing.get("reasoning", ""))
            st.caption(
                "Suggested pricing is a hypothesis unless supported "
                "by direct market evidence."
            )

    st.subheader("Cost Structure")
    costs = safe_list(report, "cost_structure")
    if costs:
        st.dataframe(pd.DataFrame(costs), use_container_width=True, hide_index=True)
    else:
        st.info("No cost structure available.")

    st.subheader("Revenue Opportunities")
    for item in safe_list(report, "revenue_opportunities"):
        st.write(f"- {item}")

    st.subheader("Monetization Challenges")
    for item in safe_list(report, "monetization_challenges"):
        st.write(f"- {item}")

    st.subheader("Financial Feasibility")
    st.write(report.get("financial_feasibility", ""))

    st.subheader("Key Business Assumptions")
    for item in safe_list(report, "key_business_assumptions"):
        st.write(f"- {item}")

    st.subheader("Research Gaps")
    for item in safe_list(report, "research_gaps"):
        st.write(f"- {item}")
