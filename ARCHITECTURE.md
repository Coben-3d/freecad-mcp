# FreeCAD MCP Server Architecture

## Overview

This document describes the architecture and implementation details of the FreeCAD MCP Server.

## Core Components

### 1. MCPServer Class (server.py)

The main server class that orchestrates all MCP operations.

#### Initialization
```python
server = MCPServer(freecad_path="/Applications/FreeCAD.app")
```

**Constructor Parameters:**
- `freecad_path` (optional): Path to FreeCAD installation
  - Default: `/Applications/FreeCAD.app`

#### Key Methods

**`async start()`**
- Initializes file logging
- Creates FreeCAD bridge
- Discovers and registers tools
- Starts stdio server loop

**`async shutdown()`**
- Closes FreeCAD documents
- Cleans up resources

**`_setup_logging_to_file()`**
- Creates `~/.freecad-mcp/` directory
- Configures file handler for `server.log`
- Sets DEBUG level logging

**`_discover_tools()`**
- Scans `tools/` directory for `*.py` files
- Imports each module dynamically
- Registers handlers ending with `_handler`
- Validates handlers are async functions

**`_register_tools()`**
- Registers `@server.list_tools()` decorator
- Registers `@server.call_tool()` decorator
- Maps tool names to handlers

### 2. FreeCADBridge (freecad_bridge.py)

Interface layer between MCP server and FreeCAD.

#### Responsibilities
- Detect FreeCAD installation
- Import FreeCAD Python modules
- Manage documents
- Create 3D objects
- Export files

#### Key Methods
- `create_box(length, width, height, position)`
- `create_cylinder(radius, height, position)`
- `create_sphere(radius, position)`
- `export_file(filepath, format)`
- `close_document()`

### 3. Tool Handlers (tools/*.py)

Individual tool implementations following a standard pattern.

#### Handler Signature
```python
async def <tool_name>_handler(bridge: FreeCADBridge, arguments: Dict[str, Any]) -> str:
    """
    Handle tool execution.

    Args:
        bridge: FreeCAD bridge instance
        arguments: Tool arguments from MCP client

    Returns:
        str: Human-readable result message

    Raises:
        ValueError: If arguments are invalid
    """
```

#### Response Format

Tools return standardized responses:

```python
{
    "success": bool,      # True if operation succeeded
    "message": str,       # Human-readable message
    "data": dict,         # Optional additional data
    "error": str          # Error message if success=False
}
```

## Tool Discovery

The server automatically discovers tools at startup:

1. Scans `freecad_mcp/tools/*.py`
2. Imports each module
3. Looks for functions named `<module_name>_handler`
4. Validates they are async functions
5. Registers them with MCP server

### Adding a New Tool

1. Create `freecad_mcp/tools/my_tool.py`
2. Implement `async def my_tool_handler(bridge, arguments)`
3. Server automatically discovers and registers it
4. Update `_register_tools()` in `server.py` to add schema

## Logging

### Console Logging
- Level: INFO
- Format: `%(asctime)s - %(name)s - %(levelname)s - %(message)s`
- Output: stdout

### File Logging
- Level: DEBUG
- Location: `~/.freecad-mcp/server.log`
- Same format as console
- Created automatically on server start

## Data Flow

### Tool Call Flow

```
Claude Desktop
    |
    | JSON-RPC via stdio
    v
MCPServer.call_tool()
    |
    | Lookup handler
    v
Tool Handler (e.g., create_object_handler)
    |
    | Call bridge methods
    v
FreeCADBridge
    |
    | FreeCAD Python API
    v
FreeCAD Application
    |
    | Result
    v
Response to Claude
```

### Initialization Flow

```
main() in __main__.py
    |
    v
MCPServer.__init__()
    |
    v
server.start()
    |
    +-> _setup_logging_to_file()
    |
    +-> FreeCADBridge.__init__()
    |       |
    |       +-> Detect FreeCAD
    |       +-> Import modules
    |
    +-> _discover_tools()
    |       |
    |       +-> Scan tools/ directory
    |       +-> Import tool modules
    |       +-> Register handlers
    |
    +-> _register_tools()
    |       |
    |       +-> Register list_tools()
    |       +-> Register call_tool()
    |
    +-> stdio_server loop
```

## Configuration

### Environment Variables

- `FREECAD_PATH`: Override default FreeCAD installation path
- `PYTHONPATH`: Add FreeCAD lib directory if needed

### Claude Desktop Config

```json
{
  "mcpServers": {
    "freecad": {
      "command": "/path/to/venv/bin/python",
      "args": ["-m", "freecad_mcp"],
      "env": {
        "FREECAD_PATH": "/Applications/FreeCAD.app"
      }
    }
  }
}
```

## Error Handling

### Tool Execution Errors
- Caught in `call_tool()` decorator
- Logged with full traceback
- Returned as error response to client

### FreeCAD Import Errors
- Caught in `FreeCADBridge.__init__()`
- Raises ImportError with helpful message
- Server fails to start (by design)

### Tool Discovery Errors
- Individual tool failures logged as warnings
- Server continues with available tools
- Does not crash server startup

## Testing

### Unit Tests
Run `test_server.py` to verify:
- Server initialization
- Tool discovery
- Logging setup

### Integration Testing
Use Claude Desktop to test:
1. Tool listing
2. Tool execution
3. Error handling

## Future Enhancements

Potential improvements:
- Tool metadata in separate config files
- Hot reload of tools
- Tool versioning
- Performance metrics
- Tool dependency management
- Batch operations support
