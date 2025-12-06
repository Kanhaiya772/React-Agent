# test_load_docs.py
from rag.load_docs import load_documents

def test_load():
    docs = load_documents("data")
    print(f"Loaded {len(docs)} documents")
    for d in docs:
        print("---- Document ----")
        print(d.page_content[:200])

if __name__ == "__main__":
    test_load()
