import json
import re

from pydantic import ValidationError

from tools.llm import generate_response
from models.schemas import BusinessAnalystReport


def extract_json(response):
    """Extract a JSON object from the LLM response."""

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


def create_business_analysis_prompt(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_research
):
    """Create the business analysis prompt."""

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

    system_prompt = """
You are a senior startup business analyst.

Your task is to evaluate the commercial and financial feasibility
of an early-stage startup idea.

You will receive:
1. Market research
2. Competitor analysis
3. Customer research

Analyze the opportunity using all three reports.

IMPORTANT RULES:

1. Do not invent financial figures or industry statistics.
2. Do not present assumptions as established facts.
3. Clearly distinguish recommendations from evidence.
4. Do not assume that a large market automatically means a viable business.
5. Consider customer willingness to pay.
6. Consider existing competitors and alternatives.
7. Suggest realistic business models for an early-stage startup.
8. Include both opportunities and challenges.
9. If actual costs or revenue data are unavailable, say so.
10. Do not fabricate citations or sources.
11. Avoid unrealistic revenue projections.
12. Return ONLY valid JSON.

Return this exact structure:

{
    "startup_idea": "string",
    "target_market": "string",
    "recommended_business_model": "string",
    "business_model_options": [
        {
            "model_name": "string",
            "description": "string",
            "advantages": ["string"],
            "disadvantages": ["string"],
            "suitability": "string"
        }
    ],
    "revenue_streams": [
        {
            "name": "string",
            "description": "string",
            "target_customer": "string",
            "monetization_method": "string",
            "feasibility": "string"
        }
    ],
    "pricing_strategies": [
        {
            "strategy_name": "string",
            "suggested_price": "string",
            "target_segment": "string",
            "reasoning": "string",
            "assumptions": ["string"]
        }
    ],
    "cost_structure": [
        {
            "category": "string",
            "description": "string",
            "cost_type": "Fixed, Variable, or Both",
            "importance": "High, Medium, or Low"
        }
    ],
    "revenue_opportunities": ["string"],
    "monetization_challenges": ["string"],
    "key_business_assumptions": ["string"],
    "financial_feasibility": "string",
    "overall_assessment": "string",
    "research_gaps": ["string"]
}

Be practical and realistic.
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

Evaluate this startup as a business.

Focus especially on:

- Which business model is most suitable and why?
- Who should pay for the product?
- What are the possible revenue streams?
- What pricing approach should the startup test?
- What are the major fixed and variable costs?
- What could prevent the startup from making money?
- What assumptions must be validated before investing heavily?
- Is the business commercially promising, uncertain, or weak?

For suggested prices, use a range or label them as hypotheses
when there is no direct pricing evidence.

Do not create fictional revenue projections.

Return only the required JSON object.
"""

    return system_prompt, user_prompt


def analyze_business(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_research
):
    """Analyze the business model and financial feasibility."""

    system_prompt, user_prompt = create_business_analysis_prompt(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research
    )

    last_error = None

    for attempt in range(3):

        response = ""

        try:
            print(
                f"\nRunning business analysis "
                f"(attempt {attempt + 1}/3)..."
            )

            response = generate_response(
                system_prompt,
                user_prompt
            )

            parsed_data = extract_json(response)

            report = BusinessAnalystReport.model_validate(
                parsed_data
            )

            return report

        except (json.JSONDecodeError, ValueError, ValidationError) as error:

            last_error = error

            print(f"Invalid business analysis response: {error}")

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
        f"Business analysis failed after 3 attempts: {last_error}"
    )


def run_business_analysis(
    startup_idea,
    market_research,
    competitor_analysis,
    customer_research,
    target_market="India"
):
    """Main function to run Agent 4."""

    print("\n========== BUSINESS ANALYST ==========")

    print("\nAnalyzing business opportunities...")

    report = analyze_business(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_research=customer_research
    )

    print("\nBusiness analysis completed.")

    return {
        "report": report
    }