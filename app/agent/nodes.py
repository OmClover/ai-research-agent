import json

from app.core.llm import get_llm
from app.tools.search import web_search
from app.agent.state import ResearchState


llm = get_llm()

MAX_SEARCH_ROUNDS = 3

def planner_node(state: ResearchState):
    """Generate search queries based on the research topic."""

    prompt = f"""
    You are a research planning assistant.

    Research topic:
    {state['topic']}

    Generate exactly 3 different web search queries.

    Requirements:
    - Cover different aspects of the topic.
    - Prefer specific and informative queries.
    - Return only the queries, one per line.
    - Do not add numbering or explanations.
    """

    response = llm.invoke(prompt)

    queries = [
        line.strip().lstrip("0123456789.-) ")
        for line in response.content.splitlines()
        if line.strip()
    ]

    return {
        "search_queries": queries[:3],
        "search_count": 0,
    }
