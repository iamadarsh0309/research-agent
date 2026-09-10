from dotenv import load_dotenv

load_dotenv()

# create agent with langchain
from langchain.agents import create_agent
from langchain.tools import tool
from langfuse.langchain import CallbackHandler
from tavily import TavilyClient

tavily_client = TavilyClient()

langfuse_handler = CallbackHandler()

def main():
    agent = create_agent(
    model = "gpt-4o-mini",
    system_prompt = "You are a helpful agent. Answer all queries under 50 words.",
    tools=[search]
    )

    agent_response = agent.invoke("Tell me the winner of FIFA World cup 2026",{
        "config": {
            "callbacks" : [langfuse_handler]
        }
    })

    print(agent_response)


# create tool without langchain 
def search(query:str) -> str:
    """This tool will take a query and respond for the query to the agent.
    """
    return f"This is the search result for the {query}"

# create tool with langchain decorators
@tool
def search_advanced(location:str)->str:

    return f"Weather of this location {location} is sunny day"


@tool
def tavily_web_search(query:str)->str:
    answer = {
        "title" : [],
        "response" : []
    }

    response = tavily_client.search(
        query=query,
        search_depth="advanced"
    )
    return response


# research agent 


