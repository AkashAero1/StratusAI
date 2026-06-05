from langgraph.graph import StateGraph, END
from backend.graph.state import ConsultantState
from backend.graph.nodes import (
    intake_agent,
    research_agent,
    framework_agent,
    options_agent,
    critic_agent,
    recommendation_agent,
    report_generator
)


def build_graph() -> StateGraph:
    graph = StateGraph(ConsultantState)

    graph.add_node("intake", intake_agent)
    graph.add_node("research", research_agent)
    graph.add_node("framework", framework_agent)
    graph.add_node("options", options_agent)
    graph.add_node("critic", critic_agent)
    graph.add_node("recommendation", recommendation_agent)
    graph.add_node("report", report_generator)

    graph.set_entry_point("intake")
    graph.add_edge("intake", "research")
    graph.add_edge("research", "framework")
    graph.add_edge("framework", "options")
    graph.add_edge("options", "critic")
    graph.add_edge("critic", "recommendation")
    graph.add_edge("recommendation", "report")
    graph.add_edge("report", END)

    return graph.compile()


consultant_graph = build_graph()
