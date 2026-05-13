import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient  
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "stdio",  # Local subprocess communication
                "command": "python",
                # Absolute path to your math_server.py file
                "args": ["/Users/shreyakulkarni/shreya/Dev-Practice/langchain-mcp-demo/math_server.py"],
            },
            "weather": {
                "transport": "streamable-http",  # HTTP-based remote server
                # Ensure you start your weather server on port 8000
                "url": "http://127.0.0.1:8000/mcp",
            }
        }
    )

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

    tools = await client.get_tools()
    agent = create_agent(llm,tools)

    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]}
    )

    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what is the weather in nyc?"}]}
    )
    print(math_response["messages"][-1].content)
    print(weather_response["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())