import streamlit as st

from components.styles import apply_custom_css
from components.sidebar import render_sidebar
from components.input_panel import render_input_panel
from components.pipeline import run_research_pipeline
from components.overview import render_overview
from components.market_dashboard import render_market_dashboard
from components.competitor_dashboard import render_competitor_dashboard
from components.customer_dashboard import render_customer_dashboard
from components.business_dashboard import render_business_dashboard
from components.validation_dashboard import render_validation_dashboard
from components.final_report import render_final_report
from components.exports import render_exports
from components.shared import section_heading


st.set_page_config(
    page_title="Startup Idea Validator",
    page_icon="🚀",
    layout="wide"
)

if "reports" not in st.session_state:
    st.session_state.reports = None

if "startup_idea" not in st.session_state:
    st.session_state.startup_idea = ""

if "target_market" not in st.session_state:
    st.session_state.target_market = "India"

if "load_error" not in st.session_state:
    st.session_state.load_error = None


apply_custom_css()
render_sidebar()

st.markdown("""
<div class="hero">
    <h1>Startup Idea Validator</h1>
    <p>
        Turn an early-stage idea into a research-backed
        startup assessment and validation roadmap.
    </p>
</div>
""", unsafe_allow_html=True)

startup_idea, target_market, analyse_button = render_input_panel()

if analyse_button:
    if not startup_idea.strip():
        st.warning("Please enter a startup idea.")
    elif not target_market.strip():
        st.warning("Please enter a target market.")
    else:
        st.session_state.startup_idea = startup_idea
        st.session_state.target_market = target_market
        st.session_state.reports = None
        run_research_pipeline(startup_idea, target_market)


if st.session_state.reports:
    reports = st.session_state.reports

    # Confirm all six reports are present before rendering the dashboard.
    required_reports = [
        "Market Research",
        "Competitor Analysis",
        "Customer Research",
        "Business Analysis",
        "Validation Strategy",
        "Final Report",
    ]
    missing = [name for name in required_reports if name not in reports]

    if missing:
        st.error(
            "The loaded analysis is incomplete. Missing: "
            + ", ".join(missing)
        )
    else:
        st.divider()
        section_heading(
            "Research Intelligence",
            "Explore the findings from each specialist agent."
        )

        tabs = st.tabs([
            "Overview",
            "Market",
            "Competitors",
            "Customers",
            "Business",
            "Validation",
            "Final Report",
        ])

        with tabs[0]:
            render_overview(reports)

        with tabs[1]:
            render_market_dashboard(reports)

        with tabs[2]:
            render_competitor_dashboard(reports)

        with tabs[3]:
            render_customer_dashboard(reports)

        with tabs[4]:
            render_business_dashboard(reports)

        with tabs[5]:
            render_validation_dashboard(reports)

        with tabs[6]:
            render_final_report(reports)

        render_exports(reports)

else:
    st.divider()
    section_heading("How it works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍 Research")
        st.write(
            "Discover market trends, demand signals and competitors."
        )

    with col2:
        st.markdown("### 🧠 Analyse")
        st.write(
            "Understand customers, business models and financial feasibility."
        )

    with col3:
        st.markdown("### 🎯 Validate")
        st.write(
            "Generate experiments, MVP priorities and a practical validation roadmap."
        )

    st.info(
        "Enter your startup idea above to begin the analysis, "
        "or load previously generated reports from the sidebar."
    )
