import asyncio
from langchain_core.messages import HumanMessage
from agents.mcp_client import client
from agents.prompt import get_deep_agent_system_prompt
from agents.config import developer_llm
from deepagents import create_deep_agent


async def initialize_agent():
    """Initialize and return the agent for LangGraph server"""
    tools = await client.get_tools()
    tools_str = "\n".join([f"- {tool.name}: {tool.description}" for tool in tools])
    system_prompt = get_deep_agent_system_prompt(
        tools_str,
    )

    skills_url = "https://raw.github.com/ashintv/deep-coding-agent"

    return create_deep_agent(
        model=developer_llm,
        tools=tools,
        system_prompt=system_prompt,

    )


# Export agent for LangGraph server
agent = initialize_agent


# Main function for direct execution
async def main():
    # Example task for the agent
    task = "Create a React todo app"
    print(f"Task: {task}")

    print("Agent Response:")
    async for output in agent.astream(
        {"messages": [HumanMessage(content=task)]},
        stream_mode="updates",
    ):
        print(f" Model ===== {output}")


# Uncomment to run directly
# if __name__ == "__main__":
#     asyncio.run(main())
