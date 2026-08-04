"""
File: retriever.py

Purpose:
Load the FAISS vector database and retrieve relevant documents.
"""

import os

from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


# Load environment variables
load_dotenv()


def get_retriever():
    """Load the FAISS vector database."""

    embeddings = OpenAIEmbeddings(
        api_key=os.getenv("OPENAI_API_KEY")
    )

    vector_db = FAISS.load_local(
        "data/faiss_db",
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 2}
    )

    return retriever