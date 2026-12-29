import os
import json

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_tavily import TavilySearch

load_dotenv()

API_KEY = os.getenv("TAVILY_API_KEY")

if not API_KEY:
    raise ValueError("TAVILY Key is missing")

search_tool = TavilySearch(
    max_results=5,
    topic="general",
    # include_answer=False,
    # include_raw_content=False,
    # include_images=False,
    #include_image_descriptions=False,
    # search_depth="basic",
    # time_range="day",
    # include_domains=None,
    # exclude_domains=None,
    # country=None
    # include_favicon=False
    include_usage=True
)

@tool
def web_search(query:str) -> str:
    """
    Search the internet for current information.
    Use this tool to find recent facts, technical information,
    news, documentation, and reliable research sources.
    """

    results = search_tool.invoke({"query":query})

    return json.dumps(results,indent=2)


