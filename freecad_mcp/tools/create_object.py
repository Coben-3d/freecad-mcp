"""
Tool for creating 3D objects in FreeCAD.

This module provides both class-based and functional interfaces for creating
3D objects (boxes, cylinders, spheres) in FreeCAD.
"""

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class CreateObjectTool:
    """
    MCP Tool for creating 3D objects in FreeCAD.

    Supports creating boxes, cylinders, and spheres with configurable
    dimensions and positions.
    """

    name = "create_object"
    description = "Create a 3D object (box, cylinder, sphere) in FreeCAD"

    input_schema = {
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
                    "x": {"type": "number", "default": 0, "description": "X coordinate"},
                    "y": {"type": "number", "default": 0, "description": "Y coordinate"},
                    "z": {"type": "number", "default": 0, "description": "Z coordinate"}
                },
                "description": "Position of the object in 3D space"
            }
        },
        "required": ["object_type"]
    }

    def __init__(self, bridge: Any):
        """
        Initialize the tool with a FreeCAD bridge.

        Args:
            bridge: FreeCADBridge instance for FreeCAD operations
        """
        self.bridge = bridge
        logger.debug(f"Initialized {self.name} tool")

    async def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the create object operation.

        Args:
            arguments: Tool arguments containing object_type, dimensions, and position

        Returns:
            Dict containing success status, message, and object data

        Raises:
            ValueError: If required arguments are missing or invalid
        """
        object_type = arguments.get("object_type")
        if not object_type:
            return {
                "success": False,
                "message": "object_type is required",
                "error": "Missing required parameter: object_type"
            }

        dimensions = arguments.get("dimensions", {})
        position = arguments.get("position")

        # Convert position dict to tuple if provided
        if position and isinstance(position, dict):
            pos = (
                position.get("x", 0),
                position.get("y", 0),
                position.get("z", 0)
            )
        else:
            pos = position

        logger.info(f"Creating {object_type} with dimensions={dimensions}, position={pos}")

        try:
            if object_type == "box":
                length = dimensions.get("length", 10.0)
                width = dimensions.get("width", 10.0)
                height = dimensions.get("height", 10.0)

                object_name = self.bridge.create_box(
                    length=length,
                    width=width,
                    height=height,
                    position=pos
                )

                return {
                    "success": True,
                    "message": f"Box '{object_name}' created successfully",
                    "data": {
                        "object_name": object_name,
                        "object_type": "box",
                        "dimensions": {
                            "length": length,
                            "width": width,
                            "height": height
                        },
                        "position": pos
                    }
                }

            elif object_type == "cylinder":
                radius = dimensions.get("radius", 5.0)
                height = dimensions.get("height", 10.0)

                object_name = self.bridge.create_cylinder(
                    radius=radius,
                    height=height,
                    position=pos
                )

                return {
                    "success": True,
                    "message": f"Cylinder '{object_name}' created successfully",
                    "data": {
                        "object_name": object_name,
                        "object_type": "cylinder",
                        "dimensions": {
                            "radius": radius,
                            "height": height
                        },
                        "position": pos
                    }
                }

            elif object_type == "sphere":
                radius = dimensions.get("radius", 5.0)

                object_name = self.bridge.create_sphere(
                    radius=radius,
                    position=pos
                )

                return {
                    "success": True,
                    "message": f"Sphere '{object_name}' created successfully",
                    "data": {
                        "object_name": object_name,
                        "object_type": "sphere",
                        "dimensions": {
                            "radius": radius
                        },
                        "position": pos
                    }
                }

            else:
                return {
                    "success": False,
                    "message": f"Unsupported object_type: {object_type}",
                    "error": f"object_type must be one of: box, cylinder, sphere"
                }

        except Exception as e:
            logger.error(f"Failed to create {object_type}: {e}", exc_info=True)
            return {
                "success": False,
                "message": f"Failed to create {object_type}",
                "error": str(e)
            }


async def create_object_handler(bridge: Any, arguments: Dict[str, Any]) -> str:
    """
    Functional handler for create_object tool (legacy/compatibility interface).

    This function wraps the CreateObjectTool class for use with the current
    MCP server implementation.

    Args:
        bridge: FreeCADBridge instance
        arguments: Tool arguments containing object_type, dimensions, and position

    Returns:
        str: Success message with object details

    Raises:
        ValueError: If required arguments are missing or invalid
    """
    # Use the class-based implementation
    tool = CreateObjectTool(bridge)
    result = await tool.execute(arguments)

    # For backwards compatibility, return string message
    if result["success"]:
        data = result["data"]
        object_type = data["object_type"]
        object_name = data["object_name"]
        dimensions = data["dimensions"]
        position = data.get("position", (0, 0, 0))

        if object_type == "box":
            return (
                f"Successfully created box '{object_name}' with dimensions:\n"
                f"  Length: {dimensions['length']}\n"
                f"  Width: {dimensions['width']}\n"
                f"  Height: {dimensions['height']}\n"
                f"  Position: {position if position else 'origin (0, 0, 0)'}"
            )
        elif object_type == "cylinder":
            return (
                f"Successfully created cylinder '{object_name}' with:\n"
                f"  Radius: {dimensions['radius']}\n"
                f"  Height: {dimensions['height']}\n"
                f"  Position: {position if position else 'origin (0, 0, 0)'}"
            )
        elif object_type == "sphere":
            return (
                f"Successfully created sphere '{object_name}' with:\n"
                f"  Radius: {dimensions['radius']}\n"
                f"  Position: {position if position else 'origin (0, 0, 0)'}"
            )
    else:
        raise ValueError(result.get("error", "Unknown error"))
