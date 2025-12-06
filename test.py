# test_all.py
import os
import asyncio
from dotenv import load_dotenv

# Azure OpenAI imports
from openai import AzureOpenAI
from langchain_openai import OpenAIEmbeddings

# # Tools
# from tools.web_search import web_search
# from tools.summarizer import summarize_text
# from tools.rag_retriever import retrieve_relevant_docs

load_dotenv()

# ---------------------------
# TEST 1: CHECK AZURE MODEL
# ---------------------------
def test_azure_model():
    print("\n=== TEST 1: Azure OpenAI Model ===")

    try:
        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION")
        )

        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=[{"role": "user", "content": "Say: Model working"}]
        )

        print("Azure Model Response:", response.choices[0].message.content)
    except Exception as e:
        print("Azure Model FAILED:", e)


################################## 
from azure.core.credentials import AzureKeyCredential
from openai import AzureOpenAI

def test_embeddings():
    print("\n=== TEST 2: Azure Embeddings ===")

    try:
        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION")
        )

        response = client.embeddings.create(
            input=["Hello world"],
            model=os.getenv("AZURE_EMBEDDING_DEPLOYMENT")
        )

        item = response.data[0]
        print("Embedding length:", len(item.embedding))
        print("First 5 values:", item.embedding[:5])

    except Exception as e:
        print("Embeddings FAILED:", e)

# # ---------------------------
# # TEST 3: BUILD FAISS INDEX
# # ---------------------------
# def test_faiss_build():
#     print("\n=== TEST 3: FAISS Index Build ===")

#     # ensure data folder exists
#     os.makedirs("data", exist_ok=True)

#     # create a simple sample document
#     with open("data/test_doc.txt", "w") as f:
#         f.write("This is a test internal document about AI agents and LangChain ReAct patterns.")

#     # os.system("python rag/build_index.py')


# # ---------------------------
# # TEST 4: RAG RETRIEVAL
# # ---------------------------
# def test_rag_retrieval():
#     print("\n=== TEST 4: RAG Retrieval ===")

#     try:
#         docs = retrieve_relevant_docs("What is this document about?")
#         for d in docs:
#             print("Retrieved Doc:", d.page_content[:150])
#     except Exception as e:
#         print("RAG Retrieval FAILED:", e)


# # ---------------------------
# # TEST 5: SUMMARIZER (async)
# # ---------------------------
# async def test_summarizer():
#     print("\n=== TEST 5: Summarizer Tool ===")

#     try:
#         result = await summarize_text(
#             "LangChain is a framework for building LLM-powered agents using tools like search and summarization."
#         )
#         print("Summary:", result)
#     except Exception as e:
#         print("Summarizer FAILED:", e)


# # ---------------------------
# # TEST 6: WEB SEARCH
# # ---------------------------
# def test_web_search():
#     print("\n=== TEST 6: Web Search ===")

#     try:
#         results = web_search("What is LangChain?")
#         print("Top result snippet:", results[0] if results else "No results")
#     except Exception as e:
#         print("Web Search FAILED:", e)


# # ---------------------------
# # RUN ALL TESTS
# # ---------------------------
if __name__ == "__main__":
    test_azure_model()
    test_embeddings()
    # test_faiss_build()
    # test_rag_retrieval()
    # asyncio.run(test_summarizer())
    # test_web_search()

#     print("\n=== ALL TESTS FINISHED ===\n")
