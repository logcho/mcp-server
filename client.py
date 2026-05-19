import asyncio
from typing import List, Dict, Any
import ollama
import sys
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.session import ClientSession

async def main():
    # Use the python from the virtual environment
    server_params = StdioServerParameters(
        command="/Users/loganchoi/Desktop/mcp-server/.venv/bin/python",
        args=["server.py"]
    )
    
    print("Starting MCP server and connecting to Ollama (llama3.1:latest)...")
    
    # We use a try block to handle shutting down gracefully
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                # Fetch the tools from the MCP server
                mcp_tools_response = await session.list_tools()
                mcp_tools = mcp_tools_response.tools
                print(f"Connected! Loaded {len(mcp_tools)} tools from MCP: {[t.name for t in mcp_tools]}")
                print("Type 'quit' or 'exit' to stop.\n")
                
                # Translate MCP tools to Ollama tool format
                ollama_tools = []
                for tool in mcp_tools:
                    ollama_tools.append({
                        "type": "function",
                        "function": {
                            "name": tool.name,
                            "description": tool.description,
                            "parameters": tool.inputSchema
                        }
                    })
                
                # This holds our conversation history
                messages = []
                
                # Start the chat loop
                while True:
                    user_input = input("You: ")
                    if user_input.lower() in ['quit', 'exit']:
                        break
                    if not user_input.strip():
                        continue
                        
                    messages.append({'role': 'user', 'content': user_input})
                    
                    # Call Ollama
                    response = ollama.chat(
                        model='llama3.1:latest',
                        messages=messages,
                        tools=ollama_tools
                    )
                    
                    # Add model's response to history
                    messages.append(response['message'])
                    
                    # Check if the model decided to call any tools
                    if response['message'].get('tool_calls'):
                        for tool_call in response['message']['tool_calls']:
                            tool_name = tool_call['function']['name']
                            tool_args = tool_call['function']['arguments']
                            
                            print(f"\n[Model is calling tool '{tool_name}' with arguments: {tool_args}]")
                            
                            # Execute the tool on the MCP server
                            try:
                                result = await session.call_tool(tool_name, tool_args)
                                tool_content = "\n".join([c.text for c in result.content if c.type == "text"])
                            except Exception as e:
                                tool_content = f"Error executing tool: {str(e)}"
                                
                            print(f"[Tool response: {tool_content}]\n")
                            
                            # Send the result back to the model
                            messages.append({
                                'role': 'tool',
                                'content': tool_content,
                            })
                        
                        # Get the final response from the model after tool execution
                        final_response = ollama.chat(
                            model='llama3.1:latest',
                            messages=messages,
                            tools=ollama_tools
                        )
                        messages.append(final_response['message'])
                        print(f"Llama: {final_response['message']['content']}\n")
                    else:
                        # Model just responded with text
                        print(f"Llama: {response['message']['content']}\n")
                        
    except KeyboardInterrupt:
        print("\nExiting chat...")
        sys.exit(0)

if __name__ == "__main__":
    asyncio.run(main())
