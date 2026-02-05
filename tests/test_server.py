"""
Tests for the FreeCAD MCP Server.
"""

import pytest
import asyncio
from freecad_mcp.server import MCPServer


@pytest.mark.asyncio
async def test_server_initialization():
    """Test that the server initializes correctly."""
    server = MCPServer(freecad_path="/Applications/FreeCAD.app")

    assert server is not None
    assert server.freecad_path == "/Applications/FreeCAD.app"
    assert server.server is not None
    assert server.tool_handlers == {}  # Empty until discovery
    assert server.bridge is None  # Not initialized until start()


@pytest.mark.asyncio
async def test_server_tool_discovery():
    """Test that tools are discovered correctly."""
    server = MCPServer(freecad_path="/Applications/FreeCAD.app")

    # Discover tools
    server._discover_tools()

    # Check that tools were discovered
    assert "create_object" in server.tool_handlers
    assert "export_file" in server.tool_handlers
    assert len(server.tool_handlers) >= 2


@pytest.mark.asyncio
async def test_server_logging_setup():
    """Test that logging setup works."""
    server = MCPServer(freecad_path="/Applications/FreeCAD.app")

    # This should not raise an exception
    server._setup_logging_to_file()

    # Check that log directory exists
    import os
    from pathlib import Path
    log_dir = Path.home() / ".freecad-mcp"
    assert log_dir.exists()
    assert (log_dir / "server.log").exists()


def test_create_server_function():
    """Test the legacy create_server function."""
    from freecad_mcp.server import create_server

    server = create_server()
    assert isinstance(server, MCPServer)
    assert server.freecad_path == "/Applications/FreeCAD.app"


def test_create_server_with_custom_path():
    """Test create_server with custom FreeCAD path."""
    from freecad_mcp.server import create_server

    custom_path = "/custom/path/FreeCAD.app"
    server = create_server(freecad_path=custom_path)
    assert isinstance(server, MCPServer)
    assert server.freecad_path == custom_path
