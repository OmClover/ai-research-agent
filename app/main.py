from app.agent.graph import research_graph


def run_research():
    print("\n========== AI RESEARCH AGENT ==========")

    topic = input("\nEnter your research topic: ").strip()

    if not topic:
        print("Error: Research topic cannot be empty.")
        return

    # Initialize research state
    initial_state = {
        "topic": topic,
        "search_queries": [],
        "search_results": [],
        "analysis": "",
        "is_sufficient": False,
        "search_count": 0,
        "final_report": ""
    }

    print("\nResearch started...")

    try:
        result = research_graph.invoke(
            initial_state,
            config={"recursion_limit": 30}
        )

        print("\n========== FINAL RESEARCH REPORT ==========\n")
        print(result["final_report"])

        print("\n========== RESEARCH SUMMARY ==========")
        print(f"Total search rounds: {result['search_count']}")
        print(f"Total sources collected: {len(result['search_results'])}")

    except Exception as e:
        print(f"\nResearch failed: {e}")


if __name__ == "__main__":
    run_research()