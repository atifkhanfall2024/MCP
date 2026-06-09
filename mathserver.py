from mcp.server.fastmcp import FastMCP

mcp = FastMCP('Math')

@mcp.tool()

def Addition(a:int  , b:int)->int:
    """return the sum of two integers"""
    return a+b

@mcp.tool()

def Multiplication(a:int  , b:int)->int:
    """return the product of two integers"""
    return a*b



if __name__ == "__main__":
  mcp.run(transport="stdio")




