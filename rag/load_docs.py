# rag/load_docs.py
import os
# from langchain.document_loaders import TextLoader, PyPDFLoader, DirectoryLoader
from langchain_community.document_loaders import TextLoader, PyPDFLoader, DirectoryLoader


def load_documents(folder_path: str):
    """
    Loads all documents from the given folder.

    Why we use loaders:
        - to read PDFs, text files, markdown files consistently
        - LangChain converts them into Document objects automatically

    What happens if we don't use a loader:
        - You would manually parse PDFs (very hard)
        - No metadata
        - No standardized structure

    Alternatives:
        - Unstructured library
        - pypdf directly
        - manual parsing
    """

    loaders = [
        DirectoryLoader(folder_path, glob="*.txt", loader_cls=TextLoader),
        DirectoryLoader(folder_path, glob="*.md", loader_cls=TextLoader),
        DirectoryLoader(folder_path, glob="*.pdf", loader_cls=PyPDFLoader),
    ]

    docs = []
    for loader in loaders:
        docs.extend(loader.load())

    return docs
