import json
import re

from pydantic import ValidationError

from tools.llm import generate_response
from models.schemas import FinalStartupReport


def extract_json(response):
    """Extract JSON from an LLM response."""

    if not response:
        raise ValueError("The LLM returned an empty response.")

    response = response.strip()

    response = re.sub(
        r"^```(?:json)?\s*",
        "",
        response,
        flags=re.IGNORECASE
    )

    response = re.sub(r"\s*```$", "", response)

    start = response.find("{")
    end = response.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No JSON object found.")

    return json.loads(response[start:end + 1])


def create_final_report_prompt(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_research,
    business_analysis,
    validation_strategy
):
    """Create the final report generation prompt."""

    reports = {
        "market_research": market_research,
        "competitor_analysis": competitor_analysis,
        "customer_research": customer_research,
        "business_analysis": business_analysis,
        "validation_strategy": validation_strategy
    }

    reports_text = json.dumps(
        reports,
        indent=2,
        ensure_ascii=False
    )

    system_prompt = """
You are a senior startup evaluation consultant.

Your task is to create a comprehensive startup evaluation report
using the outputs of five specialist AI agents.

You will receive:

1. Market Researcher report
2. Competitor Analyst report
3. Customer Researcher report
4. Business Analyst report
5. Validation Strategist report

Your job is to synthesize these findings into one clear,
balanced, evidence-conscious evaluation.

IMPORTANT RULES:

1. Use the supplied reports as your source of information.
2. Do not invent market statistics, customer interviews, or financial data.
3. Do not treat AI-generated assumptions as verified facts.
4. Identify contradictions between agent reports.
5. Separate evidence, assumptions, and recommendations.
6. Do not automatically recommend building the startup.
7. Consider customer demand and willingness to pay.
8. Consider competitive pressure and differentiation.
9. Consider the practicality of the business model.
10. Consider the cost and difficulty of validation.
11. Explain why the final verdict was selected.
12. Use conservative scoring.
13. A high market opportunity does not automatically mean a
    high probability of startup success.
14. If real-world validation has not been conducted, clearly
    state that the startup is not yet validated.
15. Return ONLY valid JSON.

SCORING:

Use a scale of 0 to 100.

Create scores for:
- Market opportunity
- Customer demand
- Competitive position
- Business feasibility
- Validation readiness

The overall score should be a reasoned assessment of these
categories, not an arbitrary number.

Use the following verdicts:

- Promising — worth validating further.
- Needs refinement — significant assumptions remain.
- High risk — major problems need to be addressed.
- Insufficient evidence — not enough information for a
  reliable assessment.

Confidence level must be High, Medium, or Low.

Return this exact structure:

{
    "startup_idea": "string",
    "target_market": "string",
    "executive_summary": "string",
    "market_opportunity": "string",
    "competitive_position": "string",
    "customer_demand": "string",
    "business_feasibility": "string",
    "validation_readiness": "string",
    "startup_scores": [
        {
            "category": "string",
            "score": 0,
            "reasoning": "string"
        }
    ],
    "major_strengths": ["string"],
    "major_weaknesses": ["string"],
    "major_risks": [
        {
            "risk": "string",
            "severity": "High, Medium, or Low",
            "explanation": "string",
            "mitigation": "string"
        }
    ],
    "recommended_actions": [
        {
            "action": "string",
            "priority": "High, Medium, or Low",
            "reason": "string",
            "expected_outcome": "string"
        }
    ],
    "short_term_plan": ["string"],
    "long_term_opportunities": ["string"],
    "overall_score": 0,
    "startup_verdict": "string",
    "verdict_explanation": "string",
    "confidence_level": "High, Medium, or Low",
    "evidence_limitations": ["string"]
}

Return a complete and practical report.
"""

    user_prompt = f"""
STARTUP IDEA:
{startup_idea}

TARGET MARKET:
{target_market}

REPORTS FROM ALL FIVE AGENTS:

{reports_text}

Create the final startup evaluation report.

Pay special attention to:

- Does the market opportunity appear attractive?
- Is there a clear customer problem?
- Are existing competitors already solving it effectively?
- Is there a meaningful differentiation opportunity?
- Is there a realistic way to make money?
- What assumptions could invalidate the business?
- What should the founder do during the next 30 days?
- What evidence is still missing?

Do not claim that the startup has been validated unless
the supplied reports contain actual validation evidence.

Return only the required JSON object.
"""

    return system_prompt, user_prompt


def generate_final_report(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_research,
    business_analysis,
    validation_strategy
):
    """Generate and validate the final startup report."""

    system_prompt, user_prompt = create_final_report_prompt(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research,
        business_analysis=business_analysis,
        validation_strategy=validation_strategy
    )

    last_error = None

    for attempt in range(3):

        response = ""

        try:
            print(
                f"\nGenerating final report "
                f"(attempt {attempt + 1}/3)..."
            )

            response = generate_response(
                system_prompt,
                user_prompt
            )

            parsed_data = extract_json(response)

            report = FinalStartupReport.model_validate(parsed_data)

            return report

        except (json.JSONDecodeError, ValueError, ValidationError) as error:

            last_error = error

            print(f"Invalid final report response: {error}")

            user_prompt = f"""
Your previous response was invalid.

Error:
{error}

Previous response:
{response[:10000]}

Return a corrected JSON object following the exact schema
in the system instructions.

Return only valid JSON.
"""

    raise ValueError(
        f"Final report generation failed after 3 attempts: {last_error}"
    )


def run_report_generator(
    startup_idea,
    market_research,
    competitor_analysis,
    customer_research,
    business_analysis,
    validation_strategy,
    target_market="India"
):
    """Main function to run Agent 6."""

    print("\n========== FINAL REPORT GENERATOR ==========")

    report = generate_final_report(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research,
        business_analysis=business_analysis,
        validation_strategy=validation_strategy
    )

    print("\nFinal startup evaluation completed.")

    return {
        "report": report
    }