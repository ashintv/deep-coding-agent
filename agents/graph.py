import hmac
from langgraph.graph import StateGraph, START , END
from typing import TypedDict, Annotated
from .prompt import get_manager_system_prompt, get_planing_system_prompt, get_developer_system_prompt, get_summarizer_system_prompt
from .config import manager_llm, developer_llm
from langgraph.prebuilt import ToolNode
from .mcp_client import load_tools
import operator
from langchain_core.messages import HumanMessage

PLAN = "plan"
MANAGER = "manager"
DEV = "developer"
SUMMARIZER = "summarizer"
SUMMRIZER_TOOLS = "summarizer_tool"
DEV_TOOL = "dev_tools"

class AgentState(TypedDict):
    messages: Annotated[list ,  operator.add]

# Global variable to store loaded tools
_mcp_tools = None


def summarizer_node(state: AgentState)->AgentState:
    
    tools_str = "\n".join([f"- {tool.name}: {tool.description}" for tool in _mcp_tools]) if _mcp_tools else "No tools available"
    messages = get_summarizer_system_prompt(tools_str) + state["messages"]
    
    print("[summarizer phase] ")

    if _mcp_tools:
        llm_with_tools = developer_llm.bind_tools(_mcp_tools)
        response = llm_with_tools.invoke(messages)
    else:
        response = developer_llm.invoke(messages)
        
    response.pretty_print()
    return {
        "messages": [response]
    }


def planing_node(state: AgentState)->AgentState:
    messages = get_planing_system_prompt() + state["messages"]
    print("[planning phase]")
    plan = manager_llm.invoke(messages)
    return {
        "messages": [plan]
    }




def manager_node(state: AgentState)->AgentState:
    messages = get_manager_system_prompt() + state["messages"]
    print("[manager phase]")
    for msg in messages:
        print()
        print(msg)
        print()
        
    response = manager_llm.invoke(messages)
 
    return {
        "messages": [response]
    }




def developer_node(state: AgentState)->AgentState:
    # Format available tools as a string
    tools_str = "\n".join([f"- {tool.name}: {tool.description}" for tool in _mcp_tools]) if _mcp_tools else "No tools available"
    messages = get_developer_system_prompt(tools_str) + state["messages"][-1]
    print("[developer phase]")
    
    # Bind MCP tools to developer LLM
    if _mcp_tools:
        llm_with_tools = developer_llm.bind_tools(_mcp_tools)
        response = llm_with_tools.invoke(messages)
    else:
        response = developer_llm.invoke(messages)
    
    return {
        "messages": [response]
    }
def proceed_to_planing(state: AgentState):
    last = state["messages"][-1]
    if hasattr(last , "tool_calls") and last.tool_calls:
        return SUMMRIZER_TOOLS
    else:
        return PLAN

def should_contintue(state: AgentState):
    last = state["messages"][-1]
    if hasattr(last , "tool_calls") and last.tool_calls:
        return DEV_TOOL
    else:
        return MANAGER

def is_all_task_done(state: AgentState):
    last = state["messages"][-1]
    if "PROCEED" in last.content:
        return END
    else:
        return "developer"

async def creare_NextAgent():
    global _mcp_tools
    
    # Load MCP tools if not already loaded
    if _mcp_tools is None:
        print("Loading MCP tools...")
        _mcp_tools = await load_tools()
    
    builder = StateGraph(AgentState)
 

    builder.add_node(PLAN, planing_node)
    builder.add_node(MANAGER ,  manager_node)
    builder.add_node(DEV , developer_node)
    builder.add_node(SUMMARIZER, summarizer_node)
    builder.add_node(SUMMRIZER_TOOLS, ToolNode(_mcp_tools , handle_tool_errors=True))
    builder.add_node(DEV_TOOL ,ToolNode(_mcp_tools , handle_tool_errors=True) )

    builder.add_edge(START , SUMMARIZER) 
    builder.add_conditional_edges(SUMMARIZER ,proceed_to_planing  , [SUMMRIZER_TOOLS, PLAN])
    builder.add_edge(SUMMRIZER_TOOLS ,SUMMARIZER)

    builder.add_edge(PLAN , MANAGER)
    builder.add_conditional_edges(MANAGER , is_all_task_done ,  [DEV, END])

    builder.add_conditional_edges(DEV ,should_contintue  , [DEV_TOOL, MANAGER])
    builder.add_edge(DEV_TOOL, DEV)
    
    

    return builder.compile()