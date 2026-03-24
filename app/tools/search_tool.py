from duckduckgo_search import DDGS
from langchain_core.tools import tool


@tool
def search(query: str) -> str:
    """Search the web for current events, real-time information, or any factual query.
    Always use this tool when the user asks about recent news, current events,
    or anything that requires up-to-date information.

    Args:
        query: The search query string to look up on the web.
    """
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
        if not results:
            return "No results found."
        # Return multiple results with title + snippet for better context
        formatted = []
        for i, r in enumerate(results, 1):
            title = r.get("title", "")
            body = r.get("body", "")
            href = r.get("href", "")
            formatted.append(f"{i}. {title}\n   {body}\n   Source: {href}")
        return "\n\n".join(formatted)


def get_search_tool():
    return search