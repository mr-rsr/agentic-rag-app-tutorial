from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from app.services.vector_store import vector_store_service

@tool(response_format="content_and_artifact")
def retrieve_context(query: str):
    """Retrieve information to help answer a query."""
    retrieved_docs = vector_store_service.similarity_search(query, k=2)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}")
        for doc in retrieved_docs
    )
    return serialized, retrieved_docs

@tool(response_format="content")
def get_weather(query: str):
    """Get the weather for a given location."""
    return "Today is 28°C"

web_search_tool = DuckDuckGoSearchRun()

@tool(response_format="content")
def search_web(query: str):
    """Search the web for the given query."""
    return web_search_tool.run(query)

def get_tools():
    return [retrieve_context, get_weather, search_web]
