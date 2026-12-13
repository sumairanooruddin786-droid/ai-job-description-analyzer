"""START -> extract -> classify -> skills -> report -> END (stops early on invalid input)."""
from langgraph.graph import END, START, StateGraph

from . import nodes


def build_graph():
    g = StateGraph(nodes.State)
    g.add_node("extract", nodes.extract)
    g.add_node("classify", nodes.classify)
    g.add_node("analyze_skills", nodes.analyze_skills)
    g.add_node("build_report", nodes.build_report)
    g.add_edge(START, "extract")
    g.add_conditional_edges("extract", lambda s: END if s.get("error") else "classify",
                            ["classify", END])
    g.add_edge("classify", "analyze_skills")
    g.add_edge("analyze_skills", "build_report")
    g.add_edge("build_report", END)
    return g.compile()


pipeline = build_graph()
