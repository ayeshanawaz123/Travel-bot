# nodes/hotel_info.py
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def hotel_info_node(state):
    query = state["user_query"]
    prompt = f"Suggest good hotels, approximate prices, and locations for: {query}."
    response = llm.invoke(prompt)
    return {"response": response.content}
    