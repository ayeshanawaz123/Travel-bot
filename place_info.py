# nodes/place_info.py
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def place_info_node(state):
    query = state["user_query"]
    prompt = f"Provide detailed travel info, attractions, and tips for: {query}."
    response = llm.invoke(prompt)
    return {"response": response.content}