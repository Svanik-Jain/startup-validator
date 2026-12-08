import traceback
import streamlit as st

from agents.market_researcher import run_market_research
from agents.competitor_analyst import run_competitor_analysis
from agents.customer_researcher import run_customer_research
from agents.business_analyst import run_business_analysis
from agents.validation_strategist import run_validation_strategy
from agents.report_generator import run_report_generator

from components.shared import to_dict, save_report


def run_research_pipeline(startup_idea, target_market):
    results = {}
    progress = st.progress(0)
    status = st.empty()

    def execute_agent(number, name, function, *args):
        status.info(f"Agent {number}/6: Running {name}...")

        with st.status(f"Running {name}", expanded=True) as agent_status:
            result = function(*args)

            if not result or "report" not in result:
                raise ValueError(f"{name} did not return a valid report.")

            report = result["report"]
            agent_status.update(
                label=f"{name} completed",
                state="complete",
                expanded=False
            )

        return report

    try:
        market_report = execute_agent(
            1, "Market Researcher", run_market_research,
            startup_idea, target_market
        )
        results["Market Research"] = to_dict(market_report)
        save_report("market_research.json", market_report)
        progress.progress(1 / 6)

        competitor_report = execute_agent(
            2, "Competitor Analyst", run_competitor_analysis,
            startup_idea, market_report, target_market
        )
        results["Competitor Analysis"] = to_dict(competitor_report)
        save_report("competitor_analysis.json", competitor_report)
        progress.progress(2 / 6)

        customer_report = execute_agent(
            3, "Customer Researcher", run_customer_research,
            startup_idea, market_report, competitor_report, target_market
        )
        results["Customer Research"] = to_dict(customer_report)
        save_report("customer_research.json", customer_report)
        progress.progress(3 / 6)

        business_report = execute_agent(
            4, "Business Analyst", run_business_analysis,
            startup_idea, market_report, competitor_report,
            customer_report, target_market
        )
        results["Business Analysis"] = to_dict(business_report)
        save_report("business_analysis.json", business_report)
        progress.progress(4 / 6)

        validation_report = execute_agent(
            5, "Validation Strategist", run_validation_strategy,
            startup_idea, market_report, competitor_report,
            customer_report, business_report, target_market
        )
        results["Validation Strategy"] = to_dict(validation_report)
        save_report("validation_strategy.json", validation_report)
        progress.progress(5 / 6)

        final_report = execute_agent(
            6, "Final Report Generator", run_report_generator,
            startup_idea, market_report, competitor_report,
            customer_report, business_report,
            to_dict(validation_report), target_market
        )
        results["Final Report"] = to_dict(final_report)
        save_report("final_startup_report.json", final_report)
        progress.progress(1.0)

        status.success("All six agents completed successfully!")
        st.session_state.reports = results
        st.session_state.startup_idea = startup_idea
        st.session_state.target_market = target_market
        st.success("Your startup analysis is ready.")

    except Exception as error:
        status.error(f"Research failed: {error}")
        with st.expander("Technical error details"):
            st.code(traceback.format_exc())
