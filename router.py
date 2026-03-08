def router_node(state):
    query = state["user_query"].lower()

    if any(word in query for word in ["hotel", "stay", "room"]):
        return {"task": "hotel_info"}
    elif any(word in query for word in ["food", "restaurant", "eat"]):
        return {"task": "food_info"}
    elif any(word in query for word in ["tip", "advice", "travel"]):
        return {"task": "travel_tips"}
    else:
        return {"task": "place_info"}