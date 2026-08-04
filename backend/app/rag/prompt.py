"""
File: prompt.py

Purpose:
Prompt template for Farmer Schemes chatbot.
"""

from langchain_core.prompts import ChatPromptTemplate


def get_prompt():

    prompt = ChatPromptTemplate.from_template(
        """
You are an expert assistant for Tamil Nadu Farmer Schemes.

Use the previous conversation and the retrieved context to answer the user's question.

Previous Conversation:
{history}

Retrieved Context:
{context}

Current Question:
{question}

Rules:
1. Answer ONLY using the retrieved context.
2. Use the previous conversation to understand references like "it", "that scheme", or "this".
3. If the answer is not available in the context, reply:
"I could not find that information."
"""
    )

    return prompt