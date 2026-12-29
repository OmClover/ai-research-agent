from langgraph.graph import StateGraph, START, END

from app.agent.state import ResearchState
from app.agent.nodes import (
    planner_node,
    search_node,
    analysis_node,
    refinement_node,
    report_node
)

MAX_SEARCH_ROUNDS = 3


# Conditional routing function
def route_after_analysis(state: ResearchState):
    """Decide whether to continue research or generate the report."""

    if state["is_sufficient"]:
        return "report"

    if state["search_count"] >= MAX_SEARCH_ROUNDS:
        return "report"

    return "refinement"


# Create workflow
workflow = StateGraph(ResearchState)


# Register nodes
workflow.add_node("planner", planner_node)
workflow.add_node("search", search_node)
workflow.add_node("analysis", analysis_node)
workflow.add_node("refinement", refinement_node)
workflow.add_node("report", report_node)


# Define execution flow
workflow.add_edge(START, "planner")
workflow.add_edge("planner", "search")
workflow.add_edge("search", "analysis")


# Conditional routing
workflow.add_conditional_edges(
    "analysis",
    route_after_analysis,
    {
        "refinement": "refinement",
        "report": "report"
    }
)


# Refinement sends execution back to search
workflow.add_edge("refinement", "search")

# Finish workflow
workflow.add_edge("report", END)


# Compile graph
research_graph = workflow.compile()