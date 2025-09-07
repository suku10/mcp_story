import asyncio
from fastmcp import Client 

client = Client("http://127.0.0.1:8007/mcp")

async def call_tool(a: int, b: int):
    async with client:
        result = await client.call_tool("add", {"a":a , "b":b})
        print(a + b)
        

#how to clear the data in the print section 

asyncio.run(call_tool(5,50))