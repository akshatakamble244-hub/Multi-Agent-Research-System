# Multi-Agent Research System

An AI-powered Multi-Agent Research System built using Python, LangChain, LangGraph, Google Gemini, and Tavily. It automates web research, extracts website content, analyzes collected information, and generates structured research reports.

## 🚀 Features

- **AI-Powered Research:** Uses Google Gemini to understand research queries.
- **Multi-Agent Architecture:** Uses separate Research and Analysis Agents.
- **Web Search Integration:** Searches the internet using Tavily.
- **Website Scraping:** Extracts readable website content using BeautifulSoup.
- **Automated Analysis:** Identifies important facts, trends, and comparisons.
- **Research Report Generation:** Generates detailed and structured research reports.
- **Error Handling:** Handles invalid queries and tool execution errors.

## 🏗️ Architecture

```text
             User Research Query
                     |
                     v
              Research Agent
                     |
          +----------+----------+
          |                     |
          v                     v
      Tavily Search       Website Scraper
          |                     |
          +----------+----------+
                     |
                     v
             Research Findings
                     |
                     v
              Analysis Agent
                     |
          +----------+----------+
          |                     |
          v                     v
      Tavily Search       Website Scraper
                     |
                     v
           Final Research Report
```

The agents are connected using an LCEL pipeline with `RunnableLambda`.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain Expression Language (LCEL)
- LangGraph
- Google Gemini API
- Tavily Search API
- BeautifulSoup
- Requests
- Pydantic
- Streamlit (included in dependencies)

## 📂 Project Structure

```text
Multi-Agent-Research-System/
│
├── agents/
│   ├── __init__.py
│   └── agentic.py
│
├── chains/
│   ├── __init__.py
│   └── pipeline.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── tools/
│   ├── __init__.py
│   └── tools.py
│
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Multi-Agent-Research-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root directory.

Add your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**Important:** Never upload your `.env` file or API keys to GitHub.

## ▶️ How to Run

Start the application:

```bash
python main.py
```

Enter your research topic when prompted.

Type `exit` to stop the application.

## 💡 Example Research Query

```text
Enter your research query:
What is Generative AI and how is it used in healthcare?
```

The system performs web research, analyzes the collected information, and displays a final research report.

## 🔄 Workflow

1. User submits a research query.
2. Research Agent searches the web using Tavily.
3. Website Scraper extracts relevant website content when needed.
4. Research Agent returns its findings.
5. Analysis Agent analyzes the research information.
6. LCEL pipeline returns the final research report.

## 🎯 Project Objective

The objective of this project is to understand and implement multi-agent AI workflows, LLM integration, web search tools, website scraping, and automated research report generation using Python.

## 👩‍💻 Developer

**Akshata Mallappa Kamble**

GitHub: https://github.com/akshatakamble244-hub

LinkedIn: https://www.linkedin.com/in/akshata-kamble-a100b8384/
