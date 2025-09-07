"""Custom tools for the agent to use."""
from typing import List
from langchain_community.utilities import SerpAPIWrapper
from langchain.tools import Tool

def get_custom_tools() -> List:
    """
    Returns a list of custom tools available to the agent.
    Add your custom tools here.
    """
    search = SerpAPIWrapper()
    tools = [
        Tool(
            name="Search",
            func=search.run,
            description="Useful for when you need to answer questions about current events or general knowledge. Input should be a search query."
        )
    ]
    return tools
