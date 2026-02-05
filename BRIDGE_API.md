# FreeCAD Bridge API Documentation

Complete API reference for the FreeCAD Bridge module.

## Overview

The `FreeCADBridge` class provides a clean Python interface to FreeCAD's CAD functionality. It handles:
- FreeCAD installation detection
- Module importing and initialization
- Document management
- 3D object creation
- File export in multiple formats

## Initialization

### `__init__(freecad_app_path: str = "/Applications/FreeCAD.app")`

Initialize the bridge and automatically connect to FreeCAD.

**Parameters:**
- `freecad_app_path` (str, optional): Path to FreeCAD application bundle
  - Default: `/Applications/FreeCAD.app`

**Example:**
```python
# Default path
bridge = FreeCADBridge()

# Custom path
bridge = FreeCADBridge("/custom/path/FreeCAD.app")
```

**Raises:**
- `ImportError`: If FreeCAD cannot be found or imported

---

## Connection Management

### `connect() -> bool`

Manually connect to FreeCAD by detecting installation and importing modules.

**Returns:**
- `bool`: True if connection successful

**Raises:**
- `ImportError`: If FreeCAD cannot be imported

**Note:** Called automatically by `__init__()`, rarely needs to be called manually.

**Example:**
```python
bridge = FreeCADBridge()
if bridge._connected:
    print("Connected!")
```

---

## Document Management

### `create_document(name: str = "Unnamed") -> Any`

Create a new FreeCAD document.

**Parameters:**
- `name` (str, optional): Name for the document. Default: "Unnamed"

**Returns:**
- `Any`: The created FreeCAD document object

**Raises:**
- `RuntimeError`: If not connected to FreeCAD

**Example:**
```python
doc = bridge.create_document("MyProject")
print(f"Created: {doc.Name}")
```

**Notes:**
- Automatically closes any existing document before creating a new one
- Sets the new document as the active document

---

### `get_active_document() -> Any`

Get the currently active FreeCAD document.

**Returns:**
- `Any`: The active FreeCAD document, or None if no document is open

**Raises:**
- `RuntimeError`: If not connected to FreeCAD

**Example:**
```python
doc = bridge.get_active_document()
if doc:
    print(f"Active: {doc.Name}")
    print(f"Objects: {len(doc.Objects)}")
```

---

### `save_document(filepath: str) -> bool`

Save the current document to a FreeCAD file.

**Parameters:**
- `filepath` (str): Path to save the .FCStd file

**Returns:**
- `bool`: True if save was successful

**Raises:**
- `ValueError`: If no document is open
- `RuntimeError`: If save fails

**Example:**
```python
bridge.save_document("/path/to/project.FCStd")
# Extension added automatically if missing
bridge.save_document("/path/to/project")  # Saves as project.FCStd
```

**Notes:**
- Automatically adds `.FCStd` extension if not present
- Resolves relative paths to absolute paths

---

### `close_document() -> None`

Close the current document without saving.

**Example:**
```python
bridge.close_document()
```

**Notes:**
- Safe to call even if no document is open
- Does not save changes

---

## 3D Object Creation

All creation methods support flexible position formats:
- **Dict format**: `{"x": 10, "y": 20, "z": 0}`
- **Tuple format**: `(10, 20, 0)`
- **None**: Defaults to origin (0, 0, 0)

### `create_box(length: float = 10.0, width: float = 10.0, height: float = 10.0, position: Union[Dict, Tuple, None] = None) -> str`

Create a box (rectangular prism) in FreeCAD.

**Parameters:**
- `length` (float, optional): Box length (X dimension). Default: 10.0
- `width` (float, optional): Box width (Y dimension). Default: 10.0
- `height` (float, optional): Box height (Z dimension). Default: 10.0
- `position` (dict/tuple, optional): Position as `{"x": x, "y": y, "z": z}` or `(x, y, z)`

**Returns:**
- `str`: Name of the created object

**Example:**
```python
# Default box at origin
box1 = bridge.create_box()

# Custom size
box2 = bridge.create_box(50, 30, 20)

# With dict position
box3 = bridge.create_box(10, 20, 30, position={"x": 10, "y": 0, "z": 0})

# With tuple position
box4 = bridge.create_box(10, 20, 30, position=(20, 0, 0))
```

---

### `create_cylinder(radius: float = 5.0, height: float = 10.0, position: Union[Dict, Tuple, None] = None) -> str`

Create a cylinder in FreeCAD.

**Parameters:**
- `radius` (float, optional): Cylinder radius. Default: 5.0
- `height` (float, optional): Cylinder height. Default: 10.0
- `position` (dict/tuple, optional): Position as `{"x": x, "y": y, "z": z}` or `(x, y, z)`

**Returns:**
- `str`: Name of the created object

**Example:**
```python
# Default cylinder
cyl1 = bridge.create_cylinder()

# Custom size at position
cyl2 = bridge.create_cylinder(radius=10, height=50, position=(30, 0, 0))

# With tuple position
cyl3 = bridge.create_cylinder(8, 40, (60, 0, 0))
```

---

### `create_sphere(radius: float = 5.0, position: Union[Dict, Tuple, None] = None) -> str`

Create a sphere in FreeCAD.

**Parameters:**
- `radius` (float, optional): Sphere radius. Default: 5.0
- `position` (dict/tuple, optional): Position as `{"x": x, "y": y, "z": z}` or `(x, y, z)`

**Returns:**
- `str`: Name of the created object

**Example:**
```python
# Default sphere at origin
sphere1 = bridge.create_sphere()

# Custom size and position
sphere2 = bridge.create_sphere(radius=15, position={"x": 20, "y": 20, "z": 0})

# With tuple
sphere3 = bridge.create_sphere(12, (40, 40, 0))
```

---

## File Export

### `export_file(filepath: str, format: str) -> str`

Export the current document to a file.

**Parameters:**
- `filepath` (str): Output file path
- `format` (str): Export format - "step", "stl", or "obj"

**Returns:**
- `str`: Success message with file path

**Raises:**
- `ValueError`: If no document is open, document is empty, or format is invalid

**Example:**
```python
result = bridge.export_file("/path/to/model.step", "step")
print(result)  # "Successfully exported to /path/to/model.step"
```

**Notes:**
- Automatically adds file extension if missing
- Converts relative paths to absolute paths
- Supports STEP, STL, and OBJ formats

---

### `export_step(filepath: str) -> bool`

Export the current document to STEP format.

**Parameters:**
- `filepath` (str): Output file path

**Returns:**
- `bool`: True if export was successful

**Raises:**
- `ValueError`: If no document is open or document is empty

**Example:**
```python
bridge.export_step("~/Desktop/model.step")
```

**Notes:**
- STEP is an industry-standard CAD format
- Preserves exact geometry
- Best for CAD-to-CAD transfer

---

### `export_stl(filepath: str) -> bool`

Export the current document to STL format.

**Parameters:**
- `filepath` (str): Output file path

**Returns:**
- `bool`: True if export was successful

**Raises:**
- `ValueError`: If no document is open or document is empty

**Example:**
```python
bridge.export_stl("~/Desktop/print_me.stl")
```

**Notes:**
- STL is a mesh format for 3D printing
- Converts solid geometry to triangular mesh
- Widely supported by 3D printers and slicers

---

## Complete Usage Example

```python
from freecad_mcp.freecad_bridge import FreeCADBridge

# Initialize
bridge = FreeCADBridge()

# Create document
doc = bridge.create_document("MyPart")

# Create objects
box = bridge.create_box(
    length=50, width=30, height=20,
    position={"x": 0, "y": 0, "z": 0}
)

cylinder = bridge.create_cylinder(
    radius=10, height=50,
    position=(30, 40, 0)
)

sphere = bridge.create_sphere(
    radius=15,
    position=(60, 60, 0)
)

# Check active document
active = bridge.get_active_document()
print(f"Objects created: {len(active.Objects)}")

# Save project
bridge.save_document("/tmp/mypart.FCStd")

# Export in multiple formats
bridge.export_step("/tmp/mypart.step")
bridge.export_stl("/tmp/mypart.stl")
bridge.export_file("/tmp/mypart.obj", "obj")

# Clean up
bridge.close_document()
```

---

## Internal Methods

### `_ensure_document() -> None`

Internal helper that ensures a document is open, creating one if necessary.

**Note:** Called automatically by all creation methods.

---

### `_position_to_vector(position: Union[Dict, Tuple, None]) -> Any`

Internal helper that converts position to FreeCAD Vector.

**Parameters:**
- `position`: Position as dict or tuple

**Returns:**
- FreeCAD Vector or None

**Note:** Handles both dict and tuple formats transparently.

---

## Error Handling

The bridge raises clear exceptions for common error cases:

### ImportError
- Raised when FreeCAD cannot be found or imported
- Includes helpful message with installation instructions

### RuntimeError
- Raised when trying to use methods without being connected
- Raised when document save fails

### ValueError
- Raised when trying to export without a document
- Raised when trying to export an empty document
- Raised when trying to save without a document
- Raised for unsupported export formats

**Example:**
```python
try:
    bridge = FreeCADBridge("/wrong/path")
except ImportError as e:
    print(f"FreeCAD not found: {e}")

try:
    bridge.export_step("/tmp/test.step")
except ValueError as e:
    print(f"Cannot export: {e}")
```

---

## Platform Support

Currently optimized for **macOS** with the following search paths:
- `/Applications/FreeCAD.app/Contents/Resources/lib`
- `/Applications/FreeCAD.app/Contents/lib`
- `/usr/local/lib/freecad/lib`
- `/usr/local/lib/freecad-daily/lib`

Custom paths can be provided via the `freecad_app_path` parameter.

---

## Type Hints

The bridge uses modern Python type hints for better IDE support:

```python
from typing import Union, Dict, Tuple, Optional, Any

position: Union[Dict[str, float], Tuple[float, float, float], None]
```

This allows IDEs to provide autocomplete and type checking.
