# nodes/food_info.py
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def food_info_node(state):
    query = state["user_query"]
    prompt = f"List popular local food, restaurants, and specialties for: {query}."
    response = llm.invoke(prompt)
    return {"response": response.content}