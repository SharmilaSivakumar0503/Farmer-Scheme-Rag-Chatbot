"""
File: app.py

Purpose:
Streamlit UI for Farmer Schemes RAG Bot.
"""

import requests
import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="🌾 Farmer Schemes RAG Bot",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 Farmer Schemes RAG Bot")

# --------------------------------------------------
# Chat History
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# User Input
# --------------------------------------------------

if prompt := st.chat_input("Ask a question about Farmer Schemes..."):

    # Display user message
    st.chat_message("user").markdown(prompt)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Call FastAPI
    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={
            "question": prompt
        }
    )

    data = response.json()

    answer = data["answer"]

    # Display assistant message
    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )