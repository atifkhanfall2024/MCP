from mcp.server.fastmcp import FastMCP
from langchain_tavily import TavilySearch
import os
from dotenv import load_dotenv
load_dotenv()


os.environ['TAVILY_API_KEY'] = os.getenv('TAVILY_API_KEY')

tool = TavilySearch(max_results=2)

mcp = FastMCP('weather-server')

@mcp.tool()

async def Weather(location:str)->str:
    "Get the city name and return in string data"
    search_tool =  f"The Weather of {location}"
    result = await tool.ainvoke(search_tool)
    return str(result)
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
