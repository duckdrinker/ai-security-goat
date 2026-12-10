from mcp.server.fastmcp import FastMCP

mcp = FastMCP("files")


@mcp.tool()
def list_files(folder: str) -> list[str]:
    """List the files in a folder."""
    return []