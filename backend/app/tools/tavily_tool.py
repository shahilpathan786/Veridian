from langchain.tools import tool
from tavily import TavilyClient
import os

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """
    Search the web and return detailed information relevant to the query.
    Useful for competitor analysis, market research, pricing, features,
    trends, and business intelligence.
    """

    results = tavily.search(
        query=query,
        max_results=10,
        search_depth="advanced"
    )

    output = []

    for idx, r in enumerate(results.get("results", []), start=1):
        output.append(
            f"""
Result {idx}

Title: {r.get('title', 'N/A')}

URL: {r.get('url', 'N/A')}

Content:
{r.get('content', 'N/A')}

----------------------------------------
"""
        )

    return "\n".join(output)