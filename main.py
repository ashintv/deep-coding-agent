import asyncio
from agents.graph import creare_NextAgent
from langchain_core.messages import HumanMessage


async def main():
    """
    Main entry point for the DevTeam multi-agent Next.js development system.
    """
    
    print("DevTeam - Multi-Agent Next.js Development System")
    print()
    
    while True:
        print("Enter your Next.js development request (or 'exit' to quit):")
        user_request = input("> ").strip()
        
        if user_request.lower() == 'exit':
            print("Goodbye!")
            break
        
        if not user_request:
            print("No request provided. Please try again.\n")
            continue
        
        try:
            agent_graph = await creare_NextAgent()
            
            initial_state = {
                "messages": [HumanMessage(content=user_request)]
            }
            
            print("\nProcessing...\n")
            
            # Stream the output asynchronously
            async for output in agent_graph.astream(initial_state, stream_mode="updates"):
                for node_name, node_output in output.items():
                    print(f"\n{'='*60}")
                    print(f"Node: {node_name}")
                    print(f"{'='*60}")
                    
                    if "messages" in node_output:
                        for message in node_output["messages"]:
                            if hasattr(message, "content"):
                                print(f"\n{message.content}")
                            if hasattr(message, "tool_calls") and message.tool_calls:
                                print(f"\nTool Calls: {len(message.tool_calls)}")
                                for tool_call in message.tool_calls:
                                    print(f"  - {tool_call.get('name', 'unknown')}")
            
            print(f"\n{'='*60}")
            print("Processing Complete")
            print(f"{'='*60}\n")
            
        except Exception as e:
            print(f"Error: {str(e)}")
            import traceback
            traceback.print_exc()
            print()


if __name__ == "__main__":
    asyncio.run(main())
