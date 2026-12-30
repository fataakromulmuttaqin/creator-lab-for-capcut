from mcp.server.fastmcp import FastMCP

import drafts
import ui

mcp = FastMCP("capcut-desktop")
for tool in ui.ALL + drafts.ALL:
    mcp.tool()(tool)

if __name__ == "__main__":
    mcp.run()
