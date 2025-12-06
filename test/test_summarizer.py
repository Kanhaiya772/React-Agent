# test_summarizer.py
import asyncio
from tools.summarizer import summarize_text

async def test_summary():
    text = """
    LangChain is a popular framework for building LLM-based agents. 
    It supports tools, RAG pipelines, ReAct-style reasoning, and multi-step workflows.
    """
    result = await summarize_text(text)
    print("\nSUMMARY RESULT:\n")
    print(result)

if __name__ == "__main__":
    asyncio.run(test_summary())
