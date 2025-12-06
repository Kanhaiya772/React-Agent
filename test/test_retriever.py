# test_retriever.py
from tools.rag_retriever import retrieve_relevant_docs

def test_retriever():
    print("Running RAG retrieval test...\n")
    
    docs = retrieve_relevant_docs("What is LangChain?")
    
    print(f"Retrieved: {len(docs)} documents\n")
    for d in docs:
        print("---- Document ----")
        print(d.page_content[:300])
        print("\n")

if __name__ == "__main__":
    test_retriever()
