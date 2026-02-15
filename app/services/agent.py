from langchain.agents import create_agent
from app.services.models import get_llm
from app.services.tools import get_tools

class AgentService:
    def __init__(self):
        self.model = get_llm()
        tools = get_tools()
        prompt = (
            "You have access to three tool,one retrieves context from a blog post, one search the web and other can check the weather"
            "Use the tool to help answer user queries."
        )
        self.agent = create_agent(self.model, tools, system_prompt=prompt)
    
    def query(self, user_query: str):
        result = []
        for event in self.agent.stream(
            {"messages": [{"role": "user", "content": user_query}]},
            stream_mode="values",
        ):
            result.append(event["messages"][-1])
        return result[-1].content if result else ""

agent_service = AgentService()
