import json
import re

from tools.llm import generate_response
from tools.tavily_search import search_web
from models.schemas import MarketResearchReport


def generate_research_queries(startup_idea, target_market):

    system_prompt = """
    You are an expert market research assistant.

    Generate exactly 5 specific web search queries to research
    a startup idea.

    Cover:
    1. Industry market size and revenue.
    2. Market growth and industry trends.
    3. Customer demand and adoption.
    4. Industry opportunities.
    5. Market challenges and barriers.

    Focus on the specified target geography.

    Return ONLY a valid JSON array of strings.
    Do not include markdown.
    """

    user_prompt = f"""
    Startup idea: {startup_idea}
    Target market: {target_market}

    Generate 5 research queries.
    """

    response = generate_response(system_prompt, user_prompt)

    try:
        match = re.search(r"\[.*\]", response, re.DOTALL)

        if not match:
            raise ValueError("No JSON array found")

        queries = json.loads(match.group())

        if not isinstance(queries, list) or not queries:
            raise ValueError("Invalid query list")

        return queries[:5]

    except (ValueError, json.JSONDecodeError):
        return [
            f"{startup_idea} market size {target_market}",
            f"{startup_idea} industry growth trends",
            f"{startup_idea} customer demand {target_market}",
            f"{startup_idea} industry opportunities",
            f"{startup_idea} market challenges competitors"
        ]


def collect_market_data(queries):

    all_results = []
    seen_urls = set()

    for query in queries:

        try:
            response = search_web(
                query=query,
                max_results=5
            )

            for result in response.get("results", []):

                url = result.get("url")

                if not url or url in seen_urls:
                    continue

                seen_urls.add(url)

                all_results.append({
                    "query": query,
                    "title": result.get("title", ""),
                    "url": url,
                    "content": result.get("content", "")[:2500]
                })

        except Exception as e:
            print(f"Search failed for '{query}': {e}")

    return all_results


def analyze_market(startup_idea, target_market, research_data):

    system_prompt = """
    You are a professional startup market research analyst.

    Analyze the provided web research and produce a structured
    market research report.

    IMPORTANT RULES:

    1. Use only the supplied research evidence.
    2. Never invent market statistics, revenue figures or growth rates.
    3. If reliable market sizing data is unavailable, return an
       empty market_size_estimates list.
    4. Distinguish facts, estimates and assumptions.
    5. Every sourced claim must use an exact URL from the
       supplied research.
    6. Do not create fake URLs or citations.
    7. Explain the relevance of each trend and demand signal.
    8. Mention conflicting evidence when present.
    9. Clearly identify missing research.
    10. Do not confuse global market size with the target
        geographic market.

    For confidence, use only:
    "High", "Medium", or "Low".

    Return ONLY valid JSON matching this structure:

    {
        "startup_idea": "string",
        "target_market": "string",
        "market_overview": "string",
        "market_trends": [
            {
                "trend": "string",
                "explanation": "string",
                "source_url": "string or null"
            }
        ],
        "demand_signals": [
            {
                "signal": "string",
                "evidence": "string",
                "source_url": "string or null"
            }
        ],
        "market_size_estimates": [
            {
                "metric": "TAM, SAM, SOM or other",
                "value": "string",
                "geography": "string",
                "year": "string or null",
                "source_url": "string or null",
                "confidence": "High, Medium or Low",
                "caveat": "string or null"
            }
        ],
        "growth_opportunities": ["string"],
        "market_challenges": ["string"],
        "research_gaps": ["string"],
        "overall_assessment": "string"
    }
    """

    user_prompt = f"""
    STARTUP IDEA:
    {startup_idea}

    TARGET MARKET:
    {target_market}

    WEB RESEARCH:
    {json.dumps(research_data, indent=2)}

    Analyze the evidence and generate the report.
    """

    response = generate_response(
        system_prompt,
        user_prompt
    )

    # Remove markdown code fences if the model adds them
    response = response.strip()

    response = re.sub(
        r"^```(?:json)?\s*",
        "",
        response
    )

    response = re.sub(
        r"\s*```$",
        "",
        response
    )

    report = MarketResearchReport.model_validate_json(
        response
    )

    # Verify that cited URLs actually came from Tavily
    valid_urls = {
        item["url"] for item in research_data
    }

    for trend in report.market_trends:
        if trend.source_url not in valid_urls:
            trend.source_url = None

    for signal in report.demand_signals:
        if signal.source_url not in valid_urls:
            signal.source_url = None

    for estimate in report.market_size_estimates:
        if estimate.source_url not in valid_urls:
            estimate.source_url = None

    return report


def run_market_research(startup_idea, target_market="India"):

    print("\n[Market Researcher] Starting research...")

    # Step 1: Generate queries
    queries = generate_research_queries(
        startup_idea,
        target_market
    )

    print("\n[Market Researcher] Generated queries:")

    for query in queries:
        print("-", query)

    # Step 2: Search the web
    print("\n[Market Researcher] Searching the web...")

    research_data = collect_market_data(queries)

    if not research_data:
        raise RuntimeError(
            "No research results found. Check your Tavily API key "
            "or try different search queries."
        )

    print(
        f"\n[Market Researcher] Collected "
        f"{len(research_data)} sources."
    )

    # Step 3: Analyze research
    print("\n[Market Researcher] Analyzing market data...")

    report = analyze_market(
        startup_idea,
        target_market,
        research_data
    )

    print("\n[Market Researcher] Research completed!")

    return {
        "report": report,
        "sources": research_data,
        "queries": queries
    }
