from fastmcp import FastMCP
import random
import uvicorn
import json


mcp = FastMCP("Simple Calculator Server")


@mcp.tool
def add(a: float, b: float) -> float:
    print(f"Add called with {a} and {b}")
    return a + b


@mcp.tool
def gen_random_number(min_value: float = 1.1, max_value: float = 99.9) -> float:
    
    return random.uniform(min_value, max_value)

@mcp.resource("info://server")
def server_info() -> str:
    """Returns information about the server."""
    info={
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A simple server that provides basic calculator functions.",
        "author": "Your Name",
        "tools":["add", "gen_random_number"],
    }
    return json.dumps(info ,indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)