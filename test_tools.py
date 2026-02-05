"""
Test script for the FreeCAD MCP Tools.

Tests both class-based and functional interfaces for the tools.
"""

import sys
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def test_tool_classes_exist():
    """Test that tool classes exist with required attributes."""
    logger.info("Testing tool class structure...")

    from freecad_mcp.tools.create_object import CreateObjectTool
    from freecad_mcp.tools.export_file import ExportFileTool

    tools = [
        (CreateObjectTool, "create_object"),
        (ExportFileTool, "export_file")
    ]

    for tool_class, expected_name in tools:
        # Check class attributes
        if not hasattr(tool_class, 'name'):
            logger.error(f"✗ {tool_class.__name__} missing 'name' attribute")
            return False

        if not hasattr(tool_class, 'description'):
            logger.error(f"✗ {tool_class.__name__} missing 'description' attribute")
            return False

        if not hasattr(tool_class, 'input_schema'):
            logger.error(f"✗ {tool_class.__name__} missing 'input_schema' attribute")
            return False

        # Check execute method
        if not hasattr(tool_class, 'execute'):
            logger.error(f"✗ {tool_class.__name__} missing 'execute' method")
            return False

        logger.info(f"✓ {tool_class.__name__} structure valid")
        logger.debug(f"  name: {tool_class.name}")
        logger.debug(f"  description: {tool_class.description}")

    logger.info("✓ All tool classes have correct structure")
    return True


def test_tool_schemas():
    """Test that tool schemas are valid JSON schemas."""
    logger.info("Testing tool schemas...")

    from freecad_mcp.tools.create_object import CreateObjectTool
    from freecad_mcp.tools.export_file import ExportFileTool

    tools = [CreateObjectTool, ExportFileTool]

    for tool_class in tools:
        schema = tool_class.input_schema

        # Check schema structure
        if not isinstance(schema, dict):
            logger.error(f"✗ {tool_class.__name__} schema is not a dict")
            return False

        if schema.get("type") != "object":
            logger.error(f"✗ {tool_class.__name__} schema type is not 'object'")
            return False

        if "properties" not in schema:
            logger.error(f"✗ {tool_class.__name__} schema missing 'properties'")
            return False

        if "required" not in schema:
            logger.warning(f"⚠ {tool_class.__name__} schema missing 'required' field")

        logger.info(f"✓ {tool_class.__name__} schema is valid")
        logger.debug(f"  properties: {list(schema['properties'].keys())}")
        logger.debug(f"  required: {schema.get('required', [])}")

    logger.info("✓ All tool schemas are valid")
    return True


def test_handlers_exist():
    """Test that functional handlers exist."""
    logger.info("Testing functional handlers...")

    from freecad_mcp.tools.create_object import create_object_handler
    from freecad_mcp.tools.export_file import export_file_handler

    import inspect

    handlers = [
        ("create_object_handler", create_object_handler),
        ("export_file_handler", export_file_handler)
    ]

    for name, handler in handlers:
        if not callable(handler):
            logger.error(f"✗ {name} is not callable")
            return False

        if not inspect.iscoroutinefunction(handler):
            logger.error(f"✗ {name} is not async")
            return False

        logger.info(f"✓ {name} is async and callable")

    logger.info("✓ All handlers exist and are async")
    return True


def test_create_object_schema_details():
    """Test create_object schema details."""
    logger.info("Testing create_object schema details...")

    from freecad_mcp.tools.create_object import CreateObjectTool

    schema = CreateObjectTool.input_schema
    props = schema["properties"]

    # Check object_type
    if "object_type" not in props:
        logger.error("✗ Missing object_type property")
        return False

    object_type = props["object_type"]
    if object_type.get("enum") != ["box", "cylinder", "sphere"]:
        logger.error("✗ object_type enum incorrect")
        return False

    logger.info("✓ object_type property valid")

    # Check dimensions
    if "dimensions" not in props:
        logger.error("✗ Missing dimensions property")
        return False

    dimensions = props["dimensions"]
    dim_props = dimensions["properties"]

    expected_dims = ["length", "width", "height", "radius"]
    for dim in expected_dims:
        if dim not in dim_props:
            logger.error(f"✗ Missing dimension: {dim}")
            return False

    logger.info("✓ dimensions property valid")

    # Check position
    if "position" not in props:
        logger.error("✗ Missing position property")
        return False

    position = props["position"]
    pos_props = position["properties"]

    for coord in ["x", "y", "z"]:
        if coord not in pos_props:
            logger.error(f"✗ Missing coordinate: {coord}")
            return False

    logger.info("✓ position property valid")

    logger.info("✓ create_object schema fully valid")
    return True


def test_export_file_schema_details():
    """Test export_file schema details."""
    logger.info("Testing export_file schema details...")

    from freecad_mcp.tools.export_file import ExportFileTool

    schema = ExportFileTool.input_schema
    props = schema["properties"]

    # Check format
    if "format" not in props:
        logger.error("✗ Missing format property")
        return False

    format_prop = props["format"]
    if format_prop.get("enum") != ["step", "stl", "obj"]:
        logger.error("✗ format enum incorrect")
        return False

    logger.info("✓ format property valid")

    # Check filepath
    if "filepath" not in props:
        logger.error("✗ Missing filepath property")
        return False

    logger.info("✓ filepath property valid")

    # Check required
    required = schema.get("required", [])
    if "format" not in required or "filepath" not in required:
        logger.error("✗ Required fields incorrect")
        return False

    logger.info("✓ required fields valid")

    logger.info("✓ export_file schema fully valid")
    return True


def main():
    """Run all tests."""
    logger.info("=" * 60)
    logger.info("FreeCAD MCP Tools Test Suite")
    logger.info("=" * 60)

    tests = [
        ("Tool Classes Exist", test_tool_classes_exist),
        ("Tool Schemas Valid", test_tool_schemas),
        ("Handlers Exist", test_handlers_exist),
        ("CreateObject Schema Details", test_create_object_schema_details),
        ("ExportFile Schema Details", test_export_file_schema_details),
    ]

    results = []
    for test_name, test_func in tests:
        logger.info(f"\nRunning test: {test_name}")
        result = test_func()
        results.append((test_name, result))

    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("Test Results Summary")
    logger.info("=" * 60)

    for test_name, result in results:
        status = "PASSED" if result else "FAILED"
        logger.info(f"{test_name}: {status}")

    passed = sum(1 for _, result in results if result)
    total = len(results)
    logger.info(f"\nTotal: {passed}/{total} tests passed")

    return all(result for _, result in results)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
