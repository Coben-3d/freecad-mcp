# FreeCAD MCP Server - Usage Examples

## Running the Server

### Method 1: Using the installed command

```bash
cd /path/to/freecad-mcp
source venv/bin/activate
python -m freecad_mcp
```

### Method 2: Using the entry point

```bash
cd /path/to/freecad-mcp
source venv/bin/activate
freecad-mcp
```

### Method 3: Programmatically

```python
import asyncio
from freecad_mcp.server import MCPServer

async def main():
    server = MCPServer(freecad_path="/Applications/FreeCAD.app")
    await server.start()

if __name__ == "__main__":
    asyncio.run(main())
```

## Using with Claude Desktop

### 1. Configure Claude Desktop

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "freecad": {
      "command": "/Users/coben/Documents/MCP Freecad/freecad-mcp/venv/bin/python",
      "args": ["-m", "freecad_mcp"],
      "env": {
        "FREECAD_PATH": "/Applications/FreeCAD.app"
      }
    }
  }
}
```

### 2. Restart Claude Desktop

Close and reopen Claude Desktop completely.

### 3. Verify Connection

In Claude, you should see the FreeCAD tools available. You can test by asking:

```
What FreeCAD tools do you have available?
```

## Example Conversations with Claude

### Example 1: Create a Simple Box

**You:** Create a box that is 50mm long, 30mm wide, and 20mm high

**Claude:** I'll create a box with those dimensions.

*Uses `create_object` tool with:*
```json
{
  "object_type": "box",
  "dimensions": {
    "length": 50,
    "width": 30,
    "height": 20
  }
}
```

**Result:** Successfully created box 'Box' with dimensions: Length: 50, Width: 30, Height: 20

### Example 2: Create Positioned Objects

**You:** Create a cylinder with radius 10mm and height 50mm at position (20, 30, 0)

**Claude:** I'll create a cylinder at that position.

*Uses `create_object` tool with:*
```json
{
  "object_type": "cylinder",
  "dimensions": {
    "radius": 10,
    "height": 50
  },
  "position": {
    "x": 20,
    "y": 30,
    "z": 0
  }
}
```

**Result:** Successfully created cylinder 'Cylinder' with radius: 10, height: 50, position: (20, 30, 0)

### Example 3: Create Multiple Objects

**You:** Create a sphere with radius 15mm at the origin, and a box 30x30x30 at position (50, 0, 0)

**Claude:** I'll create both objects for you.

*Uses `create_object` tool twice*

**Result:** Both objects created successfully

### Example 4: Export to STEP

**You:** Export the current model to ~/Desktop/my_design.step

**Claude:** I'll export your design to a STEP file.

*Uses `export_file` tool with:*
```json
{
  "format": "step",
  "filepath": "~/Desktop/my_design.step"
}
```

**Result:** Successfully exported to /Users/you/Desktop/my_design.step

### Example 5: Export to STL for 3D Printing

**You:** Export this as STL for 3D printing to ~/Desktop/print_me.stl

**Claude:** I'll export your model to STL format.

*Uses `export_file` tool with:*
```json
{
  "format": "stl",
  "filepath": "~/Desktop/print_me.stl"
}
```

**Result:** Successfully exported to /Users/you/Desktop/print_me.stl

### Example 6: Complex Assembly

**You:** Create a simple bracket:
- Base plate: 100x50x5mm at origin
- Vertical wall: 5x50x40mm at (0, 0, 5)
- Support: cylinder radius 3mm, height 40mm at (50, 25, 5)

**Claude:** I'll create these three components for your bracket.

*Uses `create_object` tool three times*

**Result:** All components created, ready to export

## Tool Reference

### create_object

Create 3D primitive objects in FreeCAD.

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| object_type | string | Yes | "box", "cylinder", or "sphere" |
| dimensions | object | No | Dimensions based on type |
| position | object | No | X, Y, Z coordinates |

#### Dimensions by Type

**Box:**
- `length`: Number (default: 10)
- `width`: Number (default: 10)
- `height`: Number (default: 10)

**Cylinder:**
- `radius`: Number (default: 5)
- `height`: Number (default: 10)

**Sphere:**
- `radius`: Number (default: 5)

#### Examples

**Minimal:**
```json
{
  "object_type": "sphere"
}
```

**Complete:**
```json
{
  "object_type": "box",
  "dimensions": {
    "length": 100,
    "width": 50,
    "height": 25
  },
  "position": {
    "x": 10,
    "y": 20,
    "z": 0
  }
}
```

### export_file

Export the current FreeCAD document to a file.

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| format | string | Yes | "step", "stl", or "obj" |
| filepath | string | Yes | Output file path |

#### Format Details

- **STEP** (.step, .stp): Industry-standard CAD format, preserves exact geometry
- **STL** (.stl): Mesh format for 3D printing
- **OBJ** (.obj): Mesh format for 3D modeling/rendering

#### Examples

```json
{
  "format": "step",
  "filepath": "~/Desktop/model.step"
}
```

```json
{
  "format": "stl",
  "filepath": "/tmp/print.stl"
}
```

## Troubleshooting

### Server doesn't start

Check the log file:
```bash
cat ~/.freecad-mcp/server.log
```

### FreeCAD not found

Verify FreeCAD installation:
```bash
ls -la /Applications/FreeCAD.app
```

Set FREECAD_PATH environment variable if needed.

### Tools not showing in Claude

1. Restart Claude Desktop completely
2. Check configuration file syntax
3. Verify Python path in config is correct
4. Check Claude's logs for errors

### Export fails

Make sure:
- Document has objects to export
- Output directory exists
- You have write permissions
- File path doesn't contain special characters

## Advanced Usage

### Custom FreeCAD Path

```python
from freecad_mcp.server import MCPServer

server = MCPServer(freecad_path="/custom/path/to/FreeCAD.app")
```

### Programmatic Tool Calls

```python
import asyncio
from freecad_mcp.server import MCPServer

async def create_and_export():
    server = MCPServer()

    # Initialize
    server._setup_logging_to_file()
    server.bridge = FreeCADBridge()
    server._discover_tools()

    # Create object
    from freecad_mcp.tools.create_object import create_object_handler
    result = await create_object_handler(
        server.bridge,
        {
            "object_type": "box",
            "dimensions": {"length": 50, "width": 30, "height": 20}
        }
    )
    print(result)

    # Export
    from freecad_mcp.tools.export_file import export_file_handler
    result = await export_file_handler(
        server.bridge,
        {"format": "step", "filepath": "/tmp/test.step"}
    )
    print(result)

asyncio.run(create_and_export())
```

## Next Steps

- See ARCHITECTURE.md for implementation details
- See README.md for installation instructions
- Check server.log for debugging information
