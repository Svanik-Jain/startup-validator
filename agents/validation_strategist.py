import json
import re

from pydantic import ValidationError

from tools.llm import generate_response
from models.schemas import ValidationStrategistReport


def extract_json(response):
    """Extract a JSON object from an LLM response."""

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
        raise ValueError("No JSON object found in the response.")

    return json.loads(response[start:end + 1])


def create_validation_prompt(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_research,
    business_analysis
):
    """Create the validation strategy prompt."""

    market_text = json.dumps(
        market_research,
        indent=2,
        ensure_ascii=False
    )

    competitor_text = json.dumps(
        competitor_analysis,
        indent=2,
        ensure_ascii=False
    )

    customer_text = json.dumps(
        customer_research,
        indent=2,
        ensure_ascii=False
    )

    business_text = json.dumps(
        business_analysis,
        indent=2,
        ensure_ascii=False
    )

    system_prompt = """
You are a startup validation strategist.

Your task is to create a practical validation plan for an
early-stage startup idea.

You will receive reports from four specialist agents:

1. Market Researcher
2. Competitor Analyst
3. Customer Researcher
4. Business Analyst

Use their findings to create experiments that help determine
whether the startup idea has real potential.

IMPORTANT RULES:

1. Prioritize testing the riskiest assumptions first.
2. Do not assume that market interest equals willingness to pay.
3. Do not recommend building a complete product before validating demand.
4. Prefer inexpensive experiments before expensive development.
5. Recommend realistic MVP features.
6. Every experiment must have measurable success and failure criteria.
7. Do not invent completed interviews, survey results, or customer data.
8. Clearly label numerical thresholds as proposed targets, not facts.
9. Make the plan practical for a small early-stage startup team.
10. Consider the Indian target market when relevant.
11. Avoid unrealistic budgets and timelines.
12. Return ONLY valid JSON.

Return this exact structure:

{
    "startup_idea": "string",
    "riskiest_assumptions": [
        {
            "assumption": "string",
            "why_it_matters": "string",
            "risk_level": "High, Medium, or Low",
            "validation_method": "string"
        }
    ],
    "customer_interview_plan": "string",
    "interview_questions": ["string"],
    "validation_experiments": [
        {
            "experiment_name": "string",
            "objective": "string",
            "hypothesis": "string",
            "target_audience": "string",
            "methodology": "string",
            "required_resources": ["string"],
            "duration": "string",
            "estimated_cost": "string",
            "success_criteria": ["string"],
            "failure_criteria": ["string"]
        }
    ],
    "recommended_mvp": [
        {
            "feature": "string",
            "purpose": "string",
            "priority": "Must-have, Should-have, or Nice-to-have",
            "reason": "string"
        }
    ],
    "validation_metrics": [
        {
            "metric_name": "string",
            "what_it_measures": "string",
            "how_to_measure": "string",
            "target_threshold": "string"
        }
    ],
    "validation_timeline": ["string"],
    "estimated_validation_budget": "string",
    "major_validation_risks": ["string"],
    "decision_framework": "string",
    "final_recommendation": "string",
    "research_gaps": ["string"]
}

Make the strategy specific to the startup idea.
"""


    user_prompt = f"""
STARTUP IDEA:
{startup_idea}

TARGET MARKET:
{target_market}

MARKET RESEARCH:
{market_text}

COMPETITOR ANALYSIS:
{competitor_text}

CUSTOMER RESEARCH:
{customer_text}

BUSINESS ANALYSIS:
{business_text}

Create a complete startup validation strategy.

Pay particular attention to:

- Which assumptions could cause the startup to fail?
- What should the founder test before writing code?
- How can potential customers be interviewed?
- How can willingness to pay be tested?
- What is the cheapest way to test demand?
- What is the smallest useful MVP?
- What measurable results should indicate success?
- Under what conditions should the founder pivot or stop?

Prioritize experiments based on learning value, cost, and time.

Do not assume that any experiment has already been conducted.

Return only the required JSON object.
"""

    return system_prompt, user_prompt


def analyze_validation_strategy(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_research,
    business_analysis
):
    """Generate and validate the startup validation strategy."""

    system_prompt, user_prompt = create_validation_prompt(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research,
        business_analysis=business_analysis
    )

    last_error = None

    for attempt in range(3):

        response = ""

        try:
            print(
                f"\nGenerating validation strategy "
                f"(attempt {attempt + 1}/3)..."
            )

            response = generate_response(
                system_prompt,
                user_prompt
            )

            parsed_data = extract_json(response)

            report = ValidationStrategistReport.model_validate(
                parsed_data
            )

            return report

        except (json.JSONDecodeError, ValueError, ValidationError) as error:

            last_error = error

            print(f"Invalid response: {error}")

            user_prompt = f"""
Your previous response was invalid.

Error:
{error}

Previous response:
{response[:10000]}

Return a corrected JSON object following the exact schema
in the system instructions.

Return only valid JSON. Do not include Markdown.
"""

    raise ValueError(
        f"Validation strategy failed after 3 attempts: {last_error}"
    )


def run_validation_strategy(
    startup_idea,
    market_research,
    competitor_analysis,
    customer_research,
    business_analysis,
    target_market="India"
):
    """Main function to run Agent 5."""

    print("\n========== VALIDATION STRATEGIST ==========")

    report = analyze_validation_strategy(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research,
        business_analysis=business_analysis
    )

    print("\nValidation strategy completed.")

    return {
        "report": report
    }