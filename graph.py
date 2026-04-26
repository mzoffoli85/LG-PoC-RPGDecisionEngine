from langgraph.graph import StateGraph, START, END
from state import RPGState
from nodes import init_node, scene_node, decision_node, outcome_node, statuscheck_node


def _route(state: RPGState) -> str:
    return "scene" if state["vivo"] else END


def build_graph():
    graph = StateGraph(RPGState)

    graph.add_node("init",        init_node)
    graph.add_node("scene",       scene_node)
    graph.add_node("decision",    decision_node)
    graph.add_node("outcome",     outcome_node)
    graph.add_node("statuscheck", statuscheck_node)

    graph.add_edge(START,       "init")
    graph.add_edge("init",      "scene")
    graph.add_edge("scene",     "decision")
    graph.add_edge("decision",  "outcome")
    graph.add_edge("outcome",   "statuscheck")

    graph.add_conditional_edges("statuscheck", _route)

    return graph.compile()
