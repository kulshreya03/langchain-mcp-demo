import asyncio
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq


from dotenv import load_dotenv
load_dotenv()


async def main():

    client = MultiServerMCPClient(
        {
            "xweather": {
                "transport": "http",
                "url": "https://mcp.api.xweather.com/mcp",
                "headers": {
                    "Authorization":
                        f"Bearer {os.getenv('XWEATHER_CLIENT_ID')}_{os.getenv('XWEATHER_CLIENT_SECRET')}"
                },
            }
        }
    )

    tools = await client.get_tools()

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""You are a weather analyst. Use the tools and return weather details"""
    )

    response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "How is the current weather in Pune?"
                }
            ]
        }
    )

    print(response)


asyncio.run(main())