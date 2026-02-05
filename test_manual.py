"""Test manuel du serveur MCP"""
import asyncio
from freecad_mcp.server import MCPServer
from freecad_mcp.freecad_bridge import FreeCADBridge

async def test():
    print("🚀 Testing FreeCAD MCP Server...")

    # Initialize server
    server = MCPServer(freecad_path="/Applications/FreeCAD.app")

    # Discover tools
    server._discover_tools()

    # Test 1: List tools
    print("\n📋 Available tools:")
    for tool_name in server.tool_handlers.keys():
        print(f"  - {tool_name}")

    # Initialize bridge
    try:
        bridge = FreeCADBridge(freecad_app_path="/Applications/FreeCAD.app")
        print("\n✓ FreeCAD bridge initialized")
    except Exception as e:
        print(f"\n✗ FreeCAD bridge initialization failed: {e}")
        print("  This is expected if FreeCAD is not installed or not accessible")
        print("\n✅ Tool discovery test completed!")
        return

    # Test 2: Create a box
    print("\n📦 Creating a test box...")
    try:
        handler = server.tool_handlers["create_object"]
        result = await handler(bridge, {
            "object_type": "box",
            "dimensions": {"length": 10, "width": 10, "height": 10}
        })
        print(f"  Result: {result}")
    except Exception as e:
        print(f"  Error: {e}")

    # Test 3: Export to STEP
    print("\n💾 Exporting to STEP...")
    try:
        handler = server.tool_handlers["export_file"]
        result = await handler(bridge, {
            "format": "step",
            "filepath": "/tmp/test_box.step"
        })
        print(f"  Result: {result}")
    except Exception as e:
        print(f"  Error: {e}")

    print("\n✅ Tests completed!")

if __name__ == "__main__":
    asyncio.run(test())
