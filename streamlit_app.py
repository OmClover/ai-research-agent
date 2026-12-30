import streamlit as st
import json
from datetime import datetime

from app.agent.graph import research_graph


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔍",
    layout="wide"
)


# --------------------------------
# SESSION STATE
# --------------------------------

if "research_history" not in st.session_state:
    st.session_state.research_history = []

if "current_report" not in st.session_state:
    st.session_state.current_report = None

if "current_sources" not in st.session_state:
    st.session_state.current_sources = []


# --------------------------------
# HEADER
# --------------------------------

st.title("🔍 AI Research Agent")

st.markdown(
    """
    Research any topic using autonomous AI research,
    web search, analysis and report generation.
    """
)

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.header("Research Settings")

    st.info("Powered by LangGraph, OpenRouter and Tavily")

    st.divider()

    st.subheader("Research History")

    if st.session_state.research_history:

        for index, item in enumerate(
            reversed(st.session_state.research_history)
        ):
            if st.button(
                item["topic"],
                key=f"history_{index}",
                use_container_width=True
            ):
                st.session_state.current_report = item["report"]
                st.session_state.current_sources = item["sources"]

    else:
        st.caption("No research history available.")


# --------------------------------
# RESEARCH INPUT
# --------------------------------

st.subheader("Start New Research")

topic = st.text_area(
    "Enter your research topic",
    placeholder="Example: Impact of Agentic AI on software development",
    height=100
)

start_research = st.button(
    "🚀 Start Research",
    type="primary",
    use_container_width=True
)


# --------------------------------
# RESEARCH EXECUTION
# --------------------------------

if start_research:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        initial_state = {
            "topic": topic.strip(),
            "search_queries": [],
            "search_results": [],
            "analysis": "",
            "is_sufficient": False,
            "search_count": 0,
            "final_report": ""
        }

        try:

            with st.spinner(
                "AI Research Agent is researching your topic..."
            ):

                result = research_graph.invoke(
                    initial_state,
                    config={"recursion_limit": 30}
                )

            report = result.get("final_report", "")
            sources = result.get("search_results", [])

            if not report.strip():

                st.error("Research completed, but no report was generated.")

            else:

                st.session_state.current_report = report
                st.session_state.current_sources = sources

                st.session_state.research_history.append({
                    "topic": topic.strip(),
                    "report": report,
                    "sources": sources,
                    "date": datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    )
                })

                st.success("Research completed successfully!")

        except Exception as e:

            st.error(f"Research failed: {str(e)}")


# --------------------------------
# DISPLAY REPORT
# --------------------------------

if st.session_state.current_report:

    st.divider()

    st.header("📄 Research Report")

    st.markdown(st.session_state.current_report)

    st.download_button(
        label="⬇️ Download Research Report",
        data=st.session_state.current_report,
        file_name="research_report.md",
        mime="text/markdown",
        use_container_width=True
    )


# --------------------------------
# DISPLAY SOURCES
# --------------------------------

if st.session_state.current_sources:

    st.divider()

    st.header("🔗 Research Sources")

    for index, source in enumerate(
        st.session_state.current_sources,
        start=1
    ):

        try:

            data = json.loads(source)

            title = data.get("title", "Untitled Source")
            url = data.get("url", "")
            content = data.get("content", "")

            with st.expander(f"{index}. {title}"):

                if url:
                    st.markdown(f"**URL:** [{url}]({url})")

                st.write(content)

        except (json.JSONDecodeError, TypeError):
            continue