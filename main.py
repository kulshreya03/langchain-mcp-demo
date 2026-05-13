import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
import os

from mcp.client.streamable_http import streamablehttp_client

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
async def main():

    """
    client = MultiServerMCPClient(
        {
            "github": {
                "transport": "streamable_http",
                "url": "https://api.githubcopilot.com/mcp/insiders",
                "headers": {
                    "Authorization": f"Bearer {GITHUB_TOKEN}"
                }
            }
        }
    )

    async with client.session("github") as session:

        tools = await load_mcp_tools(session)
    """
    async with streamablehttp_client(
        "https://api.githubcopilot.com/mcp"
    ) as (read, write,_):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await load_mcp_tools(session)

            
    
        agent = create_agent(
            model="gemini-2.5-flash-lite",
            tools=tools
        )

        response = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": "List my GitHub repositories"
                    }
                ]
            }
        )

        print(response["messages"][-1].content)

asyncio.run(main())