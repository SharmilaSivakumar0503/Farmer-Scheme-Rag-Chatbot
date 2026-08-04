"""
File: rag_service.py

Purpose:
Expose the LangChain RAG pipeline.
"""

from app.rag.chain import rag_chain


def ask_question(question: str):

    answer = rag_chain.invoke(question)

    return {
        "answer": answer
    }