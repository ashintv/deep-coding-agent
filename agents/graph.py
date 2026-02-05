from langgraph.graph import StateGraph, START , END
from typing import TypedDict, Annotated
from prompt import get_manager_system_prompt, get_planing_system_prompt, get_developer_system_prompt
from config import manager_llm, developer_llm
from langgraph.prebuilt import ToolNode
import operator

class AgentState(TypedDict):
    messages: Annotated[list ,  operator.add]


def planing_node(state: AgentState)->AgentState:
    query = AgentState["messages"]
    messages = get_planing_system_prompt() + query
    print("[manager phase]")
    plan = manager_llm.invoke(messages)
   
    return {
        messages:[plan.content]
    }




def manager_node(state: AgentState)->AgentState:
    query = AgentState["messages"]

    messages = get_manager_system_prompt() + query
    print("[manager phase]")
    response = manager_llm.invoke(messages)
    
    return {
        messages:[response.content]
    }




def developer_node(state: AgentState)->AgentState:
    task = state["messages"][-1]
    print("[dev phase]")
    messages = get_developer_system_prompt() + [task]
    #todo add tools from mcp

    reponse = developer_llm.invoke(messages)
    
    return {
        messages: reponse.content
    }


def should_contintue(state: AgentState)->AgentState:
    last = state["messages"][-1]
    if hasattr(last , "tool_calls") and last.tool_calls:
        return "tools"
    else:
        return END


def creare_NextAgent():
    builder = StateGraph(AgentState)
    PLAN = "plan"
    MANAGER = "manager"
    DEV = "developer"
    builder.add_node( PLAN, planing_node)
    builder.add_node(MANAGER ,  manager_node)
    builder.add_node(DEV , developer_node)

    builder.add_node("tools", ToolNode([]))

    builder.add_edge(START , PLAN)
    builder.add_edge(PLAN , MANAGER)
    builder.add_edge(MANAGER ,  DEV)
    builder.add_conditional_edges(DEV ,should_contintue  , [])