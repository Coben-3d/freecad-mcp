# FreeCAD MCP Tools Reference

Complete reference documentation for all FreeCAD MCP tools.

## Overview

The FreeCAD MCP server provides tools as both **class-based** and **functional** interfaces:
- **Class-based**: `CreateObjectTool`, `ExportFileTool` - Object-oriented with full metadata
- **Functional**: `create_object_handler`, `export_file_handler` - Simple async functions for compatibility

Both interfaces work identically, the functional interface wraps the class-based one.

---

## Tool 1: create_object

Create 3D primitive objects in FreeCAD.

### Class: CreateObjectTool

**Location:** `freecad_mcp/tools/create_object.py`

**Attributes:**
- `name`: `"create_object"`
- `description`: `"Create a 3D object (box, cylinder, sphere) in FreeCAD"`
- `input_schema`: Full JSON schema (see below)

**Methods:**
```python
def __init__(self, bridge: FreeCADBridge)
async def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]
```

### Functional Handler

```python
async def create_object_handler(bridge, arguments) -> str
```

---

### Input Schema

```json
{
  "type": "object",
  "properties": {
    "object_type": {
      "type": "string",
      "enum": ["box", "cylinder", "sphere"],
      "description": "Type of 3D object to create"
    },
    "dimensions": {
      "type": "object",
      "properties": {
        "length": {"type": "number", "description": "Length (for box)"},
        "width": {"type": "number", "description": "Width (for box)"},
        "height": {"type": "number", "description": "Height (for box/cylinder)"},
        "radius": {"type": "number", "description": "Radius (for cylinder/sphere)"}
      }
    },
    "position": {
      "type": "object",
      "properties": {
        "x": {"type": "number", "default": 0},
        "y": {"type": "number", "default": 0},
        "z": {"type": "number", "default": 0}
      }
    }
  },
  "required": ["object_type"]
}
```

---

### Parameters

#### object_type (required)
- **Type:** string
- **Values:** "box", "cylinder", "sphere"
- **Description:** Type of 3D object to create

#### dimensions (optional)
- **Type:** object
- **Description:** Dimensions of the object

**For box:**
- `length` (number): Length in X dimension (default: 10.0)
- `width` (number): Width in Y dimension (default: 10.0)
- `height` (number): Height in Z dimension (default: 10.0)

**For cylinder:**
- `radius` (number): Radius (default: 5.0)
- `height` (number): Height (default: 10.0)

**For sphere:**
- `radius` (number): Radius (default: 5.0)

#### position (optional)
- **Type:** object
- **Description:** Position of the object in 3D space
- **Properties:**
  - `x` (number): X coordinate (default: 0)
  - `y` (number): Y coordinate (default: 0)
  - `z` (number): Z coordinate (default: 0)

---

### Return Value (Class-based)

```python
{
  "success": bool,
  "message": str,
  "data": {
    "object_name": str,
    "object_type": str,
    "dimensions": dict,
    "position": tuple
  },
  "error": str  # Only if success=False
}
```

### Return Value (Functional)

```python
str  # Human-readable success message
```

---

### Examples

#### Create a box with default dimensions

**Request:**
```json
{
  "object_type": "box"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Box 'Box' created successfully",
  "data": {
    "object_name": "Box",
    "object_type": "box",
    "dimensions": {
      "length": 10.0,
      "width": 10.0,
      "height": 10.0
    },
    "position": null
  }
}
```

#### Create a custom box at position

**Request:**
```json
{
  "object_type": "box",
  "dimensions": {
    "length": 50,
    "width": 30,
    "height": 20
  },
  "position": {
    "x": 10,
    "y": 20,
    "z": 0
  }
}
```

**Response:**
```json
{
  "success": true,
  "message": "Box 'Box' created successfully",
  "data": {
    "object_name": "Box",
    "object_type": "box",
    "dimensions": {
      "length": 50,
      "width": 30,
      "height": 20
    },
    "position": [10, 20, 0]
  }
}
```

#### Create a cylinder

**Request:**
```json
{
  "object_type": "cylinder",
  "dimensions": {
    "radius": 15,
    "height": 40
  },
  "position": {
    "x": 30,
    "y": 0,
    "z": 0
  }
}
```

**Response:**
```json
{
  "success": true,
  "message": "Cylinder 'Cylinder' created successfully",
  "data": {
    "object_name": "Cylinder",
    "object_type": "cylinder",
    "dimensions": {
      "radius": 15,
      "height": 40
    },
    "position": [30, 0, 0]
  }
}
```

#### Create a sphere

**Request:**
```json
{
  "object_type": "sphere",
  "dimensions": {
    "radius": 25
  }
}
```

**Response:**
```json
{
  "success": true,
  "message": "Sphere 'Sphere' created successfully",
  "data": {
    "object_name": "Sphere",
    "object_type": "sphere",
    "dimensions": {
      "radius": 25
    },
    "position": null
  }
}
```

---

### Error Responses

#### Missing required parameter

```json
{
  "success": false,
  "message": "object_type is required",
  "error": "Missing required parameter: object_type"
}
```

#### Invalid object type

```json
{
  "success": false,
  "message": "Unsupported object_type: cone",
  "error": "object_type must be one of: box, cylinder, sphere"
}
```

---

## Tool 2: export_file

Export the current FreeCAD document to a file.

### Class: ExportFileTool

**Location:** `freecad_mcp/tools/export_file.py`

**Attributes:**
- `name`: `"export_file"`
- `description`: `"Export FreeCAD document to STEP, STL, or OBJ format"`
- `input_schema`: Full JSON schema (see below)

**Methods:**
```python
def __init__(self, bridge: FreeCADBridge)
async def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]
```

### Functional Handler

```python
async def export_file_handler(bridge, arguments) -> str
```

---

### Input Schema

```json
{
  "type": "object",
  "properties": {
    "format": {
      "type": "string",
      "enum": ["step", "stl", "obj"],
      "description": "Export format"
    },
    "filepath": {
      "type": "string",
      "description": "Output file path"
    }
  },
  "required": ["format", "filepath"]
}
```

---

### Parameters

#### format (required)
- **Type:** string
- **Values:** "step", "stl", "obj"
- **Description:** Export format
  - `"step"`: Industry-standard CAD format, preserves exact geometry
  - `"stl"`: Mesh format for 3D printing
  - `"obj"`: Mesh format for 3D modeling and rendering

#### filepath (required)
- **Type:** string
- **Description:** Output file path (absolute or relative)
- **Note:** File extension is added automatically if missing

---

### Return Value (Class-based)

```python
{
  "success": bool,
  "message": str,
  "data": {
    "format": str,
    "filepath": str,
    "format_description": str
  },
  "error": str  # Only if success=False
}
```

### Return Value (Functional)

```python
str  # Success message from bridge
```

---

### Examples

#### Export to STEP

**Request:**
```json
{
  "format": "step",
  "filepath": "/Users/me/Desktop/model.step"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully exported to /Users/me/Desktop/model.step",
  "data": {
    "format": "step",
    "filepath": "/Users/me/Desktop/model.step",
    "format_description": "Industry-standard CAD format, preserves exact geometry"
  }
}
```

#### Export to STL for 3D printing

**Request:**
```json
{
  "format": "stl",
  "filepath": "~/Desktop/print.stl"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully exported to /Users/me/Desktop/print.stl",
  "data": {
    "format": "stl",
    "filepath": "/Users/me/Desktop/print.stl",
    "format_description": "Mesh format for 3D printing"
  }
}
```

#### Export to OBJ

**Request:**
```json
{
  "format": "obj",
  "filepath": "/tmp/model"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully exported to /tmp/model.obj",
  "data": {
    "format": "obj",
    "filepath": "/tmp/model.obj",
    "format_description": "Mesh format for 3D modeling and rendering"
  }
}
```

---

### Error Responses

#### Missing required parameter

```json
{
  "success": false,
  "message": "format is required",
  "error": "Missing required parameter: format"
}
```

#### Invalid format

```json
{
  "success": false,
  "message": "Unsupported format: dwg",
  "error": "format must be one of: step, stl, obj"
}
```

#### No document open

```json
{
  "success": false,
  "message": "Export to step failed",
  "error": "No FreeCAD document is open"
}
```

#### Document is empty

```json
{
  "success": false,
  "message": "Export to stl failed",
  "error": "Document is empty, nothing to export"
}
```

---

## Usage Patterns

### Direct class usage

```python
from freecad_mcp.tools.create_object import CreateObjectTool
from freecad_mcp.freecad_bridge import FreeCADBridge

bridge = FreeCADBridge()
tool = CreateObjectTool(bridge)

result = await tool.execute({
    "object_type": "box",
    "dimensions": {"length": 50, "width": 30, "height": 20}
})

if result["success"]:
    print(f"Created: {result['data']['object_name']}")
else:
    print(f"Error: {result['error']}")
```

### Functional handler usage (MCP server)

```python
from freecad_mcp.tools.create_object import create_object_handler
from freecad_mcp.freecad_bridge import FreeCADBridge

bridge = FreeCADBridge()

try:
    message = await create_object_handler(bridge, {
        "object_type": "cylinder",
        "dimensions": {"radius": 10, "height": 50}
    })
    print(message)
except ValueError as e:
    print(f"Error: {e}")
```

---

## Tool Discovery

The MCP server automatically discovers tools using the functional handler pattern:

1. Scans `freecad_mcp/tools/*.py`
2. Looks for functions named `{module_name}_handler`
3. Validates they are async functions
4. Registers them with the server

Example: `create_object.py` → `create_object_handler()` → registered as `"create_object"` tool

---

## Adding New Tools

To add a new tool:

1. Create `freecad_mcp/tools/my_tool.py`
2. Define the tool class:
```python
class MyTool:
    name = "my_tool"
    description = "Description"
    input_schema = { ... }

    def __init__(self, bridge):
        self.bridge = bridge

    async def execute(self, arguments):
        # Implementation
        return {"success": True, "message": "...", "data": {}}
```
3. Define the handler function:
```python
async def my_tool_handler(bridge, arguments):
    tool = MyTool(bridge)
    result = await tool.execute(arguments)
    if result["success"]:
        return result["message"]
    else:
        raise ValueError(result["error"])
```
4. Server automatically discovers and registers it!

---

## Best Practices

1. **Always validate inputs** - Check required parameters and types
2. **Return structured data** - Use the standard response format
3. **Log operations** - Use logger for debugging
4. **Handle errors gracefully** - Never let exceptions propagate unhandled
5. **Document schemas** - Include clear descriptions in input_schema
6. **Test thoroughly** - Write tests for both success and error cases

---

## Testing

Run the tool tests:
```bash
cd freecad-mcp
source venv/bin/activate
python test_tools.py
```

Expected output: 5/5 tests passed
