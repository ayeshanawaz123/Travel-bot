# app.py
import streamlit as st
from graph import build_graph

st.set_page_config(page_title="AI Travel Guide", layout="wide")
st.title("🌏 AI Travel Guide Chatbot")

graph = build_graph()

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask about a place, hotel, food, or tips...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    state = {
        "user_query": user_input,
        "task": None,
        "response": None
    }

    result = graph.invoke(state)
    response = result["response"]

    st.session_state.messages.append({"role": "assistant", "content": response})

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])