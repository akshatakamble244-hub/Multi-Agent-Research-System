
from langchain_core.runnables import RunnableLambda

from agents.agentic import research_agent, analysis_agent


# Convert Agent Response into String
def get_agent_response(result):

    messages = result.get("messages", [])

    if not messages:
        return "Agent did not return any response."

    content = messages[-1].content

    # Handle normal string response
    if isinstance(content, str):
        return content

    # Handle list response from Gemini
    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, str):
                text_parts.append(item)

            elif isinstance(item, dict):
                if "text" in item:
                    text_parts.append(item["text"])

        return "\n".join(text_parts)

    return str(content)


# STEP 1: Research Agent
def run_research(query: str):

    result = research_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    return get_agent_response(result)


# STEP 2: Analysis Agent
def run_analysis(research_result: str):

    result = analysis_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": (
                    "Analyze the following research information "
                    "and prepare a detailed report:\n\n"
                    + research_result
                )
            }
        ]
    })

    return get_agent_response(result)


# STEP 3: LCEL Pipeline
research_pipeline = (
    RunnableLambda(run_research)
    | RunnableLambda(run_analysis)
)


# Main Function
def run_pipeline(query: str):

    return research_pipeline.invoke(query)
