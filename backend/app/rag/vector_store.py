"""
File: vector_store.py

Purpose:
Create a FAISS vector database from farmer scheme documents.
"""

import os

from dotenv import load_dotenv

from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import TextLoader

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


# Load environment variables
load_dotenv()


def load_documents():
    """Load all scheme text files."""

    loader = DirectoryLoader(
        "data/rag",
        glob="*.txt",
        loader_cls=TextLoader
    )

    documents = loader.load()

    return documents


def create_vector_store(documents):
    """Create the FAISS vector database."""

    embeddings = OpenAIEmbeddings(
        api_key=os.getenv("OPENAI_API_KEY")
    )

    vector_db = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )

    vector_db.save_local("data/faiss_db")

    return vector_db


if __name__ == "__main__":

    print("\nLoading Documents...")

    documents = load_documents()

    print(f"Documents Loaded : {len(documents)}")

    print("\nCreating Embeddings...")

    create_vector_store(documents)

    print("\nFAISS Database Created Successfully!")

    print("\nSaved to : data/faiss_db")