from typing import TypedDict


class ResearchState(TypedDict):
    topic: str
    search_queries: list[str]
    search_results: list[str]
    analysis: str
    is_sufficient: bool
    search_count: int
    final_report: str