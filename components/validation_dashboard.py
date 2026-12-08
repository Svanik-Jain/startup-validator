import pandas as pd
import streamlit as st
from components.shared import safe_list


def render_validation_dashboard(reports):
    report = reports.get("Validation Strategy", {})

    st.subheader("Riskiest Assumptions")
    for assumption in safe_list(report, "riskiest_assumptions"):
        with st.expander(assumption.get("assumption", "Assumption")):
            st.write(assumption.get("why_it_matters", ""))
            st.write("**Risk Level:**", assumption.get("risk_level", ""))
            st.write("**Validation Method:**", assumption.get("validation_method", ""))

    st.subheader("Customer Interview Plan")
    st.write(report.get("customer_interview_plan", ""))

    st.subheader("Interview Questions")
    for question in safe_list(report, "interview_questions"):
        st.write(f"- {question}")

    st.subheader("Validation Experiments")
    for experiment in safe_list(report, "validation_experiments"):
        with st.expander(experiment.get("experiment_name", "Experiment")):
            for label, key in [
                ("Objective", "objective"),
                ("Hypothesis", "hypothesis"),
                ("Methodology", "methodology"),
                ("Duration", "duration"),
                ("Estimated Cost", "estimated_cost")
            ]:
                st.write(f"**{label}:**", experiment.get(key, ""))

            st.markdown("**Success Criteria**")
            for item in experiment.get("success_criteria", []):
                st.write(f"✓ {item}")

            st.markdown("**Failure Criteria**")
            for item in experiment.get("failure_criteria", []):
                st.write(f"- {item}")

    st.subheader("Recommended MVP")
    for feature in safe_list(report, "recommended_mvp"):
        with st.expander(feature.get("feature", "MVP feature")):
            st.write(feature.get("purpose", ""))
            st.write("**Priority:**", feature.get("priority", ""))
            st.write("**Reason:**", feature.get("reason", ""))

    st.subheader("Validation Metrics")
    metrics = safe_list(report, "validation_metrics")
    if metrics:
        st.dataframe(pd.DataFrame(metrics), use_container_width=True, hide_index=True)
    else:
        st.info("No validation metrics available.")

    st.subheader("Validation Timeline")
    for item in safe_list(report, "validation_timeline"):
        st.write(f"- {item}")

    st.subheader("Estimated Validation Budget")
    st.info(report.get("estimated_validation_budget", ""))

    st.subheader("Major Validation Risks")
    for item in safe_list(report, "major_validation_risks"):
        st.write(f"- {item}")

    st.subheader("Decision Framework")
    st.write(report.get("decision_framework", ""))

    st.subheader("Final Recommendation")
    st.write(report.get("final_recommendation", ""))
