
import json
import re
import time

from openai import OpenAIError
from pydantic import ValidationError

from tools.llm import generate_response
from tools.tavily_search import search_web

from models.schemas import CompetitorAnalysisReport


# ==========================================
# JSON EXTRACTION
# ==========================================

def extract_json(response):

    response = response.strip()

    # Remove markdown code fences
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

    # Extract JSON object
    start = response.find("{")
    end = response.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(
            "No valid JSON object found in response"
        )

    json_text = response[start:end + 1]

    return json.loads(json_text)


# ==========================================
# AGENT 2: COMPETITOR ANALYST
# ==========================================

def generate_competitor_queries(
    startup_idea,
    target_market
):

    system_prompt = """
    You are an expert competitive intelligence researcher.

    Generate exactly 6 targeted web search queries.

    Cover:

    1. Direct competitors in the target market.
    2. Established companies offering similar solutions.
    3. Indirect competitors and alternatives.
    4. Competitor product features.
    5. Competitor pricing and business models.
    6. Customer reviews, complaints and weaknesses.

    Focus on the specified geography.

    Return ONLY a valid JSON array of strings.

    Do not include markdown or explanations.
    """

    user_prompt = f"""
    STARTUP IDEA:
    {startup_idea}

    TARGET MARKET:
    {target_market}

    Generate 6 specific competitor research queries.
    """

    response = generate_response(
        system_prompt,
        user_prompt
    )

    try:

        match = re.search(
            r"\[.*\]",
            response,
            re.DOTALL
        )

        if not match:
            raise ValueError(
                "No JSON array found"
            )

        queries = json.loads(match.group())

        if not isinstance(queries, list) or not queries:
            raise ValueError("Invalid query list")

        queries = [
            q.strip()
            for q in queries
            if isinstance(q, str) and q.strip()
        ]

        if not queries:
            raise ValueError("No usable queries")

        return queries[:6]

    except (ValueError, json.JSONDecodeError):

        print(
            "Query generation failed. "
            "Using fallback queries."
        )

        return [
            f"{startup_idea} competitors {target_market}",
            f"best alternatives to {startup_idea}",
            f"companies offering similar products {target_market}",
            f"{startup_idea} product features",
            f"{startup_idea} pricing business models",
            f"{startup_idea} customer reviews complaints"
        ]


# ==========================================
# TAVILY RESEARCH
# ==========================================

def collect_competitor_data(queries):

    all_results = []
    seen_urls = set()

    for index, query in enumerate(queries):

        print(
            f"\nSearching ({index + 1}/{len(queries)}): "
            f"{query}"
        )

        try:

            response = search_web(
                query=query,
                max_results=5
            )

            results = response.get("results", [])

            for result in results:

                url = result.get("url")

                if not url or url in seen_urls:
                    continue

                seen_urls.add(url)

                all_results.append({

                    "query": query,

                    "title": result.get(
                        "title",
                        ""
                    ),

                    "url": url,

                    "content": result.get(
                        "content",
                        ""
                    )[:2000]

                })

        except Exception as e:

            print(
                f"Tavily search failed: {e}"
            )

    return all_results


# ==========================================
# COMPETITOR ANALYSIS PROMPT
# ==========================================

def create_analysis_prompt(
    startup_idea,
    target_market,
    market_research,
    competitor_data
):

    system_prompt = """
    You are a senior competitive intelligence analyst
    specializing in startup strategy.

    Analyze the supplied research and identify the
    competitive landscape for the startup.

    STRICT RESEARCH RULES:

    1. Separate direct and indirect competitors.
    2. Do not invent company names.
    3. Do not invent features or pricing.
    4. Use only supplied research evidence.
    5. Every source URL must exactly match a supplied URL.
    6. If pricing is unknown, write:
       "Not publicly verified".
    7. Missing information does not mean a competitor
       lacks that feature.
    8. Distinguish observed weaknesses from assumptions.
    9. Identify genuine competitive gaps.
    10. Do not claim a market gap is unoccupied
        without sufficient evidence.
    11. Keep descriptions concise.
    12. Return a maximum of:
        - 5 direct competitors
        - 3 indirect competitors
        - 5 competitive gaps
        - 5 differentiation strategies
        - 5 competitive threats

    JSON OUTPUT RULES:

    1. Return ONLY valid JSON.
    2. Do not use markdown code fences.
    3. Do not include comments.
    4. Do not use trailing commas.
    5. All JSON keys and strings must use double quotes.
    6. Escape quotation marks inside strings.
    7. Use null instead of Python None.
    8. Use true or false instead of Python True or False.
    9. Do not truncate the response.
    10. Use empty arrays when information is unavailable.

    Return this exact structure:

    {
        "startup_idea": "string",
        "industry_overview": "string",

        "direct_competitors": [
            {
                "name": "string",
                "website": null,
                "competitor_type": "string",
                "description": "string",
                "target_customers": "string",
                "key_features": [],
                "pricing_model": "string",
                "strengths": [],
                "weaknesses": [],
                "source_urls": []
            }
        ],

        "indirect_competitors": [
            {
                "name": "string",
                "website": null,
                "competitor_type": "string",
                "description": "string",
                "target_customers": "string",
                "key_features": [],
                "pricing_model": "string",
                "strengths": [],
                "weaknesses": [],
                "source_urls": []
            }
        ],

        "competitive_gaps": [
            {
                "gap": "string",
                "explanation": "string",
                "opportunity_for_startup": "string",
                "supporting_sources": []
            }
        ],

        "differentiation_strategies": [],
        "competitive_threats": [],
        "overall_assessment": "string"
    }
    """

    user_prompt = f"""
    STARTUP IDEA:

    {startup_idea}

    TARGET MARKET:

    {target_market}

    MARKET RESEARCH FROM AGENT 1:

    {json.dumps(market_research, ensure_ascii=False)}

    COMPETITOR RESEARCH FROM TAVILY:

    {json.dumps(competitor_data, ensure_ascii=False)}

    Analyze the evidence and produce the competitor report.

    Remember:
    - Do not invent information.
    - Use exact source URLs.
    - Return valid JSON only.
    """

    return system_prompt, user_prompt


# ==========================================
# ANALYZE COMPETITORS
# ==========================================

def analyze_competitors(
    startup_idea,
    target_market,
    market_research,
    competitor_data
):

    system_prompt, user_prompt = create_analysis_prompt(
        startup_idea,
        target_market,
        market_research,
        competitor_data
    )

    max_retries = 3

    for attempt in range(max_retries):

        print(
            f"\nGenerating competitor report "
            f"(Attempt {attempt + 1}/{max_retries})..."
        )

        try:

            response = generate_response(
                system_prompt,
                user_prompt
            )

            # Extract JSON
            parsed_data = extract_json(response)

            # Validate using Pydantic
            report = CompetitorAnalysisReport.model_validate(
                parsed_data
            )

            print("JSON validation successful!")

            return report

        except (
            json.JSONDecodeError,
            ValueError,
            ValidationError
        ) as e:

            print(
                f"Invalid model output: {e}"
            )

            if attempt < max_retries - 1:

                user_prompt = f"""
                Your previous response contained invalid JSON
                or did not match the required schema.

                Fix the errors and return a COMPLETE,
                valid JSON object.

                Do not add markdown or explanations.

                Previous invalid response:

                {response[:12000]}

                Original task:

                {startup_idea}

                Target market:

                {target_market}

                Research evidence:

                {json.dumps(competitor_data, ensure_ascii=False)}

                Required structure:

                {system_prompt}

                Return valid JSON only.
                """

                time.sleep(1)

            else:

                raise RuntimeError(
                    "Competitor analysis failed after "
                    f"{max_retries} attempts."
                ) from e

        except OpenAIError as e:

            raise RuntimeError(
                f"OpenRouter API error: {e}"
            ) from e

    raise RuntimeError(
        "Competitor analysis could not be completed."
    )


# ==========================================
# VERIFY SOURCE URLS
# ==========================================

def verify_sources(report, competitor_data):

    valid_urls = {
        item["url"]
        for item in competitor_data
    }

    for competitor in (
        report.direct_competitors
        + report.indirect_competitors
    ):

        competitor.source_urls = [
            url
            for url in competitor.source_urls
            if url in valid_urls
        ]

        if competitor.website not in valid_urls:
            competitor.website = None

    for gap in report.competitive_gaps:

        gap.supporting_sources = [
            url
            for url in gap.supporting_sources
            if url in valid_urls
        ]

    return report


# ==========================================
# MAIN AGENT FUNCTION
# ==========================================

def run_competitor_analysis(
    startup_idea,
    market_research,
    target_market="India"
):

    print("\n" + "=" * 55)
    print("AGENT 2: COMPETITOR ANALYST")
    print("=" * 55)

    # Step 1: Generate queries

    print("\n[1/4] Generating research queries...")

    queries = generate_competitor_queries(
        startup_idea,
        target_market
    )

    for query in queries:
        print("-", query)

    # Step 2: Tavily research

    print("\n[2/4] Collecting competitor information...")

    competitor_data = collect_competitor_data(
        queries
    )

    if not competitor_data:

        raise RuntimeError(
            "No competitor research results found."
        )

    print(
        f"\nCollected {len(competitor_data)} sources."
    )

    # Step 3: LLM analysis

    print("\n[3/4] Analyzing competitors...")

    report = analyze_competitors(
        startup_idea=startup_idea,
        target_market=target_market,
        market_research=market_research,
        competitor_data=competitor_data
    )

    # Step 4: Verify sources

    print("\n[4/4] Verifying source URLs...")

    report = verify_sources(
        report,
        competitor_data
    )

    print("\nCompetitor analysis completed!")

    return {

        "report": report,

        "sources": competitor_data,

        "queries": queries

    }