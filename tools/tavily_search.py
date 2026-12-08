from tavily import TavilyClient

from config.config import (
    TAVILY_API_KEY,
    validate_config
)

validate_config()

tavily = TavilyClient(api_key=TAVILY_API_KEY)


def search_web(query, max_results=5):

    response = tavily.search(
        query=query,
        search_depth="advanced",
        max_results=max_results,
        include_answer=True
    )

    return response
