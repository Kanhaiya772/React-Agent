from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from rag.load_docs import load_documents

def build_faiss_index(docs_folder="data", index_path="rag/faiss_index"):
    print("Loading documents...")
    docs = load_documents(docs_folder)
    print(f"Loaded {len(docs)} documents.")

    print("Initializing HF embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Building FAISS index...")
    vector_store = FAISS.from_documents(docs, embeddings)

    print("Saving FAISS index...")
    vector_store.save_local(index_path)
    print("DONE.")


if __name__ == "__main__":
    build_faiss_index()
