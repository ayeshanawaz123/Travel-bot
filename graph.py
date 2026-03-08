# graph.py

from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END

from nodes.router import router_node
from nodes.place_info import place_info_node
from nodes.hotel_info import hotel_info_node
from nodes.food_info import food_info_node
from nodes.travel_tips import travel_tips_node


class AgentState(TypedDict):
    user_query: Optional[str]
    task: Optional[str]
    response: Optional[str]
    context: Optional[str]  # optional conversation memory


def build_graph():

    builder = StateGraph(AgentState)

    builder.add_node("router", router_node)
    builder.add_node("place_info", place_info_node)
    builder.add_node("hotel_info", hotel_info_node)
    builder.add_node("food_info", food_info_node)
    builder.add_node("travel_tips", travel_tips_node)

    builder.set_entry_point("router")

    builder.add_conditional_edges(
        "router",
        lambda state: state["task"],
        {
            "place_info": "place_info",
            "hotel_info": "hotel_info",
            "food_info": "food_info",
            "travel_tips": "travel_tips",
        }
    )

    builder.add_edge("place_info", END)
    builder.add_edge("hotel_info", END)
    builder.add_edge("food_info", END)
    builder.add_edge("travel_tips", END)

    return builder.compile()