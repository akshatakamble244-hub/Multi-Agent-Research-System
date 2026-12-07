
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

from tools.tools import tavily_search, scrape_website
from config.settings import MODEL_NAME, TEMPERATURE


# Gemini LLM
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    temperature=TEMPERATURE
)


# TOOL 1: Tavily Search
@tool
def search_tool(query: str) -> str:
    """Search the internet for research information using Tavily."""
    return tavily_search(query)


# TOOL 2: Website Scraper
@tool
def scraper_tool(url: str) -> str:
    """Extract text and information from a given website URL."""
    return scrape_website(url)


# Research Agent
research_agent = create_agent(
    model=llm,
    tools=[search_tool, scraper_tool],
    system_prompt="""
    You are an expert Research Agent.

    Your responsibilities:
    1. Understand the user's research query.
    2. Search the internet using Tavily.
    3. Scrape useful websites when needed.
    4. Collect relevant information.
    5. Provide accurate research findings.

    Do not invent information.
    """
)


# Analysis Agent
analysis_agent = create_agent(
    model=llm,
    tools=[search_tool, scraper_tool],
    system_prompt="""
    You are an expert Research Analysis Agent.

    Your responsibilities:
    1. Analyze the research information.
    2. Identify important facts and trends.
    3. Compare information from different sources.
    4. Prepare a clear and structured summary.
    5. Mention limitations if information is insufficient.

    Do not invent facts.
    """
)
