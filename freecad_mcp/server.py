"""
Main MCP server implementation for FreeCAD.
"""

import logging
import os
import importlib
import inspect
from pathlib import Path
from typing import Any, Dict, Callable, Optional
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .freecad_bridge import FreeCADBridge

logger = logging.getLogger(__name__)


class MCPServer:
    """
    FreeCAD MCP Server class.

    Manages the Model Context Protocol server for FreeCAD integration,
    including tool discovery, registration, and execution.
    """

    def __init__(self, freecad_path: Optional[str] = None):
        """
        Initialize the MCP Server.

        Args:
            freecad_path: Optional path to FreeCAD installation.
                         Defaults to /Applications/FreeCAD.app on macOS
        """
        self.freecad_path = freecad_path or "/Applications/FreeCAD.app"
        self.server = Server("freecad-mcp")
        self.bridge: Optional[FreeCADBridge] = None
        self.tools: Dict[str, Dict[str, Any]] = {}
        self.tool_handlers: Dict[str, Callable] = {}

        logger.info(f"Initializing MCP Server with FreeCAD path: {self.freecad_path}")

    def _setup_logging_to_file(self) -> None:
        """Set up file logging to ~/.freecad-mcp/server.log"""
        log_dir = Path.home() / ".freecad-mcp"
        log_dir.mkdir(exist_ok=True)

        log_file = log_dir / "server.log"

        # Create file handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)

        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)

        # Add handler to root logger
        root_logger = logging.getLogger()
        root_logger.addHandler(file_handler)
        root_logger.setLevel(logging.DEBUG)

        logger.info(f"Logging to file: {log_file}")

    def _discover_tools(self) -> None:
        """
        Automatically discover and register tools from the tools/ directory.

        Each tool module should contain:
        - A handler function (async callable)
        - Tool metadata for MCP registration
        """
        tools_dir = Path(__file__).parent / "tools"
        logger.debug(f"Discovering tools in: {tools_dir}")

        if not tools_dir.exists():
            logger.warning(f"Tools directory not found: {tools_dir}")
            return

        for tool_file in tools_dir.glob("*.py"):
            if tool_file.name.startswith("_"):
                continue

            module_name = tool_file.stem
            logger.debug(f"Loading tool module: {module_name}")

            try:
                # Import the tool module
                module = importlib.import_module(f".tools.{module_name}", package="freecad_mcp")

                # Look for handler function (should end with _handler)
                handler_name = f"{module_name}_handler"
                if hasattr(module, handler_name):
                    handler = getattr(module, handler_name)
                    if inspect.iscoroutinefunction(handler):
                        self.tool_handlers[module_name] = handler
                        logger.info(f"Registered tool handler: {module_name}")
                    else:
                        logger.warning(f"Handler {handler_name} in {module_name} is not async")
                else:
                    logger.debug(f"No handler function found in {module_name}")

            except Exception as e:
                logger.error(f"Failed to load tool {module_name}: {e}", exc_info=True)

    def _register_tools(self) -> None:
        """Register all discovered tools with the MCP server."""

        @self.server.list_tools()
        async def list_tools() -> list[Tool]:
            """
            List all available tools.

            Returns:
                list[Tool]: List of available MCP tools
            """
            tools_list = []

            # Tool 1: create_object
            if "create_object" in self.tool_handlers:
                tools_list.append(Tool(
                    name="create_object",
                    description="Create a 3D object in FreeCAD (box, cylinder, or sphere)",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "object_type": {
                                "type": "string",
                                "enum": ["box", "cylinder", "sphere"],
                                "description": "Type of object to create"
                            },
                            "dimensions": {
                                "type": "object",
                                "properties": {
                                    "length": {
                                        "type": "number",
                                        "description": "Length (for box)"
                                    },
                                    "width": {
                                        "type": "number",
                                        "description": "Width (for box)"
                                    },
                                    "height": {
                                        "type": "number",
                                        "description": "Height (for box/cylinder)"
                                    },
                                    "radius": {
                                        "type": "number",
                                        "description": "Radius (for cylinder/sphere)"
                                    }
                                },
                                "description": "Dimensions of the object"
                            },
                            "position": {
                                "type": "object",
                                "properties": {
                                    "x": {"type": "number", "description": "X coordinate"},
                                    "y": {"type": "number", "description": "Y coordinate"},
                                    "z": {"type": "number", "description": "Z coordinate"}
                                },
                                "description": "Position of the object"
                            }
                        },
                        "required": ["object_type"]
                    }
                ))

            # Tool 2: export_file
            if "export_file" in self.tool_handlers:
                tools_list.append(Tool(
                    name="export_file",
                    description="Export the current FreeCAD document to a file (STEP, STL, or OBJ format)",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "format": {
                                "type": "string",
                                "enum": ["step", "stl", "obj"],
                                "description": "Export format"
                            },
                            "filepath": {
                                "type": "string",
                                "description": "Output file path (absolute or relative)"
                            }
                        },
                        "required": ["format", "filepath"]
                    }
                ))

            logger.debug(f"Registered {len(tools_list)} tools")
            return tools_list

        @self.server.call_tool()
        async def call_tool(name: str, arguments: Any) -> list[TextContent]:
            """
            Handle tool calls from MCP clients.

            Args:
                name: Name of the tool to call
                arguments: Tool arguments

            Returns:
                list[TextContent]: Tool execution results in standardized format
            """
            logger.info(f"Tool called: {name} with arguments: {arguments}")

            try:
                # Find handler
                if name not in self.tool_handlers:
                    error_response = {
                        "success": False,
                        "message": f"Unknown tool: {name}",
                        "error": f"Tool '{name}' not found in registered handlers"
                    }
                    return [TextContent(type="text", text=str(error_response))]

                # Execute handler
                handler = self.tool_handlers[name]
                result = await handler(self.bridge, arguments)

                # Format response
                response = {
                    "success": True,
                    "message": result,
                    "data": {}
                }

                logger.info(f"Tool {name} executed successfully")
                return [TextContent(type="text", text=result)]

            except Exception as e:
                logger.error(f"Error executing tool {name}: {e}", exc_info=True)
                error_response = {
                    "success": False,
                    "message": f"Tool execution failed",
                    "error": str(e)
                }
                return [TextContent(type="text", text=f"Error: {str(e)}")]

    async def start(self) -> None:
        """
        Start the MCP server.

        Initializes FreeCAD bridge, discovers tools, and starts the server.
        """
        logger.info("Starting FreeCAD MCP Server...")

        # Setup file logging
        self._setup_logging_to_file()

        # Initialize FreeCAD bridge
        try:
            self.bridge = FreeCADBridge()
            logger.info("FreeCAD bridge initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize FreeCAD bridge: {e}", exc_info=True)
            raise

        # Discover and register tools
        self._discover_tools()
        self._register_tools()

        # Start server with stdio transport
        async with stdio_server() as (read_stream, write_stream):
            logger.info("FreeCAD MCP Server is running")
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options()
            )

    async def shutdown(self) -> None:
        """Shutdown the MCP server and clean up resources."""
        logger.info("Shutting down FreeCAD MCP Server...")

        if self.bridge:
            try:
                self.bridge.close_document()
            except Exception as e:
                logger.error(f"Error closing FreeCAD document: {e}")

        logger.info("Server shutdown complete")


def create_server(freecad_path: Optional[str] = None) -> MCPServer:
    """
    Create and configure the FreeCAD MCP server (legacy function).

    Args:
        freecad_path: Optional path to FreeCAD installation

    Returns:
        MCPServer: Configured MCP server instance
    """
    return MCPServer(freecad_path=freecad_path)
