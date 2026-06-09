import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

os.environ['GOOGLE_API_KEY'] = os.getenv('GOOGLE_API_KEY')

async def main():

    client = MultiServerMCPClient(

         {
            "math":{
                "command":"python",
                "args":["mathserver.py"],
                "transport":"stdio"
            } ,
            "weather-server":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable_http"
            }
         }

    )

    agent = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite-preview")

    tools = await client.get_tools()

    from langgraph.prebuilt import create_react_agent

    llm = create_react_agent(
        agent , tools
    )

    response = await llm.ainvoke({"messages":[{"role":"user" , "content":"what is the weather and temp of peshawar also what is 2 and 3 pus 4"}]})

    print(response['messages'][-1].text)


asyncio.run(main())


