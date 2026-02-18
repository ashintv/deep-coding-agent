from langchain_mcp_adapters.client import MultiServerMCPClient
import os


workspace = os.getcwd() + "/workspace/react-app"  # 🔑 Set this to your project path
client = MultiServerMCPClient(
    {
        "filesystem": {
            "command": "mcp-server-filesystem",
            "args": [workspace],  # positional path
            "transport": "stdio",  # 🔑 REQUIRED
        }
    }
)



