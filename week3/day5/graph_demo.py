from typing import TypedDict
from langgraph.graph import END , StateGraph

# Create the state
class State(TypedDict):
    number:int

# Create the nodes
def double(state: State) :
    new_number = state["number"]*2
    print("IN_double:",new_number)
    return {"number":new_number}   

def finish(state: State):
    print("IN_finish:",state["number"])
    return {"number":state["number"]}

#Helper function (not a node)
def decision(state:State):
    if state["number"]<=100:
        return "double"
    return "finish"

# Build the graph
builder = StateGraph(State)

builder.add_node("double",double)
builder.add_node("finish",finish)

builder.set_entry_point("double")
builder.add_conditional_edges(
    "double",
    decision,
    {"double": "double", "finish": "finish"},
)
builder.add_edge("finish",END)

# 5. Compile and run
graph = builder.compile()

if __name__ == "__main__":
    result = graph.invoke({"number": 5})

