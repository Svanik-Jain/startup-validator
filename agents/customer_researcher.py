import json
import re

from pydantic import ValidationError

from tools.llm import generate_response
from tools.tavily_search import search_web

from models.schemas import CustomerResearchReport


def extract_json(response):
    """
    Extract JSON from an LLM response.
    Handles responses wrapped in Markdown code fences.
    """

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
        raise ValueError("No JSON object found in the LLM response.")

    return json.loads(response[start:end + 1])


def generate_customer_queries(startup_idea, target_market):
    """
    Generate research queries focused on potential customers.
    """

    system_prompt = """
You are a customer research specialist.

Generate exactly 6 web search queries to understand customers
for a startup idea.

Focus on:
1. Target customer segments
2. Customer pain points and problems
3. How customers currently solve these problems
4. Customer behaviour and purchasing decisions
5. Willingness to pay and pricing expectations
6. Barriers to adopting a new solution

Return ONLY a valid JSON array of 6 search queries.
Do not include Markdown or explanations.
"""

    user_prompt = f"""
Startup idea:
{startup_idea}

Target market:
{target_market}

Generate 6 specific and useful search queries.
"""

    fallback_queries = [
        f"target customers and user demographics for {startup_idea} in {target_market}",
        f"customer pain points and problems related to {startup_idea} in {target_market}",
        f"how customers currently solve problems related to {startup_idea}",
        f"customer behaviour and purchasing decisions in this industry in {target_market}",
        f"willingness to pay and pricing expectations for similar products in {target_market}",
        f"barriers to adoption of solutions related to {startup_idea}"
    ]

    try:
        response = generate_response(system_prompt, user_prompt)
        queries = json.loads(response)

        if not isinstance(queries, list):
            return fallback_queries

        queries = [
            query.strip()
            for query in queries
            if isinstance(query, str) and query.strip()
        ]

        return queries[:6] if queries else fallback_queries

    except Exception as error:
        print(f"Query generation failed: {error}")
        print("Using fallback customer research queries.")

        return fallback_queries


def collect_customer_data(queries):
    """
    Search the web using Tavily and collect customer-related evidence.
    """

    collected_data = []
    seen_urls = set()

    for query in queries:

        print(f"\nSearching: {query}")

        try:
            response = search_web(query, max_results=5)

            results = response.get("results", [])

            for result in results:

                url = result.get("url")

                if not url or url in seen_urls:
                    continue

                seen_urls.add(url)

                collected_data.append({
                    "query": query,
                    "title": result.get("title", ""),
                    "url": url,
                    "content": result.get("content", "")[:2500]
                })

        except Exception as error:
            print(f"Search failed for query '{query}': {error}")

    return collected_data


def create_customer_analysis_prompt(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_data
):
    """
    Build the customer research analysis prompt.
    """

    sources_text = json.dumps(
        customer_data,
        indent=2,
        ensure_ascii=False
    )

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

    system_prompt = """
You are a senior customer research analyst working with an early-stage
startup.

Your job is to understand potential customers using the supplied
web research and previous agent reports.

IMPORTANT RULES:

1. Use the supplied research as your primary evidence.
2. Do not invent customer statistics, survey results, or market figures.
3. Clearly distinguish evidence from assumptions.
4. Do not claim that customers are willing to pay unless evidence
   supports that conclusion.
5. If willingness to pay cannot be established, explicitly say so.
6. Do not fabricate source URLs.
7. Use only URLs included in the supplied customer research.
8. Identify specific customer segments rather than describing
   everyone as a potential customer.
9. Be realistic about adoption barriers.
10. Return ONLY valid JSON. No Markdown or additional explanation.

Return this exact JSON structure:

{
    "startup_idea": "string",
    "target_market": "string",
    "ideal_customer_profile": "string",
    "customer_segments": [
        {
            "segment_name": "string",
            "description": "string",
            "needs": ["string"],
            "buying_motivation": "string",
            "potential_adoption": "string"
        }
    ],
    "major_pain_points": [
        {
            "pain_point": "string",
            "explanation": "string",
            "severity": "High, Medium, or Low",
            "evidence": "string",
            "source_urls": ["string"]
        }
    ],
    "existing_alternatives": ["string"],
    "customer_behaviours": [
        {
            "behaviour": "string",
            "explanation": "string",
            "source_urls": ["string"]
        }
    ],
    "willingness_to_pay": "string",
    "adoption_barriers": ["string"],
    "unmet_needs": ["string"],
    "overall_assessment": "string",
    "research_gaps": ["string"]
}

Keep the report specific, useful, and evidence-based.
"""


    user_prompt = f"""
STARTUP IDEA:
{startup_idea}

TARGET MARKET:
{target_market}

MARKET RESEARCH FROM AGENT 1:
{market_text}

COMPETITOR ANALYSIS FROM AGENT 2:
{competitor_text}

CUSTOMER RESEARCH SOURCES:
{sources_text}

Analyze the potential customers for this startup.

Pay special attention to:
- Who experiences the problem most frequently?
- How serious is the problem?
- What do customers currently do instead?
- What would motivate them to switch?
- What might prevent them from adopting this product?
- Is there credible evidence that they would pay?

Return the result using the required JSON structure.
"""

    return system_prompt, user_prompt


def verify_customer_sources(report, customer_data):
    """
    Remove URLs that were not returned by Tavily.
    """

    valid_urls = {
        item["url"]
        for item in customer_data
        if item.get("url")
    }

    for pain_point in report.major_pain_points:
        pain_point.source_urls = [
            url for url in pain_point.source_urls
            if url in valid_urls
        ]

    for behaviour in report.customer_behaviours:
        behaviour.source_urls = [
            url for url in behaviour.source_urls
            if url in valid_urls
        ]

    return report


def analyze_customers(
    startup_idea,
    target_market,
    market_research,
    competitor_analysis,
    customer_data
):
    """
    Use OpenRouter to analyze collected customer research.
    """

    system_prompt, user_prompt = create_customer_analysis_prompt(
        startup_idea,
        target_market,
        market_research,
        competitor_analysis,
        customer_data
    )

    last_error = None

    for attempt in range(3):

        try:
            print(f"\nAnalyzing customer research (attempt {attempt + 1}/3)...")

            response = generate_response(
                system_prompt,
                user_prompt
            )

            parsed_data = extract_json(response)

            report = CustomerResearchReport.model_validate(parsed_data)

            return verify_customer_sources(report, customer_data)

        except (json.JSONDecodeError, ValueError, ValidationError) as error:

            last_error = error

            print(f"Customer analysis response was invalid: {error}")

            user_prompt = f"""
Your previous response did not produce valid structured JSON.

Error:
{error}

Previous response:
{response[:10000] if 'response' in locals() else 'No response available'}

Return a corrected JSON object using the exact schema from the
system instructions.

Do not include Markdown or explanations.
"""

    raise ValueError(
        f"Customer analysis failed after 3 attempts. "
        f"Last error: {last_error}"
    )


def run_customer_research(
    startup_idea,
    market_research,
    competitor_analysis,
    target_market="India"
):
    """
    Main function to run Agent 3.
    """

    print("\n========== CUSTOMER RESEARCHER ==========")

    print("\n1. Generating customer research queries...")

    queries = generate_customer_queries(
        startup_idea,
        target_market
    )

    print("\nGenerated queries:")
    for query in queries:
        print("-", query)

    print("\n2. Collecting customer research data...")

    customer_data = collect_customer_data(queries)

    if not customer_data:
        raise ValueError(
            "No customer research data was collected from Tavily."
        )

    print(f"\nCollected {len(customer_data)} unique sources.")

    print("\n3. Analyzing customer research...")

    report = analyze_customers(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_analysis=competitor_analysis,
        customer_data=customer_data
    )

    print("\nCustomer research completed.")

    return {
        "report": report,
        "sources": customer_data,
        "queries": queries
    }