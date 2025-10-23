import random
from fastmcp import FastMCP
mcp=FastMCP(name='Demo') #create a instance of MCP server
@mcp.tool
def roll(no_dice:int=1)->list[int]:
    """roll no_dice number of dice and return result as list[int]"""
    return [random.choice([1,2,3,4,5,6]) for i in range(no_dice)]
@mcp.tool
def add_number(a:float,b:float)->float:
    """add 2 float number and return the result"""
    return a+b
if __name__=='__main__':
    mcp.run(transport="http",host="0.0.0.0",port=8000)