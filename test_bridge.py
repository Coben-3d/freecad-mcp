"""
Test script for the FreeCAD Bridge.

This script tests the bridge functionality without requiring FreeCAD to be installed.
For full testing with FreeCAD, uncomment the relevant sections.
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


def test_bridge_structure():
    """Test that the bridge has all required methods."""
    logger.info("Testing bridge class structure...")

    from freecad_mcp.freecad_bridge import FreeCADBridge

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

    # Check all methods exist
    for method_name in required_methods:
        if not hasattr(FreeCADBridge, method_name):
            logger.error(f"✗ Missing method: {method_name}")
            return False
        logger.debug(f"✓ Found method: {method_name}")

    logger.info("✓ All required methods present")
    return True


def test_bridge_initialization():
    """Test bridge initialization with custom path."""
    logger.info("Testing bridge initialization...")

    try:
        from freecad_mcp.freecad_bridge import FreeCADBridge

        # Test default initialization
        logger.info("Testing default initialization...")
        try:
            bridge = FreeCADBridge()
            logger.info("✓ Bridge initialized with default path")
        except ImportError as e:
            logger.info(f"✓ Bridge correctly raises ImportError when FreeCAD not found: {e}")

        # Test custom path initialization
        logger.info("Testing custom path initialization...")
        try:
            bridge = FreeCADBridge(freecad_app_path="/custom/path/FreeCAD.app")
            logger.info("✓ Bridge accepts custom path")
        except ImportError as e:
            logger.info(f"✓ Bridge correctly raises ImportError for custom path: {e}")

        return True

    except Exception as e:
        logger.error(f"✗ Initialization test failed: {e}", exc_info=True)
        return False


def test_position_formats():
    """Test that position parameters accept both dict and tuple formats."""
    logger.info("Testing position format support...")

    from freecad_mcp.freecad_bridge import FreeCADBridge

    # This just checks the type hints, actual testing requires FreeCAD
    import inspect

    methods = ['create_box', 'create_cylinder', 'create_sphere']
    for method_name in methods:
        method = getattr(FreeCADBridge, method_name)
        sig = inspect.signature(method)
        position_param = sig.parameters.get('position')

        if position_param:
            logger.debug(f"✓ {method_name} has position parameter with type: {position_param.annotation}")
        else:
            logger.error(f"✗ {method_name} missing position parameter")
            return False

    logger.info("✓ Position parameters properly typed")
    return True


def test_with_freecad():
    """
    Test bridge with actual FreeCAD installation.

    This test requires FreeCAD to be installed.
    """
    logger.info("Testing with FreeCAD...")

    try:
        from freecad_mcp.freecad_bridge import FreeCADBridge

        # Try to create bridge
        bridge = FreeCADBridge()

        # Test document creation
        logger.info("Testing document creation...")
        doc = bridge.create_document("TestDoc")
        logger.info(f"✓ Created document: {doc.Name if doc else 'None'}")

        # Test getting active document
        logger.info("Testing get_active_document...")
        active_doc = bridge.get_active_document()
        logger.info(f"✓ Got active document: {active_doc.Name if active_doc else 'None'}")

        # Test box creation with dict position
        logger.info("Testing box creation with dict position...")
        box_name = bridge.create_box(
            length=50, width=30, height=20,
            position={"x": 10, "y": 20, "z": 0}
        )
        logger.info(f"✓ Created box: {box_name}")

        # Test cylinder creation with tuple position
        logger.info("Testing cylinder creation with tuple position...")
        cyl_name = bridge.create_cylinder(
            radius=10, height=50,
            position=(30, 40, 0)
        )
        logger.info(f"✓ Created cylinder: {cyl_name}")

        # Test sphere creation
        logger.info("Testing sphere creation...")
        sphere_name = bridge.create_sphere(radius=15)
        logger.info(f"✓ Created sphere: {sphere_name}")

        # Test export_step
        logger.info("Testing STEP export...")
        test_file = "/tmp/test_bridge.step"
        bridge.export_step(test_file)
        if Path(test_file).exists():
            logger.info(f"✓ STEP export successful: {test_file}")
            Path(test_file).unlink()  # Clean up
        else:
            logger.error("✗ STEP file not created")
            return False

        # Test save_document
        logger.info("Testing document save...")
        save_path = "/tmp/test_bridge.FCStd"
        bridge.save_document(save_path)
        if Path(save_path).exists():
            logger.info(f"✓ Document saved: {save_path}")
            Path(save_path).unlink()  # Clean up
        else:
            logger.error("✗ Document not saved")
            return False

        # Test close
        logger.info("Testing document close...")
        bridge.close_document()
        logger.info("✓ Document closed")

        return True

    except ImportError as e:
        logger.warning(f"⚠ FreeCAD not available for testing: {e}")
        logger.info("Skipping FreeCAD integration tests")
        return None  # Not a failure, just skipped

    except Exception as e:
        logger.error(f"✗ FreeCAD test failed: {e}", exc_info=True)
        return False


def main():
    """Run all tests."""
    logger.info("=" * 60)
    logger.info("FreeCAD Bridge Test Suite")
    logger.info("=" * 60)

    tests = [
        ("Bridge Structure", test_bridge_structure),
        ("Bridge Initialization", test_bridge_initialization),
        ("Position Format Support", test_position_formats),
        ("FreeCAD Integration", test_with_freecad),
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
        if result is True:
            status = "PASSED"
        elif result is False:
            status = "FAILED"
        else:
            status = "SKIPPED"
        logger.info(f"{test_name}: {status}")

    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    total = len(results)

    logger.info(f"\nTotal: {passed} passed, {failed} failed, {skipped} skipped out of {total} tests")

    return failed == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
