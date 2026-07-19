from duckduckgo_search import DDGS


def web_search(query):
    """Search the web for recent sports information."""
    results = []

    with DDGS() as ddgs:
        for item in ddgs.text(query, max_results=5):
            results.append(item["body"])

    return "\n".join(results)