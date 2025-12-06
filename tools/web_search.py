from duckduckgo_search import DDGS

def web_search(query: str, num_results: int = 5):
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=num_results)
            return list(results)
    except Exception as e:
        return {"error": str(e)}
