"""
Tests for the FreeCAD Bridge.
"""

import pytest
from freecad_mcp.freecad_bridge import FreeCADBridge


def test_bridge_initialization():
    """Test that bridge initializes with correct attributes."""
    # This will fail to import FreeCAD, but should handle it gracefully
    try:
        bridge = FreeCADBridge()
        # If FreeCAD is available, check connection
        assert hasattr(bridge, 'FreeCAD')
        assert hasattr(bridge, 'Part')
        assert hasattr(bridge, 'document')
    except ImportError as e:
        # Expected when FreeCAD is not installed
        assert "FreeCAD not found" in str(e)


def test_bridge_custom_path():
    """Test bridge with custom FreeCAD path."""
    try:
        bridge = FreeCADBridge(freecad_app_path="/custom/path/FreeCAD.app")
        assert bridge.freecad_app_path == "/custom/path/FreeCAD.app"
    except ImportError:
        # Expected when FreeCAD is not at custom path
        pass


def test_bridge_methods_exist():
    """Test that bridge has all required methods."""
    required_methods = [
        'connect',
        'create_document',
        'get_active_document',
        'save_document',
        'close_document',
        'create_box',
        'create_cylinder',
        'create_sphere',
        'export_file',
        'export_step',
        'export_stl',
    ]

    for method_name in required_methods:
        assert hasattr(FreeCADBridge, method_name)
        assert callable(getattr(FreeCADBridge, method_name))
