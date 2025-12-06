# test_web_search.py
from tools.web_search import web_search

def test_search():
    print("Running web search test...\n")

    results = web_search("What is LangChain?")
    
    if isinstance(results, dict) and "error" in results:
        print("ERROR:", results["error"])
        return

    print(f"Retrieved {len(results)} search results.\n")

    # Print first 2 results
    for idx, r in enumerate(results[:2], start=1):
        print(f"--- Result {idx} ---")
        print("Title:", r.get("title"))
        print("Link:", r.get("link"))
        print()

if __name__ == "__main__":
    test_search()
