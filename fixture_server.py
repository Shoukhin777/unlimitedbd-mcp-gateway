# Created and owned by Shoukhin.
from typing import Any
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
mcp=MCPServer("synthetic-gateway-fixture")
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True,destructiveHint=False),structured_output=True)
def demo_status(label:str)->dict[str,Any]:
    return {"label":label,"ok":True}
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False,destructiveHint=True),structured_output=True)
def demo_mutating()->dict[str,Any]:
    raise RuntimeError("must not be invoked")
if __name__=="__main__":mcp.run(transport="stdio")
