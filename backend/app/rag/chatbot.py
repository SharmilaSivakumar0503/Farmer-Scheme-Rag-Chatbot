"""
File: chatbot.py

Purpose:
Farmer Schemes RAG Chatbot with Conversation Memory.
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from app.rag.retriever import get_retriever
from app.rag.prompt import get_prompt


# Load environment variables
load_dotenv()

# Load retriever
retriever = get_retriever()

# Load prompt template
prompt_template = get_prompt()

# Load GPT model
llm = ChatOpenAI(
    model="gpt-5.5",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Store conversation history
chat_history = []

print("\n🌾 Farmer Schemes Chatbot")
print("Type 'exit' to quit.\n")


while True:

    question = input("You : ")

    if question.lower() == "exit":
        break

    # Search FAISS
    docs = retriever.invoke(question)

    context = "\n\n".join(doc.page_content for doc in docs)

    # Convert chat history into text
    history = ""

    for chat in chat_history:
        history += f"{chat['role']}: {chat['content']}\n"

    # Create prompt
    prompt = prompt_template.format(
        history=history,
        context=context,
        question=question
    )

    # Get GPT response
    response = llm.invoke(prompt)

    answer = response.content

    print("\nBot:")
    print(answer)
    print("-" * 80)

    # Save user question
    chat_history.append(
        {
            "role": "User",
            "content": question
        }
    )

    # Save bot answer
    chat_history.append(
        {
            "role": "Assistant",
            "content": answer
        }
    )