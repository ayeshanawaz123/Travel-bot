# nodes/travel_tips.py
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def travel_tips_node(state):
    query = state["user_query"]
    prompt = f"Provide travel tips, safety advice, and transportation info for: {query}."
    response = llm.invoke(prompt)
    return {"response": response.content}