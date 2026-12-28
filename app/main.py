from app.core.llm import get_llm
from app.tools.search import web_search


def test_llm():
    print("\n========== OLLAMA TEST ==========")

    llm = get_llm()

    response = llm.invoke(
        "Explain Agentic AI in three simple sentences."
    )

    print(response.content)


def test_search():
    print("\n========== TAVILY SEARCH TEST ==========")

    results = web_search.invoke({
        "query": "Latest developments in Agentic AI"
    })

    print(results)


if __name__ == "__main__":
    test_llm()
    test_search()