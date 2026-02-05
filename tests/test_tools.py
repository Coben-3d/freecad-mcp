"""
Tests for the FreeCAD MCP Tools.
"""

import pytest
from freecad_mcp.tools.create_object import CreateObjectTool
from freecad_mcp.tools.export_file import ExportFileTool


def test_create_object_tool_attributes():
    """Test that CreateObjectTool has required attributes."""
    assert hasattr(CreateObjectTool, 'name')
    assert hasattr(CreateObjectTool, 'description')
    assert hasattr(CreateObjectTool, 'input_schema')

    assert CreateObjectTool.name == "create_object"
    assert isinstance(CreateObjectTool.description, str)
    assert isinstance(CreateObjectTool.input_schema, dict)


def test_export_file_tool_attributes():
    """Test that ExportFileTool has required attributes."""
    assert hasattr(ExportFileTool, 'name')
    assert hasattr(ExportFileTool, 'description')
    assert hasattr(ExportFileTool, 'input_schema')

    assert ExportFileTool.name == "export_file"
    assert isinstance(ExportFileTool.description, str)
    assert isinstance(ExportFileTool.input_schema, dict)


def test_create_object_schema_structure():
    """Test CreateObjectTool schema structure."""
    schema = CreateObjectTool.input_schema

    assert schema["type"] == "object"
    assert "properties" in schema
    assert "required" in schema

    props = schema["properties"]
    assert "object_type" in props
    assert "dimensions" in props
    assert "position" in props

    # Check object_type enum
    assert props["object_type"]["enum"] == ["box", "cylinder", "sphere"]


def test_export_file_schema_structure():
    """Test ExportFileTool schema structure."""
    schema = ExportFileTool.input_schema

    assert schema["type"] == "object"
    assert "properties" in schema
    assert "required" in schema

    props = schema["properties"]
    assert "format" in props
    assert "filepath" in props

    # Check format enum
    assert props["format"]["enum"] == ["step", "stl", "obj"]

    # Check required fields
    assert "format" in schema["required"]
    assert "filepath" in schema["required"]


@pytest.mark.asyncio
async def test_create_object_handler_exists():
    """Test that create_object_handler exists and is async."""
    from freecad_mcp.tools.create_object import create_object_handler
    import inspect

    assert callable(create_object_handler)
    assert inspect.iscoroutinefunction(create_object_handler)


@pytest.mark.asyncio
async def test_export_file_handler_exists():
    """Test that export_file_handler exists and is async."""
    from freecad_mcp.tools.export_file import export_file_handler
    import inspect

    assert callable(export_file_handler)
    assert inspect.iscoroutinefunction(export_file_handler)
