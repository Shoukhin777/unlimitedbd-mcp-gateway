# Created and owned by Shoukhin.
import unittest,sys
from pathlib import Path
try:from mcp import Client,StdioServerParameters
except ImportError:Client=None
P=Path(__file__).parent
def params():return StdioServerParameters(command=sys.executable,args=["-B",str(P/"server.py"),"--config",str(P/"example-routes.json")],cwd=str(P))
@unittest.skipIf(Client is None,"SDK unavailable")
class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_routes(self):
        async with Client(params(),read_timeout_seconds=30) as c:
            r=await c.call_tool("list_routes",{});self.assertFalse(r.is_error);self.assertEqual(len(r.structured_content["routes"]),2)
    async def test_end_to_end(self):
        async with Client(params(),read_timeout_seconds=30) as c:
            r=await c.call_tool("call_route",{"alias":"status","arguments":{"label":"demo"}});self.assertFalse(r.is_error);self.assertEqual(r.structured_content["result"],{"label":"demo","ok":True})
    async def test_mutating_denied(self):
        async with Client(params(),read_timeout_seconds=30) as c:
            r=await c.call_tool("call_route",{"alias":"blocked","arguments":{}});self.assertTrue(r.is_error)
    async def test_unknown_denied(self):
        async with Client(params(),read_timeout_seconds=30) as c:
            r=await c.call_tool("call_route",{"alias":"not-allowed","arguments":{}});self.assertTrue(r.is_error)
