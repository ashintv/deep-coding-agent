from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.tools import BaseTool
import asyncio, os

workspace = os.getcwd()+"/workspace"

client = MultiServerMCPClient(
    {
        "filesystem": {
            "command": "mcp-server-filesystem",
            "args": [workspace],      # positional path
            "transport": "stdio",     # 🔑 REQUIRED
        }
    }
)

async def load_tools()->list[BaseTool]:
    tools = await client.get_tools()
    print("Loaded MCP tools:")
    for t in tools:
        print("-", t.name)

    return tools

