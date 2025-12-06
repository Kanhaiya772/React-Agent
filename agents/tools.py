# agents/tools.py
# [1] Routes action names to real implementations.
# [2] We keep signatures simple: (text: str) -> str

from typing import Callable, Dict, Any
import json
import textwrap
import asyncio

# existing, already-tested tools
from tools.web_search import web_search           # returns list of dicts
from tools.rag_retriever import retrieve_relevant_docs  # returns list of Documents
from tools.summarizer import summarize_text       # async -> str


def _fmt_search_results(items: Any, k: int = 3) -> str:
    """Format top-K web results into a compact text block."""
    if not items:
        return "No web results."
    out = []
    for i, r in enumerate(items[:k], 1):
        title = r.get("title") or r.get("title_long") or "Untitled"
        link = r.get("href") or r.get("link") or ""
        snippet = r.get("body") or r.get("snippet") or r.get("description") or ""
        out.append(f"[{i}] {title}\nURL: {link}\nSnippet: {snippet}")
    return "\n\n".join(out)


def _fmt_docs(docs: Any, k: int = 3) -> str:
    """Format top-K FAISS/RAG docs into a compact text block."""
    if not docs:
        return "No internal docs found."
    parts = []
    for i, d in enumerate(docs[:k], 1):
        chunk = (d.page_content or "").strip().replace("\n", " ")
        if len(chunk) > 600:
            chunk = chunk[:600] + "..."
        src = d.metadata.get("source") if hasattr(d, "metadata") else ""
        parts.append(f"[{i}] SOURCE: {src}\nCONTENT: {chunk}")
    return "\n\n".join(parts)


def action_search(q: str) -> str:
    """Call DuckDuckGo search and format."""
    try:
        results = web_search(q, num_results=5)
        return _fmt_search_results(results, k=3)
    except Exception as e:
        return f"ERROR: search failed: {e}"


def action_rag_retrieve(q: str) -> str:
    """Retrieve internal docs and format."""
    try:
        docs = retrieve_relevant_docs(q)
        return _fmt_docs(docs, k=3)
    except Exception as e:
        return f"ERROR: rag_retrieve failed: {e}"


def action_summarize(text: str) -> str:
    """Wrap the async summarizer in a blocking call for simplicity."""
    try:
        return asyncio.run(summarize_text(text))
    except RuntimeError:
        # if already in an event loop (rare in plain scripts), create a new one
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        return loop.run_until_complete(summarize_text(text))
    except Exception as e:
        return f"ERROR: summarize failed: {e}"


# public: a registry the controller can dispatch to
TOOLS: Dict[str, Callable[[str], str]] = {
    "search": action_search,
    "rag_retrieve": action_rag_retrieve,
    "summarize": action_summarize,
}
