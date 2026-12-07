from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
import os

# Load API keys from .env
load_dotenv()

# Initialize Tavily
tavily_api_key = os.getenv("TAVILY_API_KEY")

tavily_client = TavilyClient(
    api_key=tavily_api_key
)


# TOOL 1: Tavily Web Search
def tavily_search(query: str) -> str:
    """
    Search the internet using Tavily.
    """

    try:
        response = tavily_client.search(
            query=query,
            max_results=5
        )

        results = []

        for item in response.get("results", []):
            results.append(
                f"Title: {item.get('title')}\n"
                f"URL: {item.get('url')}\n"
                f"Content: {item.get('content')}\n"
            )

        return "\n".join(results) if results else "No results found."

    except Exception as e:
        return f"Tavily Search Error: {str(e)}"


# TOOL 2: BeautifulSoup Web Scraper
def scrape_website(url: str) -> str:
    """
    Extract readable text from a website using BeautifulSoup.
    """

    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "lxml"
        )

        # Remove unnecessary HTML elements
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header"
        ]):
            element.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return text[:10000]

    except Exception as e:
        return f"Website Scraping Error: {str(e)}"
