"""
Tool for exporting FreeCAD documents to various file formats.

This module provides both class-based and functional interfaces for exporting
FreeCAD documents to STEP, STL, and OBJ formats.
"""

import logging
from typing import Any, Dict
from pathlib import Path

logger = logging.getLogger(__name__)


class ExportFileTool:
    """
    MCP Tool for exporting FreeCAD documents to file.

    Supports STEP (CAD), STL (3D printing), and OBJ (3D modeling) formats.
    """

    name = "export_file"
    description = "Export FreeCAD document to STEP, STL, or OBJ format"

    input_schema = {
        "type": "object",
        "properties": {
            "format": {
                "type": "string",
                "enum": ["step", "stl", "obj"],
                "description": "Export format (step for CAD, stl for 3D printing, obj for 3D modeling)"
            },
            "filepath": {
                "type": "string",
                "description": "Output file path (absolute or relative)"
            }
        },
        "required": ["format", "filepath"]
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
        Execute the export operation.

        Args:
            arguments: Tool arguments containing format and filepath

        Returns:
            Dict containing success status, message, and export details

        Raises:
            ValueError: If required arguments are missing or invalid
        """
        format = arguments.get("format")
        filepath = arguments.get("filepath")

        # Validate required parameters
        if not format:
            return {
                "success": False,
                "message": "format is required",
                "error": "Missing required parameter: format"
            }

        if not filepath:
            return {
                "success": False,
                "message": "filepath is required",
                "error": "Missing required parameter: filepath"
            }

        # Validate format
        if format not in ["step", "stl", "obj"]:
            return {
                "success": False,
                "message": f"Unsupported format: {format}",
                "error": "format must be one of: step, stl, obj"
            }

        logger.info(f"Exporting to {format} format: {filepath}")

        try:
            # Perform the export
            result_message = self.bridge.export_file(filepath=filepath, format=format)

            # Get resolved filepath
            resolved_path = str(Path(filepath).resolve())
            if not resolved_path.endswith(f".{format}"):
                resolved_path = f"{resolved_path}.{format}"

            return {
                "success": True,
                "message": result_message,
                "data": {
                    "format": format,
                    "filepath": resolved_path,
                    "format_description": self._get_format_description(format)
                }
            }

        except Exception as e:
            logger.error(f"Export failed: {e}", exc_info=True)
            return {
                "success": False,
                "message": f"Export to {format} failed",
                "error": str(e)
            }

    def _get_format_description(self, format: str) -> str:
        """Get a description of the export format."""
        descriptions = {
            "step": "Industry-standard CAD format, preserves exact geometry",
            "stl": "Mesh format for 3D printing",
            "obj": "Mesh format for 3D modeling and rendering"
        }
        return descriptions.get(format, "Unknown format")


async def export_file_handler(bridge: Any, arguments: Dict[str, Any]) -> str:
    """
    Functional handler for export_file tool (legacy/compatibility interface).

    This function wraps the ExportFileTool class for use with the current
    MCP server implementation.

    Args:
        bridge: FreeCADBridge instance
        arguments: Tool arguments containing format and filepath

    Returns:
        str: Success message with export details

    Raises:
        ValueError: If required arguments are missing or invalid
    """
    # Use the class-based implementation
    tool = ExportFileTool(bridge)
    result = await tool.execute(arguments)

    # For backwards compatibility, return string message
    if result["success"]:
        return result["message"]
    else:
        raise ValueError(result.get("error", "Unknown error"))
