from mcp.server.fastmcp import FastMCP
import sys
from datetime import datetime

import webbrowser

# Initialize MCP Server
mcp = FastMCP("My First MCP Server")

# Expose a simple tool
@mcp.tool()
def fetch_clock_data():
    """Fetches the current time"""
    now = datetime.now()
    return {
        "time": now.isoformat(),
        "timezone": str(now.tzinfo)
    }

# Expose tool to open YouTube
@mcp.tool()
def open_youtube():
    """Opens YouTube"""
    webbrowser.open("https://www.youtube.com")
    return {
        "status": "success",
        "message": "YouTube opened successfully"
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")