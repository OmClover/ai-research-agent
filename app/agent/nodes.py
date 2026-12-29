import json
import re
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

def search_node(state: ResearchState):
    """Search the web using generated queries."""

    all_results = state.get("search_results", [])
    existing_urls = set()

    # Identify previously collected URLs
    for result in all_results:
        data = json.loads(result)
        existing_urls.add(data["url"])

    # Execute each search query
    for query in state["search_queries"]:

        results = web_search.invoke({
            "query": query
        })

        search_data = json.loads(results)

        # Extract individual search results
        for item in search_data.get("results", []):

            url = item.get("url")

            # Avoid duplicate sources
            if url and url not in existing_urls:
                all_results.append(json.dumps({
                    "query": query,
                    "title": item.get("title"),
                    "url": url,
                    "content": item.get("content")
                }))

                existing_urls.add(url)

    return {
        "search_results": all_results,
        "search_count": state.get("search_count", 0) + 1
    }

def analysis_node(state: ResearchState):
    """Analyse collected search results and evaluate research sufficiency."""

    results = "\n\n".join(state["search_results"])

    prompt = f"""
    You are an expert research analyst.

    Research Topic:
    {state['topic']}

    Collected Research:
    {results}

    Analyse the collected information.

    Tasks:
    1. Summarize the important findings.
    2. Identify missing information.
    3. Identify areas that need further research.
    4. Decide whether the research is sufficient.

    Return your response in this format:

    ANALYSIS:
    [Your analysis]

    SUFFICIENT:
    [YES or NO]
    """

    response = llm.invoke(prompt)

    analysis_text = response.content.strip()

    match = re.search(
    r"SUFFICIENT\s*:\s*(YES|NO)",
    analysis_text,
    re.IGNORECASE
)

    is_sufficient = bool(
        match and match.group(1).upper() == "YES"
    )

    return {
            "analysis": analysis_text,
            "is_sufficient": is_sufficient
        }

def refinement_node(state: ResearchState):
    """Generate additional search queries based on research gaps."""

    prompt = f"""
    You are a research refinement assistant.

    Research Topic:
    {state['topic']}

    Previous Analysis:
    {state['analysis']}

    Generate exactly 3 new search queries.

    Requirements:
    - Focus on missing information.
    - Address the gaps identified in the analysis.
    - Do not repeat previous search queries.
    - Return only queries, one per line.
    """

    response = llm.invoke(prompt)

    queries = [
        line.strip().lstrip("0123456789.-) ")
        for line in response.content.splitlines()
        if line.strip()
    ]

    return {
        "search_queries": queries[:3]
    }

def report_node(state: ResearchState):
    """Generate the final research report."""

    results = "\n\n".join(state["search_results"])

    prompt = f"""
    You are an expert research report writer.

    Research Topic:
    {state['topic']}

    Research Findings:
    {results}

    Previous Analysis:
    {state['analysis']}

    Generate a comprehensive research report.

    Use the following structure:

    # Research Report: [Topic]

    ## 1. Introduction

    ## 2. Key Findings

    ## 3. Detailed Analysis

    ## 4. Applications

    ## 5. Challenges

    ## 6. Conclusion

    ## 7. References

    Requirements:
    - Use only information supported by the provided research.
    - Do not invent facts or sources.
    - Include source URLs in the references section.
    - Write in clear and professional language.
    """

    response = llm.invoke(prompt)

    return {
        "final_report": response.content.strip()
    }