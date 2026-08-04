"""
File: chain.py

Purpose:
Build the LangChain RAG pipeline.
"""

import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from app.rag.retriever import get_retriever
from app.rag.prompt import get_prompt

load_dotenv()

retriever = get_retriever()

prompt = get_prompt()

llm = ChatOpenAI(
    model="gpt-5.5",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)


def format_docs(documents):
    """Convert LangChain Documents into plain text."""

    return "\n\n".join(
        doc.page_content for doc in documents
    )


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
        "history": lambda _: ""
    }
    | prompt
    | llm
    | StrOutputParser()
)