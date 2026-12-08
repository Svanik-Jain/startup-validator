import streamlit as st
from components.shared import safe_list


def render_customer_dashboard(reports):
    report = reports.get("Customer Research", {})

    st.subheader("Ideal Customer Profile")
    st.write(report.get("ideal_customer_profile", ""))

    st.subheader("Customer Segments")
    for segment in safe_list(report, "customer_segments"):
        with st.expander(segment.get("segment_name", "Segment")):
            st.write(segment.get("description", ""))
            st.markdown("**Needs**")
            for need in segment.get("needs", []):
                st.write(f"- {need}")
            st.write("**Buying Motivation:**", segment.get("buying_motivation", ""))
            st.write("**Potential Adoption:**", segment.get("potential_adoption", ""))

    st.subheader("Customer Pain Points")
    for pain in safe_list(report, "major_pain_points"):
        with st.expander(pain.get("pain_point", "Pain point")):
            st.write(pain.get("explanation", ""))
            st.write("**Severity:**", pain.get("severity", ""))
            st.write("**Evidence:**", pain.get("evidence", ""))
            for url in pain.get("source_urls", []):
                st.markdown(f"[Source]({url})")

    st.subheader("Existing Alternatives")
    for item in safe_list(report, "existing_alternatives"):
        st.write(f"- {item}")

    st.subheader("Customer Behaviours")
    behaviours = report.get("customer_behaviours", [])
    if isinstance(behaviours, list):
        for item in behaviours:
            st.write(f"- {item}")
    elif behaviours:
        st.write(behaviours)

    st.subheader("Willingness to Pay")
    st.info(report.get("willingness_to_pay", ""))

    st.subheader("Unmet Needs")
    for item in safe_list(report, "unmet_needs"):
        st.write(f"- {item}")

    st.subheader("Adoption Barriers")
    for item in safe_list(report, "adoption_barriers"):
        st.write(f"- {item}")

    st.subheader("Research Gaps")
    for item in safe_list(report, "research_gaps"):
        st.write(f"- {item}")
